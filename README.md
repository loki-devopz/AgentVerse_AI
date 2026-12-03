# AgentVerse AI — Full-Stack Starter

A local-first learning and automation platform for AI agents. Includes a React + TypeScript dashboard and a FastAPI backend, SQLite persistence, safe registered tools, optional OpenAI-powered execution, memory, planning, multi-agent demo workflow, execution history, and analytics.

## Requirements
- Windows 10/11
- Python 3.11+
- Node.js 20+ and npm
- VS Code (recommended)
- An OpenAI API key is optional. Without it, deterministic demo mode is available.

## Quick start (Windows PowerShell)

1. Extract the ZIP.
2. Open PowerShell in the extracted `AgentVerse_AI_Full_Project` folder.
3. Run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\start-dev.ps1
```

The script creates the Python virtual environment, installs backend dependencies, installs frontend dependencies, then opens backend and frontend in separate PowerShell windows.

- Frontend: http://localhost:5173
- Backend API: http://127.0.0.1:8000
- API docs: http://127.0.0.1:8000/docs

To stop: close the two spawned terminal windows.

## Configure OpenAI (optional)
Copy `backend/.env.example` to `backend/.env`, then set `OPENAI_API_KEY`. Never commit `.env`.

If no key is configured, the app runs in demo mode. Demo mode demonstrates the complete UI/API flow but does not call a real LLM.

## Run manually

### Terminal 1 — backend
```powershell
cd backend
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env -ErrorAction SilentlyContinue
uvicorn app.main:app --reload
```

### Terminal 2 — frontend
```powershell
cd frontend
npm install
npm run dev
```

## Tests
Backend:
```powershell
cd backend
.\.venv\Scripts\Activate.ps1
pytest -q
```

Frontend:
```powershell
cd frontend
npm run build
```

## Project layout
- `backend/app/api`: REST endpoints
- `backend/app/agents`: single-agent and multi-agent orchestration
- `backend/app/tools`: safe, explicitly registered tools
- `backend/app/memory`: SQLite-backed memory store
- `frontend/src`: React pages, navigation, API client

## Included capabilities
- Agent CRUD and execution history
- Goal planning and visible execution summaries (no hidden chain-of-thought)
- Calculator, date/time, CSV preview/analysis, and text summarizer tools
- Save/search/clear memory
- Sequential multi-agent demo workflow
- Dashboard metrics and execution records
- Learning modules for agent fundamentals
- OpenAI integration when an API key is configured

## Safety notes
The code does not run arbitrary shell commands or arbitrary user Python. Tool execution is allow-listed. Treat web/retrieved content as untrusted. Add authentication, authorization, rate limiting, deployment secrets management, and stronger tenant isolation before public deployment.
