from kafka import KafkaConsumer
consumer = KafkaConsumer(
    "demo",
    bootstrap_servers="localhost:9092",
    group_id="py-consumer-group-2",
    auto_offset_reset="earliest",
    enable_auto_commit=True,
)
for msg in consumer:
    print(msg.value.decode("utf-8"))

