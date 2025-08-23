@echo off
echo 🚀 Starting Chainlit AI Chat Assistant...
echo.

REM Check if virtual environment exists
if exist ".venv\Scripts\python.exe" (
    echo 🐍 Using virtual environment
    .venv\Scripts\python.exe -m chainlit run src\app.py -w --port 8000
) else (
    echo 🐍 Using system Python
    python -m chainlit run src\app.py -w --port 8000
)

echo.
echo 🛑 Application stopped
pause
