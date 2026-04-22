# MCP Client

Interactive command-line client for the Trial-MCP workflow orchestration server.

## Installation

### Option 1: Development Install (Editable)

```bash
cd MCP-Client
uv venv
.venv\Scripts\activate  # On Windows
# source .venv/bin/activate  # On macOS/Linux

uv pip install -e .
```

### Option 2: Direct Execution

```bash
cd MCP-Client
uv run client.py
```

## Usage

### After Installation

Once installed, run the client with:

```bash
mcp-client
```

Or:

```bash
python -m mcp_client
```

### Direct Execution

```bash
cd MCP-Client
python client.py
```

## Commands

- `tools` - List all available tools
- `call <tool> <json>` - Call a tool with JSON arguments
- `help` - Show help
- `exit` - Exit the client

## Examples

```
mcp> tools

mcp> call plan_task {"prompt": "Build a web app", "subtask_count": 3}

mcp> call approve_task {"task_id": "task-123"}

mcp> exit
```

## Configuration

The client automatically locates the MCP-Server in the parent directory:

```
Secretss/
├── MCP-Server/
└── MCP-Client/
```

If you have a custom server path, edit `mcp_client/__main__.py` and modify the `server_dir` path.

## Package Structure

```
mcp-client/
├── client.py              # Entry point
├── mcp_client/
│   ├── __init__.py
│   ├── __main__.py       # Main CLI logic
│   └── client.py         # MCPClient class
├── pyproject.toml
└── README.md
```

## Dependencies

None (just Python 3.13+)

The client communicates with the MCP-Server using JSON-RPC protocol over stdio.
