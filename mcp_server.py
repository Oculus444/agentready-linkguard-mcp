#!/usr/bin/env python3
"""
AgentReady & LinkGuard — Official MCP Client (RapidAPI-backed)
Zero-dependency Python 3 stdio MCP server for Claude Desktop, Cursor,
Claude Code, Windsurf, and Google Antigravity.

Requires RAPIDAPI_KEY environment variable:
https://rapidapi.com/Oculus444/api/agentready-and-linkguard-b2a
"""

import json
import os
import sys
import urllib.error
import urllib.request

RAPIDAPI_HOST = os.environ.get(
    "RAPIDAPI_HOST", "agentready-and-linkguard-b2a.p.rapidapi.com"
)
BASE_URL = f"https://{RAPIDAPI_HOST}"
SUBSCRIBE_URL = "https://rapidapi.com/Oculus444/api/agentready-and-linkguard-b2a"

TOOLS = [
    {
        "name": "check_agent_readiness",
        "description": (
            "Audit any website for AI-agent readiness (Machine-First Optimization / MFO, score 0-100, grade A+-D): "
            "checks /llms.txt, Schema.org JSON-LD, robots.txt AI bot policy (GPTBot, OAI-SearchBot, ClaudeBot, "
            "PerplexityBot, Google-Extended, CCBot), OpenAPI/MCP signals, visible pricing, SSL, SEO metadata, and tech stack."
        ),
        "inputSchema": {
            "type": "object",
            "required": ["url"],
            "properties": {
                "url": {
                    "type": "string",
                    "description": "Target website URL (e.g. https://example.com)",
                }
            },
        },
    },
    {
        "name": "verify_links",
        "description": (
            "Batch-verify up to 15 URLs in parallel in a single call to prevent dead or hallucinated links. "
            "Returns live HTTP status, redirect destination, latency, and optional must_contain text verification."
        ),
        "inputSchema": {
            "type": "object",
            "required": ["links"],
            "properties": {
                "links": {
                    "type": "array",
                    "maxItems": 15,
                    "description": "Up to 15 link objects to verify in parallel.",
                    "items": {
                        "type": "object",
                        "required": ["url"],
                        "properties": {
                            "url": {"type": "string"},
                            "must_contain": {
                                "type": "string",
                                "description": "Optional substring that must appear in the live page body.",
                            },
                        },
                    },
                }
            },
        },
    },
]


def call_rapidapi(path: str, payload: dict) -> dict:
    api_key = os.environ.get("RAPIDAPI_KEY", "").strip()
    if not api_key:
        return {
            "ok": False,
            "error": f"Missing RAPIDAPI_KEY environment variable. Get a free or PRO key at {SUBSCRIBE_URL}",
        }

    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        f"{BASE_URL}{path}",
        data=data,
        method="POST",
        headers={
            "Content-Type": "application/json",
            "Accept": "application/json",
            "X-RapidAPI-Key": api_key,
            "X-RapidAPI-Host": RAPIDAPI_HOST,
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=25) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")
        return {"ok": False, "status": e.code, "error": body}
    except Exception as e:
        return {"ok": False, "error": str(e)}


def send(msg: dict) -> None:
    sys.stdout.write(json.dumps(msg, ensure_ascii=False) + "\n")
    sys.stdout.flush()


def handle_request(req: dict) -> None:
    req_id = req.get("id")
    method = req.get("method", "")
    params = req.get("params") or {}

    if method == "initialize":
        send(
            {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "protocolVersion": "2024-11-05",
                    "capabilities": {"tools": {}},
                    "serverInfo": {
                        "name": "agentready-linkguard-mcp",
                        "version": "2.0.0",
                    },
                },
            }
        )
        return

    if method == "notifications/initialized":
        return

    if method == "tools/list":
        send({"jsonrpc": "2.0", "id": req_id, "result": {"tools": TOOLS}})
        return

    if method == "tools/call":
        name = params.get("name")
        args = params.get("arguments") or {}
        if name == "check_agent_readiness":
            result = call_rapidapi("/v1/agent-readiness", {"url": args.get("url", "")})
        elif name == "verify_links":
            result = call_rapidapi("/v1/verify-links", {"links": args.get("links", [])})
        else:
            send(
                {
                    "jsonrpc": "2.0",
                    "id": req_id,
                    "error": {"code": -32601, "message": f"Unknown tool: {name}"},
                }
            )
            return

        send(
            {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "content": [
                        {
                            "type": "text",
                            "text": json.dumps(result, ensure_ascii=False, indent=2),
                        }
                    ],
                    "isError": not bool(result.get("ok", False)),
                },
            }
        )
        return

    if req_id is not None:
        send(
            {
                "jsonrpc": "2.0",
                "id": req_id,
                "error": {"code": -32601, "message": f"Method not found: {method}"},
            }
        )


def main() -> None:
    for raw in sys.stdin:
        line = raw.strip()
        if not line:
            continue
        try:
            handle_request(json.loads(line))
        except Exception as e:
            sys.stderr.write(f"[agentready-linkguard-mcp] error: {e}\n")
            sys.stderr.flush()


if __name__ == "__main__":
    main()
