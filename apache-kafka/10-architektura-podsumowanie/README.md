# Warsztat końcowy — Apache Kafka 4.0 + Avro + Python

Pliki do warsztatu z modułu `10-architektura-podsumowanie`:
- `platnosc.avsc` — schemat Avro z `logicalType: "decimal"` (bez `float`/`double`).
- `requirements.txt` — zależności Pythona (`confluent-kafka[avro]`, `fastavro`, `requests`).
- `producer.py` — idempotentny producent (`acks=all`, `linger.ms=5`, `lz4`).
- `consumer.py` — konsument z `CooperativeStickyAssignor` i ręcznym `commit()`.

## Wymagania wstępne
Uruchomione środowisko z katalogu `0-setup/` (`docker compose up -d`).

## Instalacja i uruchomienie

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Terminal 1 (konsument A)
python3 consumer.py --name konsument-A

# Terminal 2 (konsument B — obserwuj rebalans!)
python3 consumer.py --name konsument-B

# Terminal 3 (producent)
python3 producer.py --count 20 --delay 0.2
```
