@echo off
REM AI-Powered Security Ideas Dashboard - Windows Quick Start

cls
echo.
echo 🚀 Starting AI-Powered Security Ideas Dashboard...
echo.
echo 📍 Starting HTTP server on port 5002...
echo.
timeout /t 2 /nobreak
echo ✨ Dashboard ready!
echo.
echo ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
echo 🎯 Open your browser to: http://localhost:5002
echo ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
echo.
echo 📋 Features:
echo   • 25 creative security ideas
echo   • Search ^& filter by category
echo   • Copy-paste Cursor prompts
echo   • Professional cybersecurity dashboard
echo.
echo 🎓 Session workflow:
echo   1. Pick an idea from the dashboard
echo   2. Click 'View Details ^& Prompt'
echo   3. Click 'COPY' button
echo   4. Paste into Cursor
echo   5. See Claude's security analysis live
echo.
echo 💡 Press Ctrl+C to stop the server
echo.

python -m http.server 5002
