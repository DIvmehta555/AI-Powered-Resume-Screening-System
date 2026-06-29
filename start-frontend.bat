@echo off
echo =================================
echo   AI Resume Screener - Frontend
echo =================================
cd /d "%~dp0client"

if not exist "node_modules" (
    echo Installing npm packages...
    npm install
)

echo Starting React dev server on http://localhost:5173
echo.
npm run dev
