# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Repository layout

Two unrelated pieces live side-by-side:

- **`index.html`** — A self-contained static educational page about LLM tool calling. No build step, no bundler, no dependencies. Open the file directly in a browser to preview. All CSS and JS are inline. The page is structured as six tabs (`#p-schema`, `#p-prompt`, `#p-tokens`, `#p-execute`, `#p-multi`, `#p-loop`) switched by the `show(id)` function near the bottom of the file. The token-streaming demo on tab ③ is driven by `playTokens()`.
- **`mcp-server/`** — A Python [Model Context Protocol](https://modelcontextprotocol.io/) server (`fun-tools`) exposing two demo tools: `get_joke` and `genz_word_of_the_day`.

The two are independent — editing the HTML page does not touch the MCP server, and vice versa.

## MCP server (`mcp-server/`)

### Architecture

`server.py` uses `FastMCP` and **auto-switches transport based on the `MCP_TRANSPORT` env var**:

- Unset / `stdio` → local stdio transport (used when an MCP client like Claude Code spawns the server as a subprocess).
- `streamable-http` → HTTP transport bound to `0.0.0.0:$PORT`, used in cloud deploys (Railway sets `$PORT`).

This single-file dual-transport pattern is what allows the same `python server.py` command to work both as a Procfile `web:` entry on Railway and as a stdio child process locally. When adding new transports or deploy targets, preserve this branching in `__main__`.

Tools are registered with the `@mcp.tool()` decorator. The function name becomes the tool name; the docstring becomes the tool description sent to the LLM. `genz_word_of_the_day` is intentionally deterministic per UTC calendar day (`date.today().toordinal() % len(GENZ_WORDS)`) — keep that property if extending it.

### Common commands

```bash
cd mcp-server
pip install -r requirements.txt          # or: pip install mcp
python server.py                         # run over stdio
MCP_TRANSPORT=streamable-http python server.py  # run over HTTP on $PORT (default 8000)
npx @modelcontextprotocol/inspector python server.py            # inspect locally
npx @modelcontextprotocol/inspector https://<host>/mcp          # inspect a deployed instance
```

There is no test suite, lint config, or formatter wired up.

### Deployment

Railway is the target. Two files configure it:

- `Procfile` — `web: python server.py`
- `railway.json` — Nixpacks builder, `python server.py` start command, restart on failure.

When deploying via the Railway GitHub integration, **set the project Root Directory to `mcp-server`** and add `MCP_TRANSPORT=streamable-http` to Variables. The deployed endpoint is `https://<app>.up.railway.app/mcp`. The server has no auth — do not add sensitive tools without putting auth in front first.

When this server is loaded into Claude Code, the tools surface as `mcp__fun-tools__get_joke` and `mcp__fun-tools__genz_word_of_the_day`.

## Git workflow

The repository has a `main` branch and short-lived `claude/...` feature branches that are merged via PR (see commit `27aa53f` for the established pattern). Develop on a feature branch, push it, open a PR.
