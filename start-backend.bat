@echo off
echo ================================
echo   AI Resume Screener - Backend
echo ================================
cd /d "%~dp0server"

if not exist "venv\Scripts\python.exe" (
    echo Creating Python virtual environment...
    python -m venv venv
    echo Installing dependencies...
    venv\Scripts\pip install -r requirements.txt
)

echo Starting FastAPI server on http://localhost:8000
echo API docs available at http://localhost:8000/docs
echo.
venv\Scripts\python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
