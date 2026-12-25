# Polityka kopii zapasowych i odtwarzania danych (Backup & DR)

## 1. Harmonogram i zasada 3-2-1
Wszystkie krytyczne bazy danych produkcyjnych oraz repozytoria dokumentacji podlegają automatycznemu tworzeniu kopii zapasowych co **24 godziny** (okno nocne 02:00–03:30). Stosujemy zasadę **3-2-1**: trzy niezależne kopie danych, dwa różne nośniki lub klasy magazynu oraz jedna kopia przechowywana w oddzielnej lokalizacji geograficznej (off-site) odpornej na lokalną awarię.

## 2. Retencja i szyfrowanie
Dzienne kopie zapasowe przechowujemy przez 30 dni, tygodniowe przez 12 tygodni, a migawki miesięczne przez 12 miesięcy. Każda paczka backupowa jest szyfrowana przed opuszczeniem serwera źródłowego (AES-256). Klucze deszyfrujące nie mogą znajdować się w tym samym katalogu ani na tym samym koncie chmurowym co same archiwa.

## 3. Weryfikacja integralności i testy odtwarzania
Niezweryfikowana kopia zapasowa nie daje gwarancji bezpieczeństwa. Raz w miesiącu (w pierwszą środę miesiąca) zespół administracji wykonuje próbne odtworzenie losowo wybranej bazy w izolowanym środowisku testowym i uruchamia skrypt sprawdzający sumy kontrolne oraz podstawowe zapytania SQL. Wynik testu wraz z czasem odtworzenia zapisywany jest w raporcie zgodności.

## 4. Parametry RPO i RTO
Dla systemów kluczowych ustalone parametry to: **RPO = 24 godziny** (maksymalna akceptowalna utrata świeżych danych) oraz **RTO = 4 godziny** (maksymalny docelowy czas przywrócenia działania usługi po poważnej awarii). W razie awarii sprzętowej priorytetem jest najpierw zabezpieczenie aktualnych logów, potem uruchomienie instancji zastępczej z ostatniej poprawnej migawki, a na końcu pełny audyt spójności danych.

## 5. Rola użytkownika końcowego
Lokalne projekty robocze i notatki użytkowników na laptopach należy synchronizować z repozytorium Git. Nigdy nie przechowuj plików `.env` ani kluczy prywatnych wewnątrz archiwów przesyłanych do współdzielonych katalogów.
