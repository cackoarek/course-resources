# Raport badawczy: Efektywność małych modeli LLM w firmach (2026)

## 1. Wyniki pilotażu
Wewnętrzny pilotaż w zespole wsparcia (Q1 2026) pokazał, że lokalne modele 7B–8B skracają średni czas kategoryzacji zgłoszeń z **14 minut do 4 minut** przy zachowaniu 91% zgodności z oceną człowieka.

## 2. Koszty infrastruktury
- Uruchomienie lokalne (stacja robocza 24 GB VRAM): koszt krańcowy ~0,02 PLN za 100 zgłoszeń.
- API chmurowe (model flagowy): koszt ~1,80 PLN za 100 zgłoszeń.
- Wniosek: zadania klasyfikacji i streszczania warto kierować do modelu lokalnego, a złożoną syntezę do modelu chmurowego.

## 3. Ograniczenia
Modele 8B częściej gubią szczegóły w dokumentach dłuższych niż 12 stron — wymagają wcześniejszego podziału na sekcje (chunking) i weryfikacji cytatów.
