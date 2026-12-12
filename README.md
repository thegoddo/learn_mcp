# Learn MCP

A hands-on Jupyter notebook for learning the [Model Context Protocol](https://modelcontextprotocol.io) (MCP) in Python. You build MCP servers that expose tools, resources and prompts, and clients that talk to them, first in-process, then over stdio and HTTP.

It targets the `mcp` Python SDK v2, where the v1 `FastMCP` class is named `MCPServer`.

## What's inside

| Path | What it is |
|------|------------|
| `learn_mcp.ipynb` | The notebook: 12 lessons, from setup to a capstone notes server |
| `servers/calc_server.py` | A minimal stdio MCP server with one `add` tool, used in the stdio lesson |

## Lessons

| # | Lesson | You'll learn |
|---|--------|--------------|
| 0 | Setup | Check the SDK is installed |
| 1 | What is MCP? | Hosts, clients, servers, and the three primitives |
| 2 | Your first server | `MCPServer`, `@tool`, and connecting with `Client` |
| 3 | Tools in depth | Schemas, structured output, errors, progress and logs |
| 4 | Resources | Read-only data addressed by URI, including templates |
| 5 | Prompts | Reusable prompt templates |
| 6 | Under the hood | The raw JSON-RPC messages on the wire |
| 7 | stdio transport | Running a server as a subprocess, as Claude Desktop does |
| 8 | HTTP transport | Running a server over Streamable HTTP |
| 9 | Server → client requests | Elicitation (asking the user) and sampling (asking the LLM) |
| 10 | Capstone | A notes server that uses everything |
| 11 | Next steps | Plugging your server into Claude |

## Getting started

You need Python 3.12 or later.

```bash
git clone https://github.com/thegoddo/learn_mcp.git
cd learn_mcp

python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

pip install "mcp[cli]" jupyterlab
jupyter lab learn_mcp.ipynb
```

Pick the `.venv` kernel and run the cells top to bottom with **Shift + Enter**.

## Try the calc server

Open the standalone server in the MCP Inspector:

```bash
mcp dev servers/calc_server.py
```

Or add it to Claude Code:

```bash
claude mcp add calc -- python servers/calc_server.py
```
