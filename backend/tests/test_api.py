import os
import unittest
from unittest.mock import patch

os.environ.setdefault("SUPABASE_URL", "https://example.supabase.co")
os.environ.setdefault("SUPABASE_PUBLISHABLE_KEY", "test-key")

import app as api


EVENT = {
    "id": "00000000-0000-0000-0000-000000000001",
    "title": "Test event",
    "status": "Open",
    "capacity": 2,
}
USER_ID = "00000000-0000-0000-0000-000000000002"
REGISTRATION = {
    "id": "00000000-0000-0000-0000-000000000003",
    "event_id": EVENT["id"],
    "user_id": USER_ID,
}


class Query:
    def __init__(self, database, table):
        self.database = database
        self.table_name = table
        self.operation = "select"
        self.columns = "*"
        self.payload = None
        self.filters = {}
        self.single = False

    def select(self, columns="*"):
        self.operation, self.columns = "select", columns
        return self

    def insert(self, payload):
        self.operation, self.payload = "insert", payload
        return self

    def update(self, payload):
        self.operation, self.payload = "update", payload
        return self

    def delete(self):
        self.operation = "delete"
        return self

    def eq(self, column, value):
        self.filters[column] = value
        return self

    def maybe_single(self):
        self.single = True
        return self

    def execute(self):
        return self.database.execute(self)


class FakeSupabase:
    def table(self, name):
        return Query(self, name)

    def execute(self, query):
        if query.operation == "insert":
            return Result([query.payload])

        if query.table_name == "events":
            if query.operation == "delete":
                return Result([])
            if query.operation == "update":
                return Result([{**EVENT, **query.payload}])
            if query.single:
                return Result(EVENT)
            return Result([EVENT])

        if query.table_name == "registrations":
            if query.operation == "delete":
                return Result([REGISTRATION])
            if query.columns == "id":
                return Result([{"id": REGISTRATION["id"]}])
            return Result([REGISTRATION])

        raise AssertionError(f"Unexpected table: {query.table_name}")

    def rpc(self, name, params):
        if name == "register_for_event":
            return RpcCall(REGISTRATION)
        if name == "cancel_event_registration":
            return RpcCall(REGISTRATION)
        raise AssertionError(f"Unexpected RPC: {name}")


class Result:
    def __init__(self, data):
        self.data = data


class RpcCall:
    def __init__(self, data):
        self.data = data

    def execute(self):
        return Result(self.data)


class ApiContractTests(unittest.TestCase):
    def setUp(self):
        self.database = FakeSupabase()
        self.db_patch = patch.object(api, "supabase", self.database)
        self.db_patch.start()
        self.addCleanup(self.db_patch.stop)
        self.client = api.app.test_client()

    def test_health_and_event_list(self):
        self.assertEqual(self.client.get("/").status_code, 200)
        response = self.client.get("/api/events")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json, [EVENT])

    def test_event_create_read_update_and_delete(self):
        created = self.client.post("/api/events", json=EVENT)
        self.assertEqual(created.status_code, 201)
        self.assertEqual(self.client.get(f"/api/events/{EVENT['id']}").status_code, 200)
        updated = self.client.patch(f"/api/events/{EVENT['id']}", json={"title": "Updated"})
        self.assertEqual(updated.status_code, 200)
        self.assertEqual(updated.json["title"], "Updated")
        self.assertEqual(self.client.delete(f"/api/events/{EVENT['id']}").status_code, 200)

    def test_register_cancel_and_registration_reads(self):
        registered = self.client.post(
            "/api/registrations", json={"user_id": USER_ID, "event_id": EVENT["id"]}
        )
        self.assertEqual(registered.status_code, 201)
        self.assertEqual(registered.json, REGISTRATION)

        mine = self.client.get(f"/api/me/registrations?user_id={USER_ID}")
        self.assertEqual(mine.status_code, 200)
        self.assertEqual(mine.json, [REGISTRATION])

        roster = self.client.get(f"/api/events/{EVENT['id']}/registrations")
        self.assertEqual(roster.status_code, 200)
        self.assertEqual(roster.json, [REGISTRATION])

        cancelled = self.client.delete(
            f"/api/registrations/{REGISTRATION['id']}?user_id={USER_ID}"
        )
        self.assertEqual(cancelled.status_code, 200)
        self.assertEqual(cancelled.json, {"ok": True})

    def test_cors_preflight_allows_frontend_methods_and_headers(self):
        response = self.client.options("/api/registrations")
        self.assertEqual(response.status_code, 204)
        self.assertEqual(response.headers["Access-Control-Allow-Origin"], "*")
        self.assertIn("PATCH", response.headers["Access-Control-Allow-Methods"])
        self.assertIn("DELETE", response.headers["Access-Control-Allow-Methods"])
        self.assertIn("Content-Type", response.headers["Access-Control-Allow-Headers"])

    def test_registration_requires_both_ids(self):
        response = self.client.post("/api/registrations", json={"user_id": USER_ID})
        self.assertEqual(response.status_code, 400)


if __name__ == "__main__":
    unittest.main()
