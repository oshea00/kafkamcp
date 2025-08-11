from confluent_kafka import Producer
import sys

conf = {
    "bootstrap.servers": "localhost:9092",
    "client.id": "py-producer",
}
p = Producer(conf)

topic = "demo"


def delivery_report(err, msg):
    if err is not None:
        print(f"Delivery failed: {err}")
    else:
        print(f"Delivered to {msg.topic()} [{msg.partition()}] @ offset {msg.offset()}")


# Send some messages (or read from stdin)
messages = sys.argv[1:] or [f"hello-{i}" for i in range(5)]
for m in messages:
    p.produce(topic, value=m.encode("utf-8"), callback=delivery_report)
    p.poll(0)  # serve delivery callbacks

p.flush(10)  # wait up to 10s for deliveries
