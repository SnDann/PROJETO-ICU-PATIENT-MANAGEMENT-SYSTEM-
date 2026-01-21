@echo off
REM ICU Patient Management System - Run Both Interfaces (Windows Batch)
REM This script starts both CLI and Web interfaces in separate terminal windows

echo.
echo ============================================================
echo   ICU Patient Management System - Starting Both Interfaces
echo ============================================================
echo.

REM Set default port for Web (can be overridden)
set ICU_WEB_PORT=5000
set ICU_DB_FILE=icu_patients.db
set ICU_ENVIRONMENT=development

echo [1/2] Starting CLI Interface...
echo.
start "ICU CLI Interface" /D %CD% cmd /k "python cli_improved.py"

echo.
echo Waiting 2 seconds for CLI to start...
timeout /t 2 /nobreak

echo.
echo [2/2] Starting Web Interface on port %ICU_WEB_PORT%...
echo.
start "ICU Web Interface" /D %CD% cmd /k "set ICU_WEB_PORT=%ICU_WEB_PORT% && python app.py"

echo.
echo ============================================================
echo   Both interfaces started in separate windows
echo.
echo   CLI will run in:     "ICU CLI Interface" window
echo   Web will run in:     "ICU Web Interface" window
echo   Web URL:             http://127.0.0.1:%ICU_WEB_PORT%
echo   Database:            %ICU_DB_FILE%
echo   Environment:         %ICU_ENVIRONMENT%
echo.
echo   Close any window to stop that interface
echo ============================================================
echo.

pause
