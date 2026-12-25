#!/usr/bin/env bash
# Szybki skrypt weryfikujący środowisko pod kurs ai-course-advanced
# Użycie: bash check-env.sh

set -u
ok=0
warn=0

check_cmd() {
  local label="$1"
  local cmd="$2"
  local hint="$3"
  if command -v "$cmd" >/dev/null 2>&1; then
    echo "OK   | $label ($($cmd --version 2>&1 | head -n 1))"
    ok=$((ok+1))
  else
    echo "BRAK | $label — $hint"
    warn=$((warn+1))
  fi
}

echo "=== Sprawdzanie środowiska ai-course-advanced ==="
check_cmd "Git" "git" "Linux: sudo apt install git | macOS: brew install git"
check_cmd "Python 3" "python3" "Linux: sudo apt install python3 python3-venv | macOS: brew install python"
check_cmd "curl" "curl" "Linux: sudo apt install curl"
check_cmd "Antigravity CLI (opcj.)" "agy" "Zainstaluj Antigravity App lub CLI z oficjalnej strony"
check_cmd "uv (opcj.)" "uv" "curl -LsSf https://astral.sh/uv/install.sh | sh"
check_cmd "Node / npx (dla M14)" "npx" "Linux: sudo apt install nodejs npm | macOS: brew install node"
check_cmd "Ollama (opcj., M19)" "ollama" "https://ollama.com/download"

echo ""
if python3 -c "import venv" >/dev/null 2>&1; then
  echo "OK   | Moduł Python venv dostępny"
else
  echo "BRAK | Python venv — uruchom: sudo apt install python3-venv"
  warn=$((warn+1))
fi

echo ""
echo "Podsumowanie: OK=$ok, Do uzupełnienia (część opcjonalna)=$warn"
echo "Wskazówka: git config --global user.name \"Twoje Imię\" && git config --global user.email \"ty@example.com\""
