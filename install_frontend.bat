@echo off
echo Installing FraudGuard Frontend...
echo.

REM Change to frontend directory
cd frontend

REM Set execution policy for this session
powershell -Command "Set-ExecutionPolicy -ExecutionPolicy Bypass -Scope Process -Force"

echo Installing Node.js dependencies...
call npm install

if %ERRORLEVEL% EQU 0 (
    echo.
    echo ✅ Dependencies installed successfully!
    echo.
    echo Starting React development server...
    call npm start
) else (
    echo.
    echo ❌ Installation failed. Trying alternative method...
    echo.
    echo Please try running Command Prompt as Administrator and run:
    echo cd "C:\Users\Ryan\Desktop\fraud detector\frontend"
    echo npm install
    echo npm start
    pause
)

