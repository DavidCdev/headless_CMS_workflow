# Payload CMS Simulation (FastAPI)

✅ **Overview**

This project simulates a customized headless CMS workflow (inspired by Payload CMS) using FastAPI and PostgreSQL. It demonstrates:

- Flexible authentication (API key OR JWT bearer tokens) 🔐
- Content ingestion and publication flow (draft → published) 📝➡️📣
- Translation management with approval workflow 🌐✅
- Media handling (file upload metadata + simple storage) 🖼️
- Admin panel operations (user creation, role management) 👤🔧

---

## Quick start 🔧

1. Copy `.env.example` to `.env` and edit secrets if needed.
2. Start PostgreSQL (recommended):

   docker-compose up -d

3. Install Python dependencies and run the app (or use an environment of your choice):

   pip install -r requirements.txt
   uvicorn app.main:app --reload

4. API docs available at `http://127.0.0.1:8000/docs` ✅

---

## Specialized Features 💡

### Flexible API authentication
- Accepts either an API key header `X-API-Key` or a Bearer JWT token.
- API keys are perfect for server-to-server or CLI usage (admin simulation script uses this).
- JWT is provided by the `/auth/token` endpoint using a username/password flow.

### Content publication flow
- POST `/content/ingest` creates content in `draft` status.
- POST `/content/{id}/publish` changes status to `published` (permission checks applied).

### Translation management
- POST `/translations/` to add a translation for a piece of content.
- POST `/translations/{id}/approve` to approve a translation (editor/admin only).

### Media handling
- POST `/media/upload` accepts file uploads (stores file under `app/media` and saves metadata in DB).
- GET `/media/` lists uploaded media metadata.

### Admin role management
- Admin-only endpoints under `/admin` allow creating users and promoting roles.
- Roles supported: `admin`, `editor`, `contributor`.

---

## Simulating an Admin Panel
- `scripts/admin_sim.py` contains a small script that simulates admin actions using the API key.
- It demonstrates ingesting content and uploading media programmatically.

---

## DB & Migrations
- This demo creates tables automatically on startup via SQLAlchemy's `Base.metadata.create_all()`.
- For real projects, add Alembic for proper migrations.

---

## Tests
- Simple tests are available in `tests/test_endpoints.py` and can be run via `pytest`.

---

If you want, I can add: ✅ Dockerfile + production Uvicorn configuration, ✅ Alembic migrations, ✅ extended admin UI mock (React), or ✅ role-based permission decorators. Which would you like next? 💬

