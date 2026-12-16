"""Minimal stdio MCP client for the installed serum-mcp server.

Spawns `uv --directory <serum-mcp> run serum-mcp` exactly as an MCP host
(Claude Code / Claude Desktop) would, with SERUM_PRESETS_PATH pointing at the
build workspace's staging Serum root, and exposes synchronous tool calls.
"""
from __future__ import annotations

import asyncio
import json
import os
import threading
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

SERUM_MCP_DIR = os.environ.get("SERUM_MCP_DIR", "/home/user/celian-mrc/serum-mcp")
WS = Path(__file__).resolve().parents[1]
SERUM_ROOT = WS / "serum_root"


def server_params() -> StdioServerParameters:
    env = dict(os.environ)
    env.update(
        SERUM_PRESETS_PATH=str(SERUM_ROOT / "Presets" / "User"),
        SERUM_TABLES_PATH=str(SERUM_ROOT / "Tables"),
        SERUM_SAMPLES_PATH=str(SERUM_ROOT / "Samples"),
    )
    env.pop("SAMPLE_BANK_PATH", None)
    return StdioServerParameters(
        command="uv", args=["--directory", SERUM_MCP_DIR, "run", "--quiet", "serum-mcp"], env=env
    )


class SerumMCP:
    """Keeps one MCP session open on a background event loop."""

    def __init__(self) -> None:
        self._loop = asyncio.new_event_loop()
        self._thread = threading.Thread(target=self._loop.run_forever, daemon=True)
        self._thread.start()
        self._ready = asyncio.run_coroutine_threadsafe(self._open(), self._loop).result(120)

    async def _open(self):
        self._stdio_cm = stdio_client(server_params())
        read, write = await self._stdio_cm.__aenter__()
        self._session_cm = ClientSession(read, write)
        self.session = await self._session_cm.__aenter__()
        init = await self.session.initialize()
        self.server_info = init.serverInfo
        tools = await self.session.list_tools()
        self.tools = {t.name: t for t in tools.tools}
        return True

    def call(self, name: str, args: dict | None = None, timeout: float = 300) -> tuple[bool, str]:
        async def _c():
            r = await self.session.call_tool(name, args or {})
            text = "\n".join(getattr(c, "text", "") for c in r.content)
            return (not r.isError), text

        return asyncio.run_coroutine_threadsafe(_c(), self._loop).result(timeout)

    def close(self) -> None:
        async def _close():
            await self._session_cm.__aexit__(None, None, None)
            await self._stdio_cm.__aexit__(None, None, None)

        try:
            asyncio.run_coroutine_threadsafe(_close(), self._loop).result(30)
        except Exception:
            pass
        self._loop.call_soon_threadsafe(self._loop.stop)


if __name__ == "__main__":
    m = SerumMCP()
    print("server:", m.server_info)
    for n, t in m.tools.items():
        print(n, json.dumps(t.inputSchema)[:200])
    m.close()
