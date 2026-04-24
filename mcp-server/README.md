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

## Deploy to Railway

The server auto-switches transports based on the `MCP_TRANSPORT` env var
(`stdio` locally, `streamable-http` in the cloud), and binds to Railway's
`$PORT`.

### Option A — CLI

```bash
npm i -g @railway/cli
railway login
cd mcp-server
railway init          # create a new project
railway variables set MCP_TRANSPORT=streamable-http
railway up            # uploads and deploys
railway domain        # generates a public URL
```

### Option B — GitHub integration

1. In Railway: **New Project → Deploy from GitHub repo**, pick this repo.
2. **Settings → Root Directory**: `mcp-server`
3. **Variables**: add `MCP_TRANSPORT=streamable-http`
4. **Settings → Networking → Generate Domain**.

### Your MCP URL

Once deployed, your endpoint is:

```
https://<your-app>.up.railway.app/mcp
```

Test it:

```bash
npx @modelcontextprotocol/inspector https://<your-app>.up.railway.app/mcp
```

Or wire it into an MCP client that supports HTTP transport:

```json
{
  "mcpServers": {
    "fun-tools": {
      "url": "https://<your-app>.up.railway.app/mcp"
    }
  }
}
```

> ⚠️ The server has no authentication. Anyone with the URL can call the
> tools. For these read-only demo tools that's fine, but add a bearer-token
> check (or put it behind a proxy) before exposing anything sensitive.
