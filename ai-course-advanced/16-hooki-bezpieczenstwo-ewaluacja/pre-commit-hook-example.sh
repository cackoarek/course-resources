#!/usr/bin/env bash
# Bezpieczny hook pre-commit sprawdzający wyłącznie DODANE linie oraz pliki ze spacjami.
set -euo pipefail

# 1. Blokuj dodawanie podejrzanych sekretów (ignoruje linie usuwane zaczynające się od '-')
if git diff --cached -U0 | grep -E '^\+[^+].*(API_KEY|SECRET_KEY|sk-[A-Za-z0-9]{16,}|AIza[0-9A-Za-z_-]{20,})' >/dev/null 2>&1; then
  echo "BLOKADA pre-commit: wykryto możliwy sekret w dodanych liniach!" >&2
  echo "Usuń klucz, przenieś go do .env i dodaj .env do .gitignore." >&2
  exit 1
fi

# 2. Sprawdź składnię dodanych/zmienionych plików Python (bezpiecznie dla spacji w nazwach)
while IFS= read -r -d '' f; do
  if [ -f "$f" ]; then
    python3 -m py_compile "$f"
  fi
done < <(git diff --cached --name-only -z --diff-filter=ACM | grep -z '\.py$' || true)

exit 0
