# fun-tools MCP server

A minimal [Model Context Protocol](https://modelcontextprotocol.io/) server that exposes two tools:

| Tool | Description |
| --- | --- |
| `get_joke` | Returns a random programming joke. |
| `genz_word_of_the_day` | Returns today's Gen Z word with meaning + example (deterministic per day). |

## Install

```bash
cd mcp-server
pip install mcp
```

## Run (stdio)

```bash
python server.py
```

## Use with Claude Code

Add to your MCP config (e.g. `~/.claude.json` or a project `.mcp.json`):

```json
{
  "mcpServers": {
    "fun-tools": {
      "command": "python",
      "args": ["/absolute/path/to/mcp-server/server.py"]
    }
  }
}
```

Then restart Claude Code. The tools appear as `mcp__fun-tools__get_joke` and `mcp__fun-tools__genz_word_of_the_day`.

## Inspect with the MCP Inspector

```bash
npx @modelcontextprotocol/inspector python server.py
```
