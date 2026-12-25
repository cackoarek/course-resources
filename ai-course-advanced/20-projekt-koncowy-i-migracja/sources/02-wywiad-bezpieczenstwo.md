# Notatka z wywiadu: Kierownik działu bezpieczeństwa (2026-03-10)

## Kluczowe ustalenia
- Największym ryzykiem przy wdrażaniu asystentów badawczych jest **wyciek danych poufnych** przez niekontrolowane wklejanie dokumentów do zewnętrznych narzędzi.
- Wszystkie źródła pobierane z internetu lub poczty należy traktować jako **nieufne dane** (ryzyko *prompt injection*).
- Każdy raport końcowy musi zawierać jawne odwołania do plików źródłowych oraz sekcję „Czego nie wiadomo / braki danych”.

## Wymagania audytowe
1. Brak zapisywania kluczy API w repozytorium (`.gitignore` + hook `pre-commit`).
2. Reprodukowalność: zapisanie pytań testowych (`evals.json`) i wyniku `Hit@2`.
