@echo off
title Aegis-Grid Core World-Engine Launcher
echo ──────────────────────────────────────────────────────────
echo  [LAUNCHER]: Initializing Aegis-Grid Runtime Environment...
echo ──────────────────────────────────────────────────────────
echo.

:: Check for python installation
where python >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR]: Python interpreter not found in system variables.
    pause
    exit /b
)

:: Run the engine execution loop
python game.py
pause