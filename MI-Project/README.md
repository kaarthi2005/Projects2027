# LinguaAI — AI-Powered English Learning Platform

LinguaAI is an AI-powered English communication platform built with Next.js 16 (React 19, Tailwind CSS v4, Framer Motion) and FastAPI (Python, SQLite, Ollama AI integration).

---

## 🚀 How to Run Locally

### Option 1: Double-Click Launcher (Recommended for Windows)
Simply double-click **[run.bat](file:///c:/Users/kaart/OneDrive/Desktop/Ml-Project/run.bat)** in the root folder. It will launch both backend and frontend servers in separate windows automatically.

---

### Option 2: Run via Terminal

#### 1. Start Backend API
```bash
cd backend
venv\Scripts\python.exe -m uvicorn app.main:app --port 8000 --reload
```
- API Endpoint: `http://localhost:8000`
- API Documentation (Swagger UI): `http://localhost:8000/docs`

#### 2. Start Frontend App
```bash
cd frontend
npm run dev
```
- Web Application: `http://localhost:3000`

---

## 📂 Project Structure

```
Ml-Project/
├── run.bat                 # One-click Windows runner
├── run.ps1                 # PowerShell launcher
├── backend/                # FastAPI Python application
│   ├── app/                # API routes, models, schemas, and AI services
│   ├── sql_app.db          # SQLite database
│   ├── requirements.txt    # Python dependencies
│   └── .env                # Backend environment configuration
└── frontend/               # Next.js 16 web application
    ├── src/app/            # App router pages (dashboard, speaking, listening, reading, writing)
    ├── src/components/     # UI components (Navbar, AIChatbot, ThemeProvider, AuthProvider)
    ├── package.json        # Node dependencies
    └── .env.local          # Frontend API URL configuration
```
