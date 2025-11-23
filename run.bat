@echo off
chcp 65001 >nul
echo Starting SentinelWatch Host IDS...
echo.
echo Dashboard will be available at: http://localhost:5000
echo Press Ctrl+C to stop
echo.

python main.py

pause