# CampusConnect API

Flask API for CampusConnect events and registrations. Data is stored in Supabase.

## Local setup

Use Python 3.12 or newer. From the project root:

```powershell
cd backend
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Set `SUPABASE_URL` and `SUPABASE_PUBLISHABLE_KEY` in `backend/.env`, then run:

```powershell
python app.py
```

The API listens locally on `http://127.0.0.1:5000`. Do not commit `.env` or place secret/service-role keys in browser code.

## API routes

| Method | Path | Purpose |
| --- | --- | --- |
| GET | `/` | Health check |
| GET | `/api/events` | List events |
| GET | `/api/events/<event_id>` | Get one event |
| POST | `/api/registrations` | Register a user; JSON body requires `user_id` and `event_id` |
| GET | `/api/me/registrations?user_id=<id>` | List a user's registrations |
| GET | `/api/events/<event_id>/registrations` | List registrations for an event |

All API routes accept CORS preflight requests. The Supabase project must contain `events` and `registrations` tables with the columns queried by the API (`id`, `capacity`, `user_id`, `event_id`); the event registration listing also queries `users(id, email, role)`. Configure Supabase policies and constraints for these queries, including a unique constraint on `(user_id, event_id)`.

## Deploy to Render

This repository includes `render.yaml`. In Render, create a Blueprint from the GitHub repository and provide `SUPABASE_URL` and `SUPABASE_PUBLISHABLE_KEY` when prompted. The service builds from `backend/`, installs `backend/requirements.txt`, starts with Gunicorn, and checks `/` for health. The deployed URL is the API base URL.

## GitHub checklist

- Commit source and deployment files, including `render.yaml` and `backend/requirements.txt`.
- Keep `.env`, virtual environments, and Python cache files untracked; `.gitignore` covers them.
- If a real key was ever committed or shared, rotate it in Supabase before deploying.
