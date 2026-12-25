# Procedura działania działu wsparcia technicznego

## 1. Godziny pracy i kanały kontaktu
Pierwsza linia wsparcia technicznego pracuje od poniedziałku do piątku w godzinach **08:00–18:00** czasu środkowoeuropejskiego (CET/CEST). Klienci mogą kontaktować się za pomocą systemu zgłoszeń (ticketów), czatu w panelu klienta oraz poczty elektronicznej pomoc@example.com. W weekendy i dni ustawowo wolne od pracy działa wyłącznie dyżur awaryjny przeznaczony dla incydentów krytycznych oznaczonych jako P1.

## 2. Priorytety zgłoszeń i czasy reakcji (SLA)
Każde nowe zgłoszenie otrzymuje priorytet od P1 do P3 na podstawie wpływu na pracę klienta:
- **P1 (krytyczny):** całkowita niedostępność systemu produkcyjnego lub podejrzenie utraty danych. Pierwsza reakcja do 15 minut, eskalacja natychmiastowa do zespołu SRE.
- **P2 (wysoki):** poważna usterka części funkcji bez pełnego zatrzymania biznesu. Pierwsza reakcja do 2 godzin roboczych.
- **P3 (standardowy):** pytania konfiguracyjne, drobne błędy wyświetlania, prośby o dokumentację. Pierwsza reakcja do 8 godzin roboczych.

## 3. Standard komunikacji z użytkownikiem
Każda odpowiedź powinna być zwięzła, uprzejma i oparta na zweryfikowanych informacjach z bazy wiedzy. Unikaj zgadywania dat naprawy, jeśli zespół inżynierski nie potwierdził jeszcze harmonogramu. Jeżeli potrzebujesz logów lub zrzutu ekranu, poproś wyraźnie o zamazanie haseł, kluczy API oraz danych osobowych klientów przed wysłaniem załącznika.

## 4. Eskalacja i zamykanie zgłoszeń
Zgłoszenie można zamknąć dopiero po potwierdzeniu klienta albo po 5 dniach roboczych bez odpowiedzi (z dwukrotnym przypomnieniem). Wszystkie rozwiązania powtarzalnych problemów trafiają raz w tygodniu do wewnętrznego repozytorium poradników w formacie Markdown. Dzięki temu następny konsultant rozwiązuje identyczny przypadek w kilka minut bez ponownego angażowania zespołu programistów.

## 5. Przekazanie zmiany
Na koniec dnia roboczego dyżurujący konsultant zapisuje krótki status w dzienniku zmiany: otwarte incydenty P1/P2, oczekujące eskalacje i planowane okna serwisowe na kolejny dzień.
