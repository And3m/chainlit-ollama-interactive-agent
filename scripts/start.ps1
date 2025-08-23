# Chainlit AI Chat Assistant - PowerShell Launcher
# Enhanced startup script for Windows

Write-Host "🚀 Starting Chainlit AI Chat Assistant..." -ForegroundColor Cyan
Write-Host ""

# Get the script and project directories
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$ProjectRoot = Split-Path -Parent $ScriptDir

# Change to project root
Set-Location $ProjectRoot

Write-Host "📁 Project Root: $ProjectRoot" -ForegroundColor Green

# Check if virtual environment exists
$VenvPath = Join-Path $ProjectRoot ".venv"
$VenvPython = Join-Path $VenvPath "Scripts\python.exe"

if (Test-Path $VenvPath) {
    Write-Host "🐍 Using virtual environment" -ForegroundColor Green
    $PythonExe = $VenvPython
} else {
    Write-Host "⚠️  Virtual environment not found. Creating one..." -ForegroundColor Yellow
    python -m venv .venv
    $PythonExe = $VenvPython
    
    Write-Host "📦 Installing dependencies..." -ForegroundColor Yellow
    & $PythonExe -m pip install --upgrade pip
    & $PythonExe -m pip install -r requirements.txt
}

# Check if Ollama is installed
try {
    $OllamaCheck = ollama --version 2>$null
    if ($OllamaCheck) {
        Write-Host "✅ Ollama is installed" -ForegroundColor Green
        
        # Check if model exists
        $ModelList = ollama list 2>$null
        if ($ModelList -notmatch "llama3.2:3b") {
            Write-Host "📥 Downloading llama3.2:3b model..." -ForegroundColor Yellow
            ollama pull llama3.2:3b
        } else {
            Write-Host "✅ Model llama3.2:3b is ready" -ForegroundColor Green
        }
    }
} catch {
    Write-Host "⚠️  Ollama not found. Please install it from https://ollama.ai/download/windows" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "Press Enter to continue anyway, or Ctrl+C to exit..." -ForegroundColor Gray
    Read-Host
}

# Start the application
Write-Host ""
Write-Host "🎯 Starting Chainlit application..." -ForegroundColor Cyan
Write-Host "🌐 Access the app at http://localhost:8000" -ForegroundColor Green
Write-Host ""
Write-Host "Press Ctrl+C to stop the application" -ForegroundColor Gray
Write-Host ""

# Run Chainlit
try {
    & $PythonExe -m chainlit run (Join-Path $ProjectRoot "src\app.py") -w --port 8000
} catch {
    Write-Host "❌ Error starting application: $_" -ForegroundColor Red
    Write-Host ""
    Write-Host "Press Enter to exit..." -ForegroundColor Gray
    Read-Host
    exit 1
}

Write-Host ""
Write-Host "🛑 Application stopped" -ForegroundColor Yellow
Write-Host "Press Enter to exit..." -ForegroundColor Gray
Read-Host
