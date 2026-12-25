"""media-sorter — wersja testowa do ćwiczeń diagnostyki i debugowania (M13).

Użycie:
  python3 broken_sorter.py ./sample_files
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def safe_target_name(name: str) -> str:
    return name.replace(" ", "").lower().split(".")[0]


def scan_and_plan(root: Path) -> dict:
    seen: dict[str, str] = {}
    duplicates: list[tuple[str, str]] = []
    manifest: list[dict[str, str]] = []

    for item in sorted(root.iterdir()):
        if not item.is_file():
            continue
        digest = sha256_file(item)
        if digest in seen:
            duplicates.append((item.name, seen[digest]))
        else:
            seen[digest] = item.name
        manifest.append({"src": str(item), "target": safe_target_name(item.name)})

    Path("undo_manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    return {"duplicates": duplicates, "planned": len(manifest)}


if __name__ == "__main__":
    folder = Path(sys.argv[1] if len(sys.argv) > 1 else "./sample_files")
    result = scan_and_plan(folder)
    print(json.dumps(result, ensure_ascii=False, indent=2))
