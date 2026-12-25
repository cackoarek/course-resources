# Checklista wdrożenia nowego pracownika (Onboarding)

## 1. Dzień pierwszy — środowisko i podstawy pracy
Pierwszego dnia nowy pracownik otrzymuje służbowy laptop z systemem Linux (lub Windows z WSL2) oraz dostęp do menedżera haseł. Najważniejsze zadania startowe to:
- konfiguracja **Git** (`user.name`, `user.email`, klucz SSH do repozytorium),
- uruchomienie izolowanego środowiska Pythona (`.venv` lub `uv`),
- zapoznanie się z plikiem `AGENTS.md` oraz `README.md` głównego projektu,
- przejście krótkiego szkolenia z bezpieczeństwa danych i zakazu wklejania sekretów do narzędzi AI.

## 2. Pierwszy tydzień — bezpieczna praca z kodem i AI
W pierwszym tygodniu każda nowa osoba wykonuje małe zadanie startowe na osobnej gałęzi Git (branch) i przechodzi niezależny przegląd zmian (`git diff` + code review). Przed wysłaniem pull requesta obowiązkowo uruchamiamy lokalne testy automatyczne oraz hook `pre-commit` blokujący przypadkowy wyciek kluczy API.

## 3. Dostępy i zasada najmniejszych uprawnień
Dostęp do systemów produkcyjnych oraz serwerów MCP przyznawany jest wyłącznie w zakresie niezbędnym do pełnienia bieżącej roli (*least privilege*). W pierwszym miesiącu nowy pracownik pracuje przede wszystkim na danych testowych lub w trybie *read-only*. Konto dostaje pełniejsze uprawnienia dopiero po zatwierdzeniu przez mentora oraz kierownika zespołu.

## 4. Spotkania i źródła wiedzy
Współpraca w zespole opiera się na krótkich asynchronicznych aktualizacjach w plikach `STATUS.md` zamiast długich spotkań statusowych. Wszystkie decyzje architektoniczne zapisujemy jako krótkie notatki ADR w folderze `docs/adr/`, dzięki czemu nowa osoba może szybko zrozumieć *dlaczego* wybrane rozwiązanie wygląda tak, a nie inaczej.

## 5. Podsumowanie pierwszego miesiąca
Pod koniec czwartego tygodnia mentor przeprowadza krótką rozmowę retrospektywną: co w dokumentacji wdrożeniowej było niejasne, które komendy sprawiły kłopot i jakie kroki warto uprościć dla kolejnej osoby dołączającej do zespołu.
