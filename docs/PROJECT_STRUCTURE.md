# 📁 Project Structure

## Directory Organization

```
chainlit-ollama-interactive-agent/
├── src/                    # Source code
│   ├── app.py             # Main Chainlit application
│   └── config.py          # Configuration management
├── docs/                   # Documentation
│   ├── chainlit.md        # Chainlit welcome page
│   └── PROJECT_STRUCTURE.md  # This file
├── assets/                 # Static assets
│   ├── script.js          # Frontend JavaScript
│   └── style.css          # Custom styling
├── scripts/                # Automation scripts
│   ├── start.py           # Python launcher
│   └── start.bat          # Windows batch launcher
├── logs/                   # Application logs
├── data/                   # Data storage
│   ├── sessions/          # Session data
│   ├── backups/           # Backup files
│   └── exports/           # Export files
├── tests/                  # Test suite
│   ├── test_enhanced_features.py
│   └── test_web_features.py
├── .chainlit/             # Chainlit configuration
│   └── config.toml        # Main config file
├── .venv/                 # Virtual environment
├── requirements.txt        # Python dependencies
├── README.md              # Main documentation
├── LICENSE                # MIT License
└── .gitignore             # Git ignore rules
```

## File Descriptions

### Core Application
- **`src/app.py`** - Main Chainlit application with AI chat functionality
- **`src/config.py`** - Centralized configuration management
- **`docs/chainlit.md`** - Welcome page content displayed in Chainlit interface

### Frontend Assets
- **`assets/script.js`** - JavaScript for theme toggle and interactivity
- **`assets/style.css`** - Custom CSS styling for professional UI

### Automation
- **`scripts/start.py`** - Cross-platform Python launcher script
- **`scripts/start.bat`** - Windows batch file for easy startup

### Configuration
- **`.chainlit/config.toml`** - Chainlit framework configuration
- **`requirements.txt`** - Python package dependencies

### Data Storage
- **`data/sessions/`** - Chat session persistence
- **`data/backups/`** - Backup files
- **`data/exports/`** - Exported data
- **`logs/`** - Application logs and monitoring data

## Quick Start

1. **Using Scripts** (Recommended):
   ```bash
   # Windows
   scripts\start.bat
   
   # Cross-platform
   python scripts\start.py
   ```

2. **Manual Launch**:
   ```bash
   chainlit run src/app.py -w
   ```

## Development

- Main application code is in `src/`
- Frontend assets are in `assets/`
- Documentation is in `docs/`
- Tests are in `tests/`
- Configuration is in `.chainlit/`

## Key Features

- **🤖 AI Chat**: Enhanced Ollama integration with llama3.2:3b
- **📊 Monitoring**: Real-time performance and system metrics
- **🎨 Themes**: Dark/light mode toggle with persistence
- **💾 Sessions**: Persistent chat history and session management
- **🔧 Professional**: Organized codebase with proper separation of concerns

---

**Developer**: Vijay Andem  
**GitHub**: [https://github.com/And3m](https://github.com/And3m)  
**X/Twitter**: [https://x.com/vjandem](https://x.com/vjandem)  
**LinkedIn**: [https://www.linkedin.com/in/vijay-andem-b2092223/](https://www.linkedin.com/in/vijay-andem-b2092223/)
