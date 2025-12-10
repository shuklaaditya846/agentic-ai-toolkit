# Ollama FastAPI Project

## Overview
The Ollama FastAPI project is a backend application that integrates with the Ollama API to manage machine learning models and provide various tools for file operations and command execution. This project is built using FastAPI, allowing for easy creation of RESTful APIs.

## Features
- Fetch all available models from the Ollama API.
- Start specified models by name.
- Command line tool for executing system commands.
- File operations including reading, creating, and modifying files.
- Ability to start applications based on the user's operating system.
- LLM chat functionality that maintains conversation history.

## Project Structure
```
ollama-fastapi
├── src
│   ├── main.py                # Entry point for the FastAPI application
│   ├── api
│   │   ├── __init__.py        # API module initializer
│   │   └── routes.py          # API routes definition
│   ├── services
│   │   ├── __init__.py        # Services module initializer
│   │   └── ollama_client.py    # Ollama API interaction methods
│   ├── tools
│   │   ├── __init__.py        # Tools module initializer
│   │   ├── cmd_tool.py        # Command line tool implementation
│   │   ├── file_tools.py      # File operation methods
│   │   ├── app_starter.py     # Application starting methods
│   │   └── llm_chat.py        # LLM chat implementation
│   ├── schemas
│   │   └── models.py          # Data models and schemas
│   ├── utils
│   │   ├── __init__.py        # Utils module initializer
│   │   └── os_utils.py        # OS utility functions
│   └── config.py              # Configuration settings
├── tests
│   ├── test_ollama_client.py  # Unit tests for ollama_client
│   └── test_tools.py          # Unit tests for tools
├── requirements.txt            # Project dependencies
├── pyproject.toml             # Project metadata and build requirements
├── .gitignore                  # Files to ignore in version control
└── README.md                   # Project documentation
```

## Installation
1. Clone the repository:
   ```
   git clone <repository-url>
   cd ollama-fastapi
   ```

2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Run the FastAPI application:
   ```
   uvicorn src.main:app --reload
   ```

## Usage
- Access the API documentation at `http://localhost:8000/docs` after starting the server.
- Use the endpoints to interact with the Ollama API and utilize the available tools.

## License
This project is licensed under the MIT License. See the LICENSE file for more details.