# Podsumowanie artykułu: Architektury RAG w praktyce

## Wnioski empiryczne
- Samo wyszukiwanie wektorowe (dense retrieval) potrafi przegapić dokładne kody błędów, nazwy produktów i daty.
- Połączenie wyszukiwania słownego (BM25 / TF-IDF) z semantycznym oraz prostym rerankingiem poprawia metrykę **Hit@3** średnio o **12–18 punktów procentowych**.
- Próg odcięcia (*confidence threshold*) jest kluczowy: lepiej zwrócić `BRAK ŹRÓDŁA` niż wygenerować zmyśloną odpowiedź.

## Rola cytowania
Użytkownik szybciej weryfikuje wniosek, gdy obok twierdzenia widzi nazwę pliku i krótki cytat (1 zdanie) zamiast ogólnego opisu.
