# SPEC.md — media-sorter (wzór referencyjny M12)

## Cel
Bezpieczne porządkowanie lokalnego katalogu plików i multimediów z podglądem zmian (`--dry-run`) i możliwością cofnięcia (`undo`).

## Zakres MVP
1. Skanowanie pojedynczego katalogu wejściowego.
2. Wykrywanie duplikatów na podstawie SHA-256 (z pominięciem plików pustych 0 B).
3. Generowanie planu przeniesienia bez dotykania dysku (`--dry-run`).
4. Zapis manifestu `undo_manifest.json` (`src`, `target`) z poprawnym UTF-8 (`ensure_ascii=False`).

## Poza zakresem MVP (YAGNI)
- Automatyczne usuwanie duplikatów bez zgody użytkownika.
- Integracja z chmurą (S3 / Google Drive).
- Interfejs graficzny WWW.

## Kryteria akceptacji (Given–When–Then)
- **Given** dwa puste pliki (0 B), **When** uruchomię skan, **Then** żaden nie jest oznaczany jako duplikat.
- **Given** plik `Raport końcowy.pdf`, **When** wygeneruję nazwę docelową, **Then** zachowuje rozszerzenie `.pdf` i czytelny separator (np. `raport_koncowy.pdf`).
- **Given** polskie znaki w nazwie pliku, **When** zapiszę `undo_manifest.json`, **Then** znaki `ą, ć, ę, ł, ń, ó, ś, ź, ż` pozostają czytelne.
