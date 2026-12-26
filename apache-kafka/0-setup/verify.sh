#!/usr/bin/env bash
set -euo pipefail

echo "==> 1. Status kontenerów"
docker compose ps

echo "==> 2. Test połączenia z Kafka 4.0 (KRaft)"
TOPIC="_setup_smoke_test"
docker compose exec -T kafka /opt/kafka/bin/kafka-topics.sh \
  --bootstrap-server localhost:9092 \
  --create --if-not-exists --topic "$TOPIC" --partitions 1 --replication-factor 1

docker compose exec -T kafka /opt/kafka/bin/kafka-topics.sh \
  --bootstrap-server localhost:9092 \
  --describe --topic "$TOPIC"

docker compose exec -T kafka /opt/kafka/bin/kafka-topics.sh \
  --bootstrap-server localhost:9092 \
  --delete --topic "$TOPIC"

echo "==> 3. Test Schema Registry (http://localhost:8081/subjects)"
curl -sf http://localhost:8081/subjects && echo ""

echo "==> 4. Kafbat UI dostępny pod adresem: http://localhost:8080"
echo "OK: środowisko jest gotowe do pracy!"
