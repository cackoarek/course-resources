"""Minimalny lokalny serwer MCP (JSON-RPC 2.0 po stdio) — tylko stdlib Pythona.

Test z terminala:
  printf '{"jsonrpc":"2.0","id":1,"method":"tools/list"}\n' | python3 server.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent / "dozwolone-dane"


def log(msg: str) -> None:
    print(f"[mcp-notes] {msg}", file=sys.stderr, flush=True)


def list_notes() -> list[str]:
    if not BASE_DIR.exists():
        return []
    return sorted(p.name for p in BASE_DIR.iterdir() if p.is_file() and p.suffix in {".md", ".txt"})


def read_note(name: str) -> str:
    target = (BASE_DIR / name).resolve()
    base_resolved = BASE_DIR.resolve()
    if base_resolved not in target.parents or not target.is_file():
        return "BLAD: niedozwolona sciezka lub brak pliku."
    return target.read_text(encoding="utf-8")


TOOLS = [
    {
        "name": "list_notes",
        "description": "Zwraca listę plików .md i .txt z dozwolonego folderu.",
        "inputSchema": {"type": "object", "properties": {}, "required": []},
    },
    {
        "name": "read_note",
        "description": "Bezpiecznie odczytuje zawartość wskazanej notatki (ochrona przed path traversal).",
        "inputSchema": {
            "type": "object",
            "properties": {"name": {"type": "string", "description": "Nazwa pliku z list_notes"}},
            "required": ["name"],
        },
    },
]


def handle(req: dict) -> dict | None:
    mid = req.get("id")
    method = req.get("method", "")
    params = req.get("params") or {}
    if method == "initialize":
        return {
            "jsonrpc": "2.0",
            "id": mid,
            "result": {
                "protocolVersion": "2024-11-05",
                "capabilities": {"tools": {}},
                "serverInfo": {"name": "notes-local-mcp", "version": "1.0.0"},
            },
        }
    if method == "notifications/initialized":
        return None
    if method == "tools/list":
        return {"jsonrpc": "2.0", "id": mid, "result": {"tools": TOOLS}}
    if method == "tools/call":
        name = params.get("name")
        args = params.get("arguments") or {}
        if name == "list_notes":
            out = "\n".join(list_notes()) or "(brak plików)"
        elif name == "read_note":
            out = read_note(str(args.get("name", "")))
        else:
            out = f"BLAD: nieznane narzędzie {name}"
        return {"jsonrpc": "2.0", "id": mid, "result": {"content": [{"type": "text", "text": out}]}}
    if mid is None:
        return None
    return {"jsonrpc": "2.0", "id": mid, "error": {"code": -32601, "message": f"Method not found: {method}"}}


def main() -> None:
    log(f"start base_dir={BASE_DIR}")
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
        except json.JSONDecodeError as exc:
            log(f"bad json: {exc}")
            continue
        resp = handle(req)
        if resp is not None:
            print(json.dumps(resp, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
