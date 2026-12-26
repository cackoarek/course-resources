"""Przykładowy producent Apache Kafka + Avro (Schema Registry).

Uruchomienie:
  python3 producer.py --count 20 --delay 0.2
"""
from __future__ import annotations

import argparse
import random
import time
from decimal import Decimal
from pathlib import Path

from confluent_kafka import Producer
from confluent_kafka.schema_registry import SchemaRegistryClient
from confluent_kafka.schema_registry.avro import AvroSerializer
from confluent_kafka.serialization import MessageField, SerializationContext


def delivery_report(err, msg) -> None:
    if err is not None:
        print(f"[BŁĄD] dostarczenie nie powiodło się: {err}")
    else:
        print(
            f"[OK] topic={msg.topic()} P{msg.partition()} "
            f"offset={msg.offset()} key={msg.key().decode('utf-8')}"
        )


def main() -> None:
    parser = argparse.ArgumentParser(description="Producent płatności Avro")
    parser.add_argument("--bootstrap", default="localhost:9092")
    parser.add_argument("--registry", default="http://localhost:8081")
    parser.add_argument("--topic", default="platnosci")
    parser.add_argument("--count", type=int, default=20)
    parser.add_argument("--delay", type=float, default=0.25)
    args = parser.parse_args()

    schema_path = Path(__file__).with_name("platnosc.avsc")
    schema_str = schema_path.read_text(encoding="utf-8")

    sr_client = SchemaRegistryClient({"url": args.registry})
    avro_serializer = AvroSerializer(sr_client, schema_str)

    producer = Producer(
        {
            "bootstrap.servers": args.bootstrap,
            "acks": "all",
            "enable.idempotence": True,
            "linger.ms": 5,
            "compression.type": "lz4",
        }
    )

    users = ["user-01", "user-02", "user-03", "user-04", "user-05"]
    for i in range(1, args.count + 1):
        user_id = random.choice(users)
        kwota = Decimal(f"{random.randint(10, 999)}.{random.randint(0, 99):02d}")
        record = {
            "id": i,
            "user_id": user_id,
            "kwota": kwota,
            "waluta": "PLN",
        }
        payload = avro_serializer(
            record, SerializationContext(args.topic, MessageField.VALUE)
        )
        producer.produce(
            topic=args.topic,
            key=user_id.encode("utf-8"),
            value=payload,
            on_delivery=delivery_report,
        )
        producer.poll(0)
        if args.delay > 0:
            time.sleep(args.delay)

    remaining = producer.flush(10.0)
    if remaining:
        print(f"[UWAGA] Nie wysłano {remaining} wiadomości.")


if __name__ == "__main__":
    main()
