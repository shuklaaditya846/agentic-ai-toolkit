# Agentic AI Toolkit

Agentic AI Toolkit is a powerful AI-driven application designed to autonomously perform a variety of file system operations based on user instructions. With capabilities like reading, creating, editing, renaming files and directories, it functions as a multi-tool assistant helping users automate routine tasks and manage their workspace efficiently.

## Features

- Read file contents
- Create new files with custom content
- List files and directories in any path
- Create directories
- Edit existing files programmatically
- Rename files and directories
- Execute commands
- Understand and perform user instructions in natural language

## Getting Started

### Prerequisites

- Python 3.13 (I devloped this on python 3.13, only tested on this one)
- Required libraries (listed in `requirements.txt`)

### Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/shuklaaditya846/agentic-ai-toolkit/
   cd agentic-ai-toolkit
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Configure your environment (**important**):

   - Set API key for Mistral (**required if not using Ollama**)
   - Adjust file permission settings (make sure you, your user profile have permission to read/write files)

### Usage

Run the app with:

```bash
python main.py
```

Interact with the AI by typing your commands or instructions. Examples:

- "Read the content of `notes.txt`."
- "Create a directory called `projects`."
- "Rename file `old_name.txt` to `new_name.txt`."
- "Edit `report.md` and add 'Conclusion section' at the end."

### Example

```bash
> create directory "project_docs"
Directory 'project_docs' created successfully.

> create file "project_docs/README.md" with content "This is the project documentation."
File 'project_docs/README.md' created.

> read file "project_docs/README.md"
This is the project documentation.
```

## License

This project is licensed under the MIT License.
