import os

from flask import Flask, jsonify, request
from postgrest import APIError
from supabase import Client, create_client
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

supabase_url = os.environ.get("SUPABASE_URL")
supabase_key = os.environ.get("SUPABASE_SERVICE_ROLE_KEY") or os.environ.get("SUPABASE_PUBLISHABLE_KEY")
if not supabase_url or not supabase_key:
    raise RuntimeError("SUPABASE_URL and SUPABASE_SERVICE_ROLE_KEY (or SUPABASE_PUBLISHABLE_KEY) must be set")

supabase: Client = create_client(supabase_url, supabase_key)


@app.after_request
def add_cors_headers(response):
    """Allow browser clients from any origin to call this API."""
    response.headers["Access-Control-Allow-Origin"] = "*"
    response.headers["Access-Control-Allow-Methods"] = "GET, POST, PATCH, DELETE, OPTIONS"
    response.headers["Access-Control-Allow-Headers"] = "Content-Type, Authorization"
    response.headers["Access-Control-Max-Age"] = "86400"
    return response


@app.route("/", methods=["GET"])
def index():
    return jsonify({"service": "CampusConnect API", "status": "ok"})


@app.route("/api/events", methods=["GET", "POST", "OPTIONS"])
def list_events():
    if request.method == "OPTIONS":
        return "", 204
    try:
        if request.method == "POST":
            result = supabase.table("events").insert(request.get_json(silent=True) or {}).execute()
            return jsonify(result.data[0]), 201
        result = supabase.table("events").select("*").execute()
        return jsonify(result.data), 200
    except APIError as error:
        return jsonify({"error": "Could not load events", "details": str(error)}), 500


@app.route("/api/events/<event_id>", methods=["GET", "PATCH", "DELETE", "OPTIONS"])
def get_event(event_id):
    if request.method == "OPTIONS":
        return "", 204
    try:
        if request.method == "DELETE":
            supabase.table("registrations").delete().eq("event_id", event_id).execute()
            supabase.table("events").delete().eq("id", event_id).execute()
            return jsonify({"ok": True}), 200
        if request.method == "PATCH":
            result = supabase.table("events").update(request.get_json(silent=True) or {}).eq("id", event_id).execute()
            if not result.data:
                return jsonify({"error": "Event not found"}), 404
            return jsonify(result.data[0]), 200
        result = (
            supabase.table("events")
            .select("*")
            .eq("id", event_id)
            .maybe_single()
            .execute()
        )
        if not result.data:
            return jsonify({"error": "Event not found"}), 404
        return jsonify(result.data), 200
    except APIError as error:
        return jsonify({"error": "Could not load event", "details": str(error)}), 500


@app.route("/api/registrations", methods=["POST", "OPTIONS"])
def create_registration():
    if request.method == "OPTIONS":
        return "", 204

    payload = request.get_json(silent=True) or {}
    user_id = payload.get("user_id")
    event_id = payload.get("event_id")
    if not user_id or not event_id:
        return jsonify({"error": "user_id and event_id are required"}), 400

    try:
        result = supabase.rpc("register_for_event", {"p_user_id": user_id, "p_event_id": event_id}).execute()
        data = result.data
        if isinstance(data, list):
            data = data[0] if data else None
        if not data:
            return jsonify({"error": "Registration could not be created"}), 409
        if isinstance(data, dict) and data.get("error"):
            return jsonify({"error": data["error"]}), 409
        if isinstance(data, dict) and data.get("registration"):
            data = data["registration"]
        return jsonify(data), 201
    except APIError as error:
        # A unique constraint on (user_id, event_id) also protects against
        # simultaneous duplicate requests.
        error_code = getattr(error, "code", None)
        status = 409 if error_code in {"23505", "P0001", "P0002"} else 500
        if status == 409:
            message = str(error).splitlines()[0]
        elif error_code == "PGRST202":
            message = "Registration setup is incomplete. Apply backend/migrations/001_atomic_event_registration.sql in Supabase."
        else:
            message = "Could not create registration"
        return jsonify({"error": message, "details": str(error)}), status


@app.route("/api/registrations/<registration_id>", methods=["DELETE", "OPTIONS"])
def delete_registration(registration_id):
    if request.method == "OPTIONS":
        return "", 204
    user_id = request.args.get("user_id")
    if not user_id:
        return jsonify({"error": "user_id query parameter is required"}), 400
    try:
        result = supabase.rpc(
            "cancel_event_registration",
            {"p_registration_id": registration_id, "p_user_id": user_id},
        ).execute()
        data = result.data
        if isinstance(data, list):
            data = data[0] if data else None
        if not data:
            return jsonify({"error": "Registration not found"}), 404
        return jsonify({"ok": True}), 200
    except APIError as error:
        return jsonify({"error": "Could not delete registration", "details": str(error)}), 500


@app.route("/api/me/registrations", methods=["GET", "OPTIONS"])
def my_registrations():
    if request.method == "OPTIONS":
        return "", 204
    user_id = request.args.get("user_id")
    if not user_id:
        return jsonify({"error": "user_id query parameter is required"}), 400
    try:
        result = (
            supabase.table("registrations")
            .select("*, events(*)")
            .eq("user_id", user_id)
            .execute()
        )
        return jsonify(result.data), 200
    except APIError as error:
        return jsonify({"error": "Could not load registrations", "details": str(error)}), 500


@app.route("/api/events/<event_id>/registrations", methods=["GET", "OPTIONS"])
def event_registrations(event_id):
    if request.method == "OPTIONS":
        return "", 204
    try:
        event = (
            supabase.table("events")
            .select("id")
            .eq("id", event_id)
            .maybe_single()
            .execute()
        )
        if not event.data:
            return jsonify({"error": "Event not found"}), 404
        result = (
            supabase.table("registrations")
            .select("*, users(id, email, role)")
            .eq("event_id", event_id)
            .execute()
        )
        return jsonify(result.data), 200
    except APIError as error:
        return jsonify({"error": "Could not load event registrations", "details": str(error)}), 500


if __name__ == "__main__":
    app.run(debug=False)
