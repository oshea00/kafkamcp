from kafka import KafkaProducer
producer = KafkaProducer(bootstrap_servers="localhost:9092")
for i in range(5):
    producer.send("demo", value=f"hello-{i}".encode("utf-8"))
producer.flush()

