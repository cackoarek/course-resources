"""Przykładowy konsument Apache Kafka + Avro (ręczny commit, CooperativeStickyAssignor).

Uruchomienie (otwórz w 2 terminalach, żeby obserwować podział partycji i rebalans):
  python3 consumer.py --name konsument-A
  python3 consumer.py --name konsument-B
"""
from __future__ import annotations

import argparse
import signal
from pathlib import Path

from confluent_kafka import Consumer, KafkaError
from confluent_kafka.schema_registry import SchemaRegistryClient
from confluent_kafka.schema_registry.avro import AvroDeserializer
from confluent_kafka.serialization import MessageField, SerializationContext

RUNNING = True


def _stop(_sig, _frame) -> None:
    global RUNNING
    RUNNING = False


def main() -> None:
    parser = argparse.ArgumentParser(description="Konsument płatności Avro")
    parser.add_argument("--bootstrap", default="localhost:9092")
    parser.add_argument("--registry", default="http://localhost:8081")
    parser.add_argument("--topic", default="platnosci")
    parser.add_argument("--group", default="anti-fraud")
    parser.add_argument("--name", default="konsument-A")
    args = parser.parse_args()

    signal.signal(signal.SIGINT, _stop)
    signal.signal(signal.SIGTERM, _stop)

    schema_path = Path(__file__).with_name("platnosc.avsc")
    schema_str = schema_path.read_text(encoding="utf-8")

    sr_client = SchemaRegistryClient({"url": args.registry})
    avro_deserializer = AvroDeserializer(sr_client, schema_str)

    consumer = Consumer(
        {
            "bootstrap.servers": args.bootstrap,
            "group.id": args.group,
            "auto.offset.reset": "earliest",
            "enable.auto.commit": False,
            "partition.assignment.strategy": "cooperative-sticky",
        }
    )

    def on_assign(_c, partitions):
        parts = [f"P{p.partition}" for p in partitions]
        print(f"[{args.name}] Przydzielono partycje: {', '.join(parts) or '(brak)'}")

    def on_revoke(_c, partitions):
        parts = [f"P{p.partition}" for p in partitions]
        print(f"[{args.name}] Odebrano partycje (rebalans): {', '.join(parts) or '(brak)'}")

    consumer.subscribe([args.topic], on_assign=on_assign, on_revoke=on_revoke)
    print(f"[{args.name}] Start nasłuchu: topic={args.topic}, group={args.group} (Ctrl+C aby zakończyć)")

    try:
        while RUNNING:
            msg = consumer.poll(1.0)
            if msg is None:
                continue
            if msg.error():
                if msg.error().code() == KafkaError._PARTITION_EOF:
                    continue
                print(f"[{args.name}] Błąd: {msg.error()}")
                continue
            record = avro_deserializer(
                msg.value(), SerializationContext(msg.topic(), MessageField.VALUE)
            )
            key = msg.key().decode("utf-8") if msg.key() else None
            print(
                f"[{args.name}] P{msg.partition()} off={msg.offset()} "
                f"key={key} -> {record}"
            )
            consumer.commit(message=msg, asynchronous=False)
    finally:
        consumer.close()
        print(f"[{args.name}] Zamknięto konsumenta.")


if __name__ == "__main__":
    main()
