# Setup 0 — lokalne środowisko Apache Kafka 4.0 (KRaft)

Pliki startowe do lokalnego laboratorium (dev/sandbox):
- `docker-compose.yml` — pojedynczy węzeł `apache/kafka:4.0.0` (KRaft, tryb `broker,controller`), **Confluent Schema Registry** (uwaga: licencja CCL) oraz **Kafbat UI**.
- `verify.sh` — krótki skrypt sprawdzający działanie Kafki i Schema Registry.

## Uruchomienie

```bash
docker compose up -d
chmod +x verify.sh && ./verify.sh
```

- Kafbat UI: http://localhost:8080
- Schema Registry: http://localhost:8081
- Kafka bootstrap (z hosta): `localhost:9092`
- Kafka bootstrap (między kontenerami): `kafka:29092`

## Sprzątanie

```bash
docker compose down -v
```
