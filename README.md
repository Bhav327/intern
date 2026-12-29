# InternPilot AI

AI-powered internship discovery and application assistant built with React, Vite, FastAPI, SQLAlchemy, and SQLite/PostgreSQL.

## Features in this MVP
- Student registration/login with signed bearer tokens and hashed passwords
- Student profile and resume upload (PDF/DOCX, 5 MB limit)
- Searchable internship directory and save-for-later application tracking
- Transparent skill-overlap internship recommendations
- Starter career assistant for resume/interview/internship questions
- Admin-only internship creation/deactivation and stats
- Swagger API docs, Docker Compose, a basic test, and CI workflow

**Important:** This is a development MVP, not a production-ready hiring platform. Seed or import only verified internships. The matching score is a simple heuristic, not a validated predictive model. The assistant is rule-based. Before public deployment, configure a strong secret, enforce rate limits, add email verification/password reset, validate uploads by file content, add audit logs, privacy/retention controls, proper admin provisioning, backups, HTTPS, and security testing.

## 1. Requirements
- Python 3.11 or 3.12
- Node.js 20+ (Node 22 recommended)
- VS Code

## 2. Run backend (PowerShell)
```powershell
cd InternPilot-AIackend
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
uvicorn app.main:app --reload
```
If PowerShell blocks activation, run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` in that terminal, then activate again. API docs: http://localhost:8000/docs

## 3. Run frontend (second terminal)
```powershell
cd InternPilot-AIrontend
npm install
npm run dev
```
Open http://localhost:5173. The frontend uses `http://localhost:8000/api` by default. To change it, create `frontend/.env` with `VITE_API_URL=http://localhost:8000/api` and restart Vite.

## 4. Add sample internship data
Open `http://localhost:8000/docs`, expand `POST /api/admin/internships`. Admin endpoints require an admin account. For local testing, promote a user manually using Python from the `backend` directory:
```powershell
python -c "from app.database import SessionLocal; from app.models import User; db=SessionLocal(); u=db.query(User).filter_by(email='you@example.com').first(); u.role='admin'; db.commit(); db.close(); print('Admin enabled')"
```
Register through the website first, then replace the email in the command with your registered email. Sign out and sign back in after promotion. Use the token via Swagger's Authorize button (enter `Bearer YOUR_TOKEN`) to create listings. Only use this local-only promotion method during development.

Example JSON for `POST /api/admin/internships`:
```json
{
  "title": "Python Developer Intern",
  "company": "Example Technologies",
  "location": "Bengaluru / Hybrid",
  "description": "Assist with Python APIs, testing, and backend features.",
  "required_skills": "Python, SQL, FastAPI, Git",
  "stipend": "₹10,000 per month",
  "duration": "3 months",
  "apply_url": "https://example.com/careers"
}
```
Replace example company and URL with a real, verified opportunity before publishing.

## 5. Docker Compose
From the repository root:
```powershell
docker compose -f Docker\docker-compose.yml up --build
```
This starts PostgreSQL, backend and frontend containers. For a deployed frontend, configure `VITE_API_URL` to the publicly reachable API URL at build time. The current compose default is for local development and should not be used as-is on the public internet.

## Project structure
- `backend/app/api/`: API routers
- `backend/app/models/`: SQLAlchemy tables
- `backend/app/schemas/`: request/response validation
- `backend/app/services/`: matching business logic
- `backend/app/ai/`: starter assistant
- `frontend/src/`: React application
- `AI/`, `Data/`: reserved for optional ML artifacts and datasets
- `Docker/`, `Kubernetes/`, `GitHubActions/`: deployment/CI scaffolding
