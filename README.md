# MediQueue Pro

MediQueue Pro is a healthcare SaaS foundation for managing patient queues and live operational updates.

## Architecture

- **Backend:** Python 3.12, FastAPI, Pydantic v2, SQLAlchemy 2, Alembic, and MySQL 8.
- **Frontend:** React, TypeScript, Vite, Tailwind CSS, React Router, and Axios.
- **Real-time updates:** WebSockets will be introduced after the core foundation is approved.
- **Structure:** `backend/` owns the API and migrations; `frontend/` owns the browser application.

## Prerequisites

- Windows PowerShell
- Python 3.12
- Node.js 24+
- npm 11+
- Git
- MySQL 8 (needed when database-backed modules are added)

## Initial setup

Open **PowerShell** at `D:\Projects\MediQueuePro`.

```powershell
cd D:\Projects\MediQueuePro
py -3.12 -m venv backend/.venv
.\backend\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r backend/requirements.txt
Copy-Item .\backend\.env.example .\backend\.env
cd backend
python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

Open a **second PowerShell terminal**:

```powershell
cd D:\Projects\MediQueuePro\frontend
npm install
npm run dev
```

## Verification

- Backend health: http://127.0.0.1:8000/api/health
- API documentation: http://127.0.0.1:8000/docs
- Frontend: http://localhost:5173

Stop either server with `Ctrl+C` in its terminal.
