#!/usr/bin/env python3
"""Zero-dependency stdio-to-Streamable-HTTP bridge for 卡链通 · 比价雷达 MCP Server.

Supports optional Google-bound personal MCP key via --api-key or FAKA_MCP_KEY env var.

Usage (Claude Desktop / Cursor / Windsurf / Antigravity / any stdio MCP client):
    FAKA_MCP_KEY=fk_mcp_... python faka_mcp_stdio.py --endpoint https://faka.wawlp.com/mcp

Self-test against live endpoint:
    python faka_mcp_stdio.py --self-test --api-key fk_mcp_...
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.error
import urllib.request
from typing import Any

DEFAULT_ENDPOINT = "https://faka.wawlp.com/mcp"
USER_AGENT = "faka-mcp-stdio/2.1 (+https://faka.wawlp.com/mcp)"


class FakaMCPBridge:
    def __init__(self, endpoint: str, api_key: str = "", timeout: float = 25.0) -> None:
        self.endpoint = endpoint.rstrip("/")
        self.api_key = api_key.strip()
        self.timeout = timeout
        self.session_id: str = ""
        self.last_auth_status: str = ""
        self.last_key_prefix: str = ""

    def _base_headers(self) -> dict[str, str]:
        headers = {
            "User-Agent": USER_AGENT,
        }
        if self.api_key:
            headers["Authorization"] = f"Bearer {self.api_key}"
        if self.session_id:
            headers["Mcp-Session-Id"] = self.session_id
        return headers

    def post_jsonrpc(self, raw_body: bytes) -> tuple[int, bytes]:
        headers = self._base_headers()
        headers["Content-Type"] = "application/json"
        headers["Accept"] = "application/json, text/event-stream"

        req = urllib.request.Request(
            self.endpoint,
            data=raw_body,
            headers=headers,
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                sid = resp.headers.get("Mcp-Session-Id")
                if sid:
                    self.session_id = sid.strip()
                self.last_auth_status = (resp.headers.get("X-MCP-Auth") or "").strip()
                self.last_key_prefix = (resp.headers.get("X-MCP-Key-Prefix") or "").strip()
                return resp.status, resp.read()
        except urllib.error.HTTPError as exc:
            self.last_auth_status = (exc.headers.get("X-MCP-Auth") or "").strip() if exc.headers else ""
            body = exc.read() if exc.fp is not None else b""
            return exc.code, body

    def close_session(self) -> None:
        if not self.session_id:
            return
        req = urllib.request.Request(
            self.endpoint,
            headers=self._base_headers(),
            method="DELETE",
        )
        try:
            with urllib.request.urlopen(req, timeout=5.0):
                pass
        except Exception:
            pass

    def serve_stdio(self) -> int:
        if hasattr(sys.stdin, "reconfigure"):
            sys.stdin.reconfigure(encoding="utf-8")
        if hasattr(sys.stdout, "reconfigure"):
            sys.stdout.reconfigure(encoding="utf-8")

        try:
            for line in sys.stdin:
                stripped = line.strip()
                if not stripped:
                    continue
                try:
                    parsed: Any = json.loads(stripped)
                except json.JSONDecodeError as exc:
                    err_obj = {
                        "jsonrpc": "2.0",
                        "id": None,
                        "error": {"code": -32700, "message": f"invalid JSON input: {exc}"},
                    }
                    sys.stdout.write(json.dumps(err_obj, ensure_ascii=False) + "\n")
                    sys.stdout.flush()
                    continue

                req_id = parsed.get("id") if isinstance(parsed, dict) else None
                try:
                    status, resp_bytes = self.post_jsonrpc(stripped.encode("utf-8"))
                except Exception as exc:
                    if req_id is not None:
                        err_obj = {
                            "jsonrpc": "2.0",
                            "id": req_id,
                            "error": {"code": -32000, "message": f"upstream transport error: {exc}"},
                        }
                        sys.stdout.write(json.dumps(err_obj, ensure_ascii=False) + "\n")
                        sys.stdout.flush()
                    continue

                if status in (202, 204) or not resp_bytes.strip():
                    continue

                try:
                    resp_obj = json.loads(resp_bytes.decode("utf-8"))
                    sys.stdout.write(json.dumps(resp_obj, ensure_ascii=False) + "\n")
                    sys.stdout.flush()
                except Exception as exc:
                    if req_id is not None:
                        err_obj = {
                            "jsonrpc": "2.0",
                            "id": req_id,
                            "error": {
                                "code": -32001,
                                "message": f"upstream HTTP {status} non-JSON response: {exc}",
                            },
                        }
                        sys.stdout.write(json.dumps(err_obj, ensure_ascii=False) + "\n")
                        sys.stdout.flush()
        finally:
            self.close_session()
        return 0

    def self_test(self) -> int:
        steps = [
            (
                "initialize",
                {
                    "jsonrpc": "2.0",
                    "id": 1,
                    "method": "initialize",
                    "params": {
                        "protocolVersion": "2025-03-26",
                        "clientInfo": {"name": "faka-mcp-stdio-selftest", "version": "2.1.0"},
                    },
                },
            ),
            (
                "notifications/initialized",
                {"jsonrpc": "2.0", "method": "notifications/initialized"},
            ),
            ("tools/list", {"jsonrpc": "2.0", "id": 2, "method": "tools/list"}),
            ("resources/list", {"jsonrpc": "2.0", "id": 3, "method": "resources/list"}),
            ("prompts/list", {"jsonrpc": "2.0", "id": 4, "method": "prompts/list"}),
        ]
        for label, payload in steps:
            status, body = self.post_jsonrpc(json.dumps(payload).encode("utf-8"))
            if label == "notifications/initialized":
                if status not in (200, 202, 204):
                    print(f"[FAIL] {label}: HTTP {status}", file=sys.stderr)
                    return 1
                print(
                    f"[OK] {label}: HTTP {status} session={self.session_id} "
                    f"auth={self.last_auth_status or 'n/a'} prefix={self.last_key_prefix or '-'}"
                )
                continue
            if status != 200:
                print(f"[FAIL] {label}: HTTP {status} {body.decode('utf-8', 'replace')[:200]}", file=sys.stderr)
                return 1
            data = json.loads(body.decode("utf-8"))
            if "error" in data and data["error"]:
                print(f"[FAIL] {label}: {data['error']}", file=sys.stderr)
                return 1
            res = data.get("result", {})
            if label == "tools/list":
                names = [t.get("name") for t in res.get("tools", [])]
                print(f"[OK] {label}: {len(names)} tools -> {', '.join(names)}")
            elif label == "resources/list":
                uris = [r.get("uri") for r in res.get("resources", [])]
                print(f"[OK] {label}: {len(uris)} resources -> {', '.join(uris)}")
            elif label == "prompts/list":
                names = [p.get("name") for p in res.get("prompts", [])]
                print(f"[OK] {label}: {len(names)} prompts -> {', '.join(names)}")
            else:
                print(
                    f"[OK] {label}: protocol={res.get('protocolVersion')} "
                    f"server={res.get('serverInfo', {}).get('name')}@{res.get('serverInfo', {}).get('version')} "
                    f"auth={self.last_auth_status or 'n/a'}"
                )
        self.close_session()
        return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Faka Compare Radar MCP stdio bridge")
    parser.add_argument(
        "--endpoint",
        default=os.environ.get("FAKA_MCP_ENDPOINT", DEFAULT_ENDPOINT),
        help=f"Remote MCP Streamable HTTP endpoint (default: {DEFAULT_ENDPOINT})",
    )
    parser.add_argument(
        "--api-key",
        default=os.environ.get("FAKA_MCP_KEY", ""),
        help="Personal MCP Bearer key obtained via Google login on https://faka.wawlp.com/mcp",
    )
    parser.add_argument("--timeout", type=float, default=25.0, help="HTTP timeout in seconds")
    parser.add_argument("--self-test", action="store_true", help="Verify connectivity and list capabilities")
    args = parser.parse_args()

    bridge = FakaMCPBridge(endpoint=args.endpoint, api_key=args.api_key, timeout=args.timeout)
    if args.self_test:
        return bridge.self_test()
    return bridge.serve_stdio()


if __name__ == "__main__":
    raise SystemExit(main())
