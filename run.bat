@echo off
echo ========================================
echo   AI Digital Twin Agriculture V2
echo ========================================
echo.

:: Set project directory
set PROJECT_DIR=%~dp0
cd /d %PROJECT_DIR%

:: Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

:: Check if venv activated
if errorlevel 1 (
    echo Failed to activate virtual environment!
    echo Please run: python -m venv venv
    pause
    exit /b 1
)

:: Kill any existing processes on port 8000
echo Stopping any existing servers...
for /f "tokens=5" %%a in ('netstat -aon ^| find ":8000" ^| find "LISTENING"') do taskkill /F /PID %%a 2>nul

:: Start backend in new window
echo Starting Backend Server...
start "Backend Server" cmd /k "cd /d %PROJECT_DIR% && call venv\Scripts\activate.bat && python -m uvicorn backend.main_api_v2:app --reload --host 127.0.0.1 --port 8000"

:: Wait for backend to initialize
echo Waiting for backend to start...
timeout /t 5 /nobreak

:: Test backend
echo Testing backend connection...
python -c "import requests; print(requests.get('http://127.0.0.1:8000/').json())" 2>nul

if errorlevel 1 (
    echo Warning: Backend might not be responding yet
    echo Check the Backend Server window for errors
)

:: Start dashboard
echo Starting Dashboard...
start "Dashboard" cmd /k "cd /d %PROJECT_DIR% && call venv\Scripts\activate.bat && streamlit run frontend/dashboard_v2.py"

echo.
echo ========================================
echo System is starting...
echo Backend: http://127.0.0.1:8000
echo Dashboard: http://localhost:8501
echo ========================================
echo.
echo Check the new windows for detailed output.
echo.
pause