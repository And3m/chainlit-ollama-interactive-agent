#!/usr/bin/env python3
"""
Chainlit AI Chat Assistant - Startup Script
Professional startup script for the AI Chat Assistant
"""

import sys
import subprocess
import os
from pathlib import Path

def main():
    """Main startup function"""
    # Get the project root directory (parent of scripts folder)
    script_dir = Path(__file__).parent
    project_root = script_dir.parent
    src_dir = project_root / "src"
    
    # Change to project directory
    os.chdir(project_root)
    
    print("🚀 Starting Chainlit AI Chat Assistant...")
    print(f"📁 Project Root: {project_root}")
    print(f"📁 Source Directory: {src_dir}")
    
    # Check if virtual environment exists
    venv_path = project_root / ".venv"
    if venv_path.exists():
        if sys.platform == "win32":
            python_executable = venv_path / "Scripts" / "python.exe"
        else:
            python_executable = venv_path / "bin" / "python"
    else:
        python_executable = "python"
    
    print(f"🐍 Python Executable: {python_executable}")
    
    # Run the chainlit app
    try:
        cmd = [
            str(python_executable), 
            "-m", "chainlit", "run", 
            str(src_dir / "app.py"), 
            "-w", "--port", "8000"
        ]
        print(f"🎯 Running: {' '.join(cmd)}")
        subprocess.run(cmd, check=True)
    except subprocess.CalledProcessError as e:
        print(f"❌ Error starting application: {e}")
        sys.exit(1)
    except KeyboardInterrupt:
        print("\n🛑 Application stopped by user")
        sys.exit(0)

if __name__ == "__main__":
    main()
