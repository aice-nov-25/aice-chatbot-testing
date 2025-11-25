# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is an AICE (AI Coding Essentials) chatbot project built with LangChain, Streamlit, and MCP (Model Context Protocol). The application provides two modes:
1. **Simple Chatbot**: Basic conversational interface using Google Gemini
2. **Web Browser Agent**: Advanced agent with web browsing capabilities via MCP and Docker

## Environment Setup

The project uses `uv` for Python dependency management and requires Python >= 3.11.

### Required Environment Variables
- `GOOGLE_API_KEY`: Google AI API key for Gemini models (get from [ai.dev](https://ai.dev/))

### Setup Commands
```bash
# Create virtual environment
uv venv

# Install dependencies
uv pip install .

# Activate environment and run
source .venv/bin/activate
streamlit run main.py

# Or run directly with uv
uv run streamlit run main.py
```

## Architecture

The codebase follows a modular structure:

```
├── main.py              # Application entry point and UI logic
├── lib/                 # Core functionality modules
│   ├── ai.py           # AI components (LLM, chains, MCP agents)
│   └── utils.py        # Utilities (logging, debugging, helpers)
├── logs/               # Runtime log directory
└── start.sh           # Simple startup script
```

### Key Components

- **main.py**: Streamlit UI, mode selection, chat interface, and application flow
- **lib/ai.py**: Language model creation, LangChain chains, MCP agent configuration
- **lib/utils.py**: Logging setup, debug info management, response parsing

## Development Commands

```bash
# Install/update dependencies
uv pip install .

# Check dependency tree
uv pip tree

# Run tests
uv run pytest

# Run specific test file
uv run pytest test_ai.py -v
```

**Note**: The user runs the Streamlit server directly. Do not attempt to run `streamlit run main.py` or start the development server.

## Key Implementation Details

### AI Models
- Uses Google Gemini models (`gemini-2.5-flash-preview-04-17` by default)
- Temperature set to 0 for consistent responses
- **Important**: When using MCP agents with Gemini, do NOT use the `system_message` parameter as it causes compatibility issues

### MCP Integration
- Uses Docker to run Playwright MCP server: `mcr.microsoft.com/playwright/mcp`
- Pre-pull Docker image to avoid startup delays: `docker pull mcr.microsoft.com/playwright/mcp`
- MCP client configuration in `lib/ai.py:create_mcp_agent()`
- Requires Docker to be running for Web Browser Agent mode

### Logging System
- Comprehensive logging to `logs/chatbot.log`
- Debug panel in UI shows real-time agent actions
- Session IDs track individual interactions
- Multiple log levels (DEBUG, INFO) for troubleshooting

### State Management
- Uses Streamlit session state for conversation history
- Maintains separate chat history for both modes
- Debug information persisted in session state

## Common Issues

1. **Missing API Key**: Application will show error if `GOOGLE_API_KEY` is not set
2. **Docker Not Running**: Web Browser Agent mode requires Docker; falls back to Simple Chatbot mode
3. **MCP Connection Issues**: Check Docker permissions and image availability
4. **Memory Usage**: Debug info is limited to 100 entries to prevent memory issues

## Testing the Application

The project is educational and includes step-by-step challenges:
1. Connect basic chatbot to LangChain
2. Implement response streaming
3. Advanced: MCP server integration

Reference implementation available on `sample-solution` branch.

## Development Workflow

This repository uses a structured workflow system for development tasks. Each task follows standardized phases depending on size and complexity:

### Workflow Phases
1. **Planning**: Define requirements, analyze technical approach, create detailed plan (`_ai.bws/workflows/planning.md`)
2. **Execution**: Implement using TDD and continuous state tracking (`_ai.bws/workflows/execution.md`)
3. **Quality Assurance**: Verify implementation meets quality standards (`_ai.bws/workflows/qa.md`)
4. **Reflection**: Analyze process, capture learnings, identify improvements (`_ai.bws/workflows/reflection.md`)

### Fast Track Workflow
For small bug fixes and minor enhancements, use the streamlined Fast Track workflow (`_ai.bws/workflows/fast-track.md`).

### Important Guidelines
- **One Workflow at a Time**: Always work within a single workflow phase
- **Boot Protocol**: When beginning new workflow phase, follow Boot Protocol (`_ai.bws/protocols/boot.md`)
- **Protocol Activation**: Use `protocol [name]` for protocols and `workflow [name]` for workflows
- **Workflow Adherence**: Continuously reference current workflow document during work

### Core Instructions
All workflows use standardized instruction system defined in `_ai.bws/core-instructions.md` containing core definitions, instruction types, activation syntax, and protocol registry.