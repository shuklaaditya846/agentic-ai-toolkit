tool_definitions = [
    # File System Operations
    {
        "type": "function",
        "function": {
            "name": "read_file",
            "description": "Read the contents of a file from the local filesystem",
            "parameters": {
                "type": "object",
                "properties": {
                    "file_path": {
                        "type": "string",
                        "description": "The absolute or relative path to the file to read"
                    },
                    "encoding": {
                        "type": "string",
                        "description": "The file encoding (default: utf-8)",
                        "enum": ["utf-8", "ascii", "latin-1"],
                        "default": "utf-8"
                    }
                },
                "required": ["file_path"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "write_file",
            "description": "Write content to a file on the local filesystem",
            "parameters": {
                "type": "object",
                "properties": {
                    "file_path": {
                        "type": "string",
                        "description": "The absolute or relative path where the file should be written"
                    },
                    "content": {
                        "type": "string",
                        "description": "The content to write to the file"
                    },
                    "mode": {
                        "type": "string",
                        "description": "Write mode: 'overwrite' or 'append'",
                        "enum": ["overwrite", "append"],
                        "default": "overwrite"
                    }
                },
                "required": ["file_path", "content"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "list_directory",
            "description": "List files and directories in a given path",
            "parameters": {
                "type": "object",
                "properties": {
                    "directory_path": {
                        "type": "string",
                        "description": "The path to the directory to list"
                    },
                    "recursive": {
                        "type": "boolean",
                        "description": "Whether to list subdirectories recursively",
                        "default": False
                    },
                    "include_hidden": {
                        "type": "boolean",
                        "description": "Whether to include hidden files (starting with .)",
                        "default": False
                    }
                },
                "required": ["directory_path"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "search_files",
            "description": "Search for files matching a pattern in a directory",
            "parameters": {
                "type": "object",
                "properties": {
                    "directory_path": {
                        "type": "string",
                        "description": "The directory to search in"
                    },
                    "pattern": {
                        "type": "string",
                        "description": "The search pattern (supports wildcards like *.py, *.txt)"
                    },
                    "recursive": {
                        "type": "boolean",
                        "description": "Whether to search subdirectories recursively",
                        "default": True
                    }
                },
                "required": ["directory_path", "pattern"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "delete_file",
            "description": "Delete a file from the filesystem",
            "parameters": {
                "type": "object",
                "properties": {
                    "file_path": {
                        "type": "string",
                        "description": "The path to the file to delete"
                    },
                    "confirm": {
                        "type": "boolean",
                        "description": "Confirmation flag to prevent accidental deletion",
                        "default": False
                    }
                },
                "required": ["file_path", "confirm"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "create_directory",
            "description": "Create a new directory",
            "parameters": {
                "type": "object",
                "properties": {
                    "directory_path": {
                        "type": "string",
                        "description": "The path of the directory to create"
                    },
                    "parents": {
                        "type": "boolean",
                        "description": "Create parent directories if they don't exist",
                        "default": True
                    }
                },
                "required": ["directory_path"]
            }
        }
    },
    
    # Code Execution
    {
        "type": "function",
        "function": {
            "name": "execute_python",
            "description": "Execute Python code in a sandboxed environment",
            "parameters": {
                "type": "object",
                "properties": {
                    "code": {
                        "type": "string",
                        "description": "The Python code to execute"
                    },
                    "timeout": {
                        "type": "number",
                        "description": "Maximum execution time in seconds",
                        "default": 30
                    }
                },
                "required": ["code"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "execute_javascript",
            "description": "Execute JavaScript code using Node.js",
            "parameters": {
                "type": "object",
                "properties": {
                    "code": {
                        "type": "string",
                        "description": "The JavaScript code to execute"
                    },
                    "timeout": {
                        "type": "number",
                        "description": "Maximum execution time in seconds",
                        "default": 30
                    }
                },
                "required": ["code"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "execute_shell_command",
            "description": "Execute a shell command on the local system",
            "parameters": {
                "type": "object",
                "properties": {
                    "command": {
                        "type": "string",
                        "description": "The shell command to execute"
                    },
                    "working_directory": {
                        "type": "string",
                        "description": "The directory to execute the command in"
                    },
                    "timeout": {
                        "type": "number",
                        "description": "Maximum execution time in seconds",
                        "default": 60
                    }
                },
                "required": ["command"]
            }
        }
    },
    
    # Git Integration
    {
        "type": "function",
        "function": {
            "name": "git_status",
            "description": "Get the status of a git repository",
            "parameters": {
                "type": "object",
                "properties": {
                    "repo_path": {
                        "type": "string",
                        "description": "The path to the git repository"
                    }
                },
                "required": ["repo_path"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "git_commit",
            "description": "Commit changes to a git repository",
            "parameters": {
                "type": "object",
                "properties": {
                    "repo_path": {
                        "type": "string",
                        "description": "The path to the git repository"
                    },
                    "message": {
                        "type": "string",
                        "description": "The commit message"
                    },
                    "files": {
                        "type": "array",
                        "description": "List of files to commit (empty array commits all staged files)",
                        "items": {
                            "type": "string"
                        },
                        "default": []
                    }
                },
                "required": ["repo_path", "message"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "git_diff",
            "description": "Show differences in a git repository",
            "parameters": {
                "type": "object",
                "properties": {
                    "repo_path": {
                        "type": "string",
                        "description": "The path to the git repository"
                    },
                    "file_path": {
                        "type": "string",
                        "description": "Optional specific file to show diff for"
                    },
                    "staged": {
                        "type": "boolean",
                        "description": "Show staged changes instead of working directory changes",
                        "default": False
                    }
                },
                "required": ["repo_path"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "git_branch",
            "description": "Create, list, or switch git branches",
            "parameters": {
                "type": "object",
                "properties": {
                    "repo_path": {
                        "type": "string",
                        "description": "The path to the git repository"
                    },
                    "action": {
                        "type": "string",
                        "description": "The action to perform",
                        "enum": ["list", "create", "switch", "delete"]
                    },
                    "branch_name": {
                        "type": "string",
                        "description": "The name of the branch (required for create, switch, delete)"
                    }
                },
                "required": ["repo_path", "action"]
            }
        }
    },
    
    # Database Operations
    {
        "type": "function",
        "function": {
            "name": "query_sqlite",
            "description": "Execute a SQL query on a SQLite database",
            "parameters": {
                "type": "object",
                "properties": {
                    "database_path": {
                        "type": "string",
                        "description": "The path to the SQLite database file"
                    },
                    "query": {
                        "type": "string",
                        "description": "The SQL query to execute"
                    },
                    "parameters": {
                        "type": "array",
                        "description": "Parameters for parameterized queries",
                        "items": {},
                        "default": []
                    }
                },
                "required": ["database_path", "query"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "query_postgres",
            "description": "Execute a SQL query on a PostgreSQL database",
            "parameters": {
                "type": "object",
                "properties": {
                    "connection_string": {
                        "type": "string",
                        "description": "PostgreSQL connection string (e.g., postgresql://user:password@localhost:5432/dbname)"
                    },
                    "query": {
                        "type": "string",
                        "description": "The SQL query to execute"
                    },
                    "parameters": {
                        "type": "array",
                        "description": "Parameters for parameterized queries",
                        "items": {},
                        "default": []
                    }
                },
                "required": ["connection_string", "query"]
            }
        }
    },
    
    # Browser Automation
    {
        "type": "function",
        "function": {
            "name": "browse_url",
            "description": "Open a URL in a headless browser and extract content",
            "parameters": {
                "type": "object",
                "properties": {
                    "url": {
                        "type": "string",
                        "description": "The URL to visit"
                    },
                    "wait_for_selector": {
                        "type": "string",
                        "description": "CSS selector to wait for before extracting content"
                    },
                    "screenshot": {
                        "type": "boolean",
                        "description": "Whether to take a screenshot",
                        "default": False
                    }
                },
                "required": ["url"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "fill_form",
            "description": "Fill out and submit a web form",
            "parameters": {
                "type": "object",
                "properties": {
                    "url": {
                        "type": "string",
                        "description": "The URL of the page with the form"
                    },
                    "form_data": {
                        "type": "object",
                        "description": "Key-value pairs where keys are field selectors and values are the data to fill",
                        "additionalProperties": {
                            "type": "string"
                        }
                    },
                    "submit_selector": {
                        "type": "string",
                        "description": "CSS selector for the submit button"
                    }
                },
                "required": ["url", "form_data"]
            }
        }
    },
    
    # Document Processing
    {
        "type": "function",
        "function": {
            "name": "extract_pdf_text",
            "description": "Extract text content from a PDF file",
            "parameters": {
                "type": "object",
                "properties": {
                    "pdf_path": {
                        "type": "string",
                        "description": "The path to the PDF file"
                    },
                    "page_numbers": {
                        "type": "array",
                        "description": "Specific page numbers to extract (empty array extracts all pages)",
                        "items": {
                            "type": "number"
                        },
                        "default": []
                    }
                },
                "required": ["pdf_path"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "ocr_image",
            "description": "Extract text from an image using OCR",
            "parameters": {
                "type": "object",
                "properties": {
                    "image_path": {
                        "type": "string",
                        "description": "The path to the image file"
                    },
                    "language": {
                        "type": "string",
                        "description": "The language code for OCR (e.g., 'eng' for English)",
                        "default": "eng"
                    }
                },
                "required": ["image_path"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "parse_spreadsheet",
            "description": "Parse an Excel or CSV spreadsheet",
            "parameters": {
                "type": "object",
                "properties": {
                    "file_path": {
                        "type": "string",
                        "description": "The path to the spreadsheet file"
                    },
                    "sheet_name": {
                        "type": "string",
                        "description": "The name of the sheet to parse (for Excel files)"
                    },
                    "has_header": {
                        "type": "boolean",
                        "description": "Whether the first row contains column headers",
                        "default": True
                    }
                },
                "required": ["file_path"]
            }
        }
    },
    
    # Image/Video Processing
    {
        "type": "function",
        "function": {
            "name": "resize_image",
            "description": "Resize an image to specified dimensions",
            "parameters": {
                "type": "object",
                "properties": {
                    "image_path": {
                        "type": "string",
                        "description": "The path to the input image"
                    },
                    "output_path": {
                        "type": "string",
                        "description": "The path where the resized image should be saved"
                    },
                    "width": {
                        "type": "number",
                        "description": "The target width in pixels"
                    },
                    "height": {
                        "type": "number",
                        "description": "The target height in pixels"
                    },
                    "maintain_aspect_ratio": {
                        "type": "boolean",
                        "description": "Whether to maintain the original aspect ratio",
                        "default": True
                    }
                },
                "required": ["image_path", "output_path", "width", "height"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "convert_video",
            "description": "Convert video format or extract audio using FFmpeg",
            "parameters": {
                "type": "object",
                "properties": {
                    "input_path": {
                        "type": "string",
                        "description": "The path to the input video file"
                    },
                    "output_path": {
                        "type": "string",
                        "description": "The path where the output should be saved"
                    },
                    "operation": {
                        "type": "string",
                        "description": "The operation to perform",
                        "enum": ["convert", "extract_audio", "compress", "cut"]
                    },
                    "start_time": {
                        "type": "string",
                        "description": "Start time for cutting (format: HH:MM:SS)"
                    },
                    "end_time": {
                        "type": "string",
                        "description": "End time for cutting (format: HH:MM:SS)"
                    }
                },
                "required": ["input_path", "output_path", "operation"]
            }
        }
    },
    
    # Local Search
    {
        "type": "function",
        "function": {
            "name": "search_file_content",
            "description": "Search for text content within files",
            "parameters": {
                "type": "object",
                "properties": {
                    "directory_path": {
                        "type": "string",
                        "description": "The directory to search in"
                    },
                    "search_term": {
                        "type": "string",
                        "description": "The text to search for"
                    },
                    "file_pattern": {
                        "type": "string",
                        "description": "File pattern to limit search (e.g., *.py, *.txt)",
                        "default": "*"
                    },
                    "case_sensitive": {
                        "type": "boolean",
                        "description": "Whether the search should be case-sensitive",
                        "default": False
                    },
                    "recursive": {
                        "type": "boolean",
                        "description": "Whether to search subdirectories",
                        "default": True
                    }
                },
                "required": ["directory_path", "search_term"]
            }
        }
    },
    
    # API Testing
    {
        "type": "function",
        "function": {
            "name": "http_request",
            "description": "Make an HTTP request to test APIs",
            "parameters": {
                "type": "object",
                "properties": {
                    "url": {
                        "type": "string",
                        "description": "The URL to send the request to"
                    },
                    "method": {
                        "type": "string",
                        "description": "The HTTP method to use",
                        "enum": ["GET", "POST", "PUT", "DELETE", "PATCH", "HEAD"]
                    },
                    "headers": {
                        "type": "object",
                        "description": "HTTP headers to include in the request",
                        "additionalProperties": {
                            "type": "string"
                        },
                        "default": {}
                    },
                    "body": {
                        "type": "string",
                        "description": "The request body (for POST, PUT, PATCH)"
                    },
                    "timeout": {
                        "type": "number",
                        "description": "Request timeout in seconds",
                        "default": 30
                    }
                },
                "required": ["url", "method"]
            }
        }
    },
    
    # System Information
    {
        "type": "function",
        "function": {
            "name": "get_system_info",
            "description": "Get information about the local system",
            "parameters": {
                "type": "object",
                "properties": {
                    "info_type": {
                        "type": "string",
                        "description": "The type of system information to retrieve",
                        "enum": ["cpu", "memory", "disk", "network", "os", "all"]
                    }
                },
                "required": ["info_type"]
            }
        }
    },
    
    # Calendar & Tasks
    {
        "type": "function",
        "function": {
            "name": "create_calendar_event",
            "description": "Create a new calendar event in an iCalendar file",
            "parameters": {
                "type": "object",
                "properties": {
                    "calendar_path": {
                        "type": "string",
                        "description": "The path to the calendar file (.ics)"
                    },
                    "title": {
                        "type": "string",
                        "description": "The event title"
                    },
                    "start_time": {
                        "type": "string",
                        "description": "Start time in ISO format (e.g., 2024-01-01T10:00:00)"
                    },
                    "end_time": {
                        "type": "string",
                        "description": "End time in ISO format"
                    },
                    "description": {
                        "type": "string",
                        "description": "Event description"
                    },
                    "location": {
                        "type": "string",
                        "description": "Event location"
                    }
                },
                "required": ["calendar_path", "title", "start_time", "end_time"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "manage_todo",
            "description": "Manage todo items in a todo.txt or markdown file",
            "parameters": {
                "type": "object",
                "properties": {
                    "todo_file_path": {
                        "type": "string",
                        "description": "The path to the todo file"
                    },
                    "action": {
                        "type": "string",
                        "description": "The action to perform",
                        "enum": ["add", "list", "complete", "delete"]
                    },
                    "task": {
                        "type": "string",
                        "description": "The task description (for add action)"
                    },
                    "task_id": {
                        "type": "number",
                        "description": "The task ID (for complete/delete actions)"
                    },
                    "priority": {
                        "type": "string",
                        "description": "Task priority",
                        "enum": ["high", "medium", "low"]
                    }
                },
                "required": ["todo_file_path", "action"]
            }
        }
    }
]