"""Celowo uszkodzona wersja media-sorter dla warsztatu Modułu 20.
Zawiera 3 klasyczne bugi do zdiagnozowania metodą hipotez:
1. Puste pliki (0 B) mają identyczny hash SHA-256 -> fałszywe duplikaty.
2. Normalizacja nazwy usuwa/psuje spacje lub myli ścieżkę docelową (błędne replace).
3. Zapis manifestu undo.json używa błędnego klucza 'target' zamiast 'dst' i brak ensure_ascii=False.
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def safe_target_name(name: str) -> str:
    # BUG 2: agresywne obcięcie spacji bez zachowania rozszerzenia/rozdzielnika
    return name.replace(" ", "").lower().split(".")[0]


def scan_and_plan(root: Path) -> dict:
    seen: dict[str, str] = {}
    duplicates: list[tuple[str, str]] = []
    manifest: list[dict[str, str]] = []

    for item in sorted(root.iterdir()):
        if not item.is_file():
            continue
        # BUG 1: brak pomijania pustych plików (0 bajtów)!
        digest = sha256_file(item)
        if digest in seen:
            duplicates.append((item.name, seen[digest]))
        else:
            seen[digest] = item.name
        manifest.append({"src": str(item), "target": safe_target_name(item.name)})

    # BUG 3: brak ensure_ascii=False i niespójny klucz 'target' zamiast 'dst'
    Path("undo_manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    return {"duplicates": duplicates, "planned": len(manifest)}


if __name__ == "__main__":
    folder = Path(sys.argv[1] if len(sys.argv) > 1 else "./sample_files")
    result = scan_and_plan(folder)
    print(json.dumps(result, ensure_ascii=False, indent=2))
