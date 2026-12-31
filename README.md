# CampusConnect

Campus event platform with a React/Vite frontend, Flask API, and Supabase storage.

## Frontend

From `frontend/`, copy `.env.example` to `.env` and set `VITE_API_URL` to the Flask API URL (default `http://127.0.0.1:5000`). Install Node.js dependencies and run:

```powershell
npm install
npm run dev
```

The role switcher is a workspace view selector, not authentication. Enter a real existing `users.id` in the top bar to view/register as that student. No Supabase key is exposed to the browser. The frontend refreshes from the API every 12 seconds and whenever the browser regains focus.

## Deploy the frontend to Vercel

Import this repository into Vercel and set **Root Directory** to `frontend`. Use the `npm install` install command, `npm run build` build command, and `dist` output directory. `frontend/vercel.json` contains the build/output settings and an SPA rewrite for Vercel routes. Use Node.js 20.19 or newer (Node 22.x is recommended).

Add this Vercel environment variable for Production, Preview, and Development:

| Name | Value |
| --- | --- |
| `VITE_API_URL` | The HTTPS origin of your Render API, for example `https://campusconnect-api.onrender.com` (no trailing slash) |

Redeploy after changing the variable because Vite embeds `VITE_*` values at build time. The browser must call the Render HTTPS URL; a production build will show a clear error if the URL is missing or uses HTTP. The Flask API allows the required GET, POST, PATCH, DELETE, and OPTIONS requests and JSON/Authorization headers through CORS.

In Render, set `SUPABASE_URL` and `SUPABASE_SERVICE_ROLE_KEY` as backend environment variables. The service-role key is only used by Flask and must never be added to Vercel or any `VITE_*` variable. `SUPABASE_PUBLISHABLE_KEY` remains an optional local fallback.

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

## Database setup

Apply `backend/migrations/001_atomic_event_registration.sql` in the Supabase SQL Editor. It adds a unique `(user_id, event_id)` index, an atomic registration RPC that checks event status and capacity, and a cancellation RPC. The existing `events` table needs an `id`, `capacity`, and `status` field; event editing/creation also uses `title`, `category`, `date`, `time`, `venue`, and `description`. `registrations` needs `id`, `user_id`, and `event_id`; registered-student details use the existing `users(id, email, role)` relationship. UUID identifiers are expected by both RPCs. If the current schema uses another date or title column name, update the frontend payload mapping and/or migration to match before use.

## API routes

| Method | Path | Purpose |
| --- | --- | --- |
| GET | `/` | Health check |
| GET | `/api/events` | List events |
| GET | `/api/events/<event_id>` | Get one event |
| POST | `/api/events` | Create an event |
| PATCH | `/api/events/<event_id>` | Update or close/reopen an event |
| DELETE | `/api/events/<event_id>` | Delete an event and its registrations |
| POST | `/api/registrations` | Register a user; JSON body requires `user_id` and `event_id` |
| DELETE | `/api/registrations/<registration_id>?user_id=<id>` | Cancel a student's registration |
| GET | `/api/me/registrations?user_id=<id>` | List a user's registrations |
| GET | `/api/events/<event_id>/registrations` | List registrations for an event |

All API routes accept CORS preflight requests. Configure Supabase policies to allow the Flask backend key to perform the listed reads and writes. Do not place service-role keys in frontend environment variables.

## Deploy to Render

This repository includes `render.yaml`. In Render, create a Blueprint from the GitHub repository and provide `SUPABASE_URL` and `SUPABASE_PUBLISHABLE_KEY` when prompted. The service builds from `backend/`, installs `backend/requirements.txt`, starts with Gunicorn, and checks `/` for health. The deployed URL is the API base URL.

## GitHub checklist

- Commit source and deployment files, including `render.yaml` and `backend/requirements.txt`.
- Keep `.env`, virtual environments, and Python cache files untracked; `.gitignore` covers them.
- If a real key was ever committed or shared, rotate it in Supabase before deploying.
