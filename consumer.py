from confluent_kafka import Consumer, KafkaException, KafkaError
import sys
import signal

conf = {
    "bootstrap.servers": "localhost:9092",
    "group.id": "py-consumer-group-1",
    "auto.offset.reset": "earliest",  # start at earliest if no committed offset
    "enable.auto.commit": True,
}

c = Consumer(conf)
topic = "demo"
running = True


def handle_sigint(sig, frame):
    global running
    running = False


signal.signal(signal.SIGINT, handle_sigint)

c.subscribe([topic])
print("Consuming. Ctrl+C to stop.")
try:
    while running:
        msg = c.poll(1.0)  # seconds
        if msg is None:
            continue
        if msg.error():
            if msg.error().code() != KafkaError._PARTITION_EOF:
                raise KafkaException(msg.error())
            continue
        print(
            f"key={msg.key()} value={msg.value().decode('utf-8')} "
            f"topic={msg.topic()} partition={msg.partition()} offset={msg.offset()}"
        )
finally:
    c.close()
    print("Consumer closed.")
