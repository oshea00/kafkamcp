# Kafka MCP Playground

A quick playground setup for experimenting with Apache Kafka using Docker containers and simple Python producer/consumer scripts.

## Overview

This project provides a minimal Kafka environment for learning and testing Kafka concepts without the complexity of a full production setup. It includes:

- Single-node Kafka cluster with KRaft mode (no Zookeeper required)
- Web-based Kafka UI for cluster monitoring
- Simple Python producer and consumer examples
- Easy Docker-based setup and teardown

## Quick Start

1. **Start the Kafka cluster:**
   ```bash
   docker-compose up -d
   ```

2. **Create a demo topic:**
   ```bash
   ./createdemo.sh
   ```

3. **Send some messages:**
   ```bash
   uv run python producer.py
   ```

4. **Consume messages in another terminal:**
   ```bash
   uv run python consumer.py
   ```

5. **View cluster in Kafka UI:**
   Open http://localhost:8080 in your browser

## What's Included

- `docker-compose.yml`: Kafka cluster with UI
- `producer.py`: Simple message producer using kafka-python
- `consumer.py`: Simple message consumer using kafka-python
- `pure_producer.py`: Minimal producer example using kafka-python
- `pure_consumer.py`: Minimal consumer example using kafka-python
- `createdemo.sh`: Script to create demo topic

## Example Scripts

The project includes multiple examples to demonstrate different Kafka client libraries:

**Using kafka-python library:**
```bash
# Send messages
uv run python producer.py
uv run python pure_producer.py

# Consume messages
uv run python consumer.py  
uv run python pure_consumer.py
```

**Library Support:**
- `kafka-python>=2.2.15`: Pure Python Kafka client
- `confluent-kafka>=2.11.0`: High-performance C-based client (ready for future examples)

## Requirements

- Docker and Docker Compose
- Python 3.12+
- uv (Python package manager)

## Clean Up

Stop services:
```bash
docker-compose down
```

Remove all data:
```bash
docker-compose down -v
```

## Next Steps

Once you have the basic setup running, try:
- Modifying the producer to send different message types
- Creating additional topics with different partition counts
- Experimenting with consumer groups
- Exploring the Kafka UI to understand cluster metrics