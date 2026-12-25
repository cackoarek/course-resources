# ADR-001: Domyślny tryb `--dry-run` i manifest `undo_manifest.json`

- **Status:** Zaakceptowane
- **Kontekst:** Narzędzie operuje na prywatnych plikach użytkownika; błąd agenta nie może prowadzić do utraty danych.
- **Decyzja:** Domyślnie program tylko wypisuje plan i zapisuje `undo_manifest.json` (UTF-8, `ensure_ascii=False`). Fizyczne przenoszenie wymaga jawnej flagi `--apply`.
- **Konsekwencje:** Bezpieczeństwo i łatwe testowanie na `tmp_path` / `TemporaryDirectory`, kosztem jednego dodatkowego kroku przed zmianą plików.
