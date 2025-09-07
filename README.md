# AI Coding Agent

A command-line AI assistant powered by Google's Gemini API that can read, write, and execute Python files in a sandboxed environment.

## Features

- 📁 **File System Operations**: List, read, and write files within a working directory
- 🐍 **Python Execution**: Run Python scripts with arguments and capture output
- 🤖 **AI-Powered**: Uses Gemini 2.0 Flash for intelligent code understanding and generation
- 🔒 **Sandboxed**: All operations are restricted to a designated working directory for safety
- 🔄 **Function Calling**: Leverages Gemini's function calling capabilities for precise actions

## Prerequisites

- Python 3.7+
- Google Gemini API key

## Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/aiAgent.git
cd aiAgent
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Create a `.env` file in the project root:
```
GEMINI_API_KEY=your_gemini_api_key_here
```

## Usage

Run the agent with a natural language prompt:

```bash
python main.py "your prompt here"
```

### Examples

```bash
# List files in the working directory
python main.py "show me all files in the current directory"

# Read a file
python main.py "read the contents of calculator.py"

# Write a new Python file
python main.py "create a simple hello world script"

# Execute a Python file
python main.py "run the calculator.py file with arguments 5 and 10"
```

### Verbose Mode

Add `--verbose` flag to see detailed function calls and token usage:

```bash
python main.py "your prompt" --verbose
```

## How It Works

The agent operates through a cycle of:

1. **User Input**: Receives natural language instructions
2. **AI Planning**: Gemini analyzes the request and determines which functions to call
3. **Function Execution**: Executes the appropriate file operations
4. **Response**: Returns results or performs the requested actions

All operations are confined to the `./calculator` working directory by default, preventing unauthorized access to your system files.

## Project Structure

```
aiAgent/
├── main.py                 # Main entry point
├── functions/              # Function implementations
│   ├── get_file_content.py # Read file contents
│   ├── get_files_info.py   # List directory contents
│   ├── run_python_file.py  # Execute Python scripts
│   └── write_file.py       # Write/overwrite files
├── calculator/             # Default working directory
└── .env                    # API key configuration
```

## Available Functions

| Function | Description |
|----------|-------------|
| `get_files_info` | Lists files and directories with metadata |
| `get_file_content` | Reads file contents (max 10,000 chars) |
| `write_file` | Creates or overwrites files |
| `run_python_file` | Executes Python scripts with optional arguments |

## Security

- All file operations are sandboxed to the working directory
- Path traversal attempts are blocked
- Python execution has a 30-second timeout
- File reads are limited to 10,000 characters

## Configuration

The working directory can be modified in `main.py`:

```python
working_directory = "./calculator"  # Change this to your desired directory
```
