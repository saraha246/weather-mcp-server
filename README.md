# MCP Crash Course

This project is a small Model Context Protocol (MCP) server example that exposes a weather-related tool and a simple resource. It is built with Python and the `mcp` SDK.

## What this project does

The server provides:

- `get_alerts(state)`: fetches active weather alerts for a US state from the National Weather Service (NWS) API.
- `echo://{message}`: a simple resource that returns the provided message.

## Project structure

- `main.py` - basic entry point for the project.
- `server/weather.py` - MCP server implementation with the weather tools.
- `pyproject.toml` - project metadata and dependencies.

## Requirements

- Python 3.12 or newer
- `uv` (recommended for dependency management)

## Setup

1. Create and activate a virtual environment:
   ```bash
   uv venv
   .venv\Scripts\activate
   ```

2. Install dependencies:
   ```bash
   uv add "mcp[cli]"
   ```

## Running the server

The MCP server is implemented in [server/weather.py](server/weather.py). You can run or test it through an MCP-compatible client such as the MCP Inspector or another local MCP host.

## Example tool usage

The `get_alerts` tool accepts a two-letter US state code such as:

- `CA`
- `NY`
- `TX`

Example call:

```text
get_alerts("CA")
```

This returns active weather alerts for California, formatted with event, area, severity, description, and instructions.

## Notes

This repository is intended as a beginner-friendly MCP example and demonstrates how to expose tools and resources through the MCP framework.
