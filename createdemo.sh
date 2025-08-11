#!/bin/bash
# Inside the container, use the internal listener (kafka:29092)
docker exec -it kafka bash -c \
  "/opt/bitnami/kafka/bin/kafka-topics.sh --create --topic demo --partitions 1 --replication-factor 1 --if-not-exists --bootstrap-server kafka:29092 && \
   /opt/bitnami/kafka/bin/kafka-topics.sh --list --bootstrap-server kafka:29092"

