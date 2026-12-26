# AgentReady & LinkGuard MCP Server

Official zero-dependency **Model Context Protocol (MCP)** client for the **AgentReady & LinkGuard B2A API** — built for autonomous AI agents (Claude Code, Claude Desktop, Cursor, Windsurf, Google Antigravity).

> **Get your API key on RapidAPI Hub:** https://rapidapi.com/Oculus444/api/agentready-and-linkguard-b2a  
> Free `BASIC` tier: **100 calls/month** · `PRO` tier: **$9/month for 5,000 calls** ($0.0018/call, $0.003 overage)

---

## Tools

| Tool | Description |
|---|---|
| `check_agent_readiness` | **Machine-First Optimization (MFO) audit (0–100 score, grade A+–D):** checks `/llms.txt`, Schema.org JSON-LD, `robots.txt` AI bot policy (`GPTBot`, `OAI-SearchBot`, `ClaudeBot`, `PerplexityBot`, `Google-Extended`, `CCBot`), OpenAPI/MCP signals, visible pricing, SSL, SEO metadata, and tech stack. |
| `verify_links` | **Parallel anti-hallucination URL verifier:** checks up to **15 URLs in parallel** in a single call for live HTTP status, redirects, latency, and optional `must_contain` text presence. |

---

## Quick Start (Zero Dependencies — Python 3 stdlib only)

1. Subscribe (free `BASIC` or `PRO`) and copy your `X-RapidAPI-Key` from [RapidAPI Hub](https://rapidapi.com/Oculus444/api/agentready-and-linkguard-b2a).
2. Clone this repository:
   ```bash
   git clone https://github.com/Oculus444/agentready-linkguard-mcp.git
   ```
3. Add it to your MCP config (`claude_desktop_config.json`, Cursor `.cursor/mcp.json`, or Antigravity `mcp_config.json`):

```json
{
  "mcpServers": {
    "agentready-linkguard": {
      "command": "python3",
      "args": ["/path/to/agentready-linkguard-mcp/mcp_server.py"],
      "env": {
        "RAPIDAPI_KEY": "YOUR_RAPIDAPI_KEY"
      }
    }
  }
}
```

---

## API Discovery

- **RapidAPI Hub (Docs & Keys):** https://rapidapi.com/Oculus444/api/agentready-and-linkguard-b2a
- **OpenAPI 3.1 Spec:** https://agentready-linkguard-api.oculus-b2a.workers.dev/openapi.json
- **llms.txt:** https://agentready-linkguard-api.oculus-b2a.workers.dev/llms.txt
- **Health Check:** https://agentready-linkguard-api.oculus-b2a.workers.dev/v1/health

## License

MIT
