#!/bin/bash

echo "🚀 Starting Chainlit AI Chat Assistant..."
echo ""

# Get the directory of this script
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
PROJECT_ROOT="$(dirname "$SCRIPT_DIR")"

# Change to project root
cd "$PROJECT_ROOT"

echo "📁 Project Root: $PROJECT_ROOT"

# Check if virtual environment exists
if [ -d ".venv" ]; then
    echo "🐍 Using virtual environment"
    source .venv/bin/activate
else
    echo "⚠️  Virtual environment not found. Creating one..."
    python3 -m venv .venv
    source .venv/bin/activate
    echo "📦 Installing dependencies..."
    pip install --upgrade pip
    pip install -r requirements.txt
fi

# Check if Ollama is installed
if ! command -v ollama &> /dev/null; then
    echo "⚠️  Ollama not found. Please install it from https://ollama.ai"
    echo ""
    read -p "Press Enter to continue anyway, or Ctrl+C to exit..."
fi

# Check if the model exists
if command -v ollama &> /dev/null; then
    if ! ollama list | grep -q "llama3.2:3b"; then
        echo "📥 Downloading llama3.2:3b model..."
        ollama pull llama3.2:3b
    else
        echo "✅ Model llama3.2:3b is ready"
    fi
fi

# Start the application
echo ""
echo "🎯 Starting Chainlit application..."
echo "🌐 Access the app at http://localhost:8000"
echo ""

chainlit run src/app.py -w --port 8000

echo ""
echo "🛑 Application stopped"
