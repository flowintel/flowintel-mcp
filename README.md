# Flowintel MCP

An [MCP](https://modelcontextprotocol.io) server that provides access to [Flowintel](https://www.flowintel.org/).



## Installation

install from source:

```bash
cd flowintel-mcp
pip install -e .
```

## Configuration

Set the following environment variables:

| Variable            | Required | Description                                                           |
| ------------------- | -------- | --------------------------------------------------------------------- |
| `FLOWINTEL_URL`     | Yes      | URL of your Flowintel instance (e.g. `https://flowintel.example.com`) |
| `FLOWINTEL_API_KEY` | Yes      | Your Flowintel API authentication key                                 |

## Usage

### Claude Desktop / Claude Code

Add to your MCP configuration:

```json
{
  "mcpServers": {
    "flowintel": {
      "command": "flowintel-mcp",
      "env": {
        "FLOWINTEL_URL": "https://flowintel.example.com",
        "FLOWINTEL_API_KEY": "your-api-key-here"
      }
    }
  }
}
```

### Standalone (stdio)

```bash
export FLOWINTEL_URL="https://flowintel.example.com"
export FLOWINTEL_API_KEY="your-api-key"
flowintel-mcp
```