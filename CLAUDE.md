# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a Python-based Kafka demonstration project using Docker containers. The codebase consists of simple producer and consumer scripts that work with a local Kafka cluster running in Docker.

## Architecture

The project uses a single-node Kafka cluster with KRaft mode (no Zookeeper) running in Docker:

- **Kafka Broker**: Bitnami Kafka 3.7 container with dual listeners:
  - External: `localhost:9092` for host/WSL2 clients
  - Internal: `kafka:29092` for inter-container communication
- **Kafka UI**: Web interface at `localhost:8080` for cluster management
- **Python Scripts**: Simple producer/consumer using `kafka-python` library

## Development Setup

Start the Kafka cluster:
```bash
docker-compose up -d
```

Create demo topic and list topics:
```bash
./createdemo.sh
```

Run producer to send messages:
```bash
uv run python producer.py
```

Run consumer to receive messages:
```bash
uv run python consumer.py
```

## Key Connection Details

- **From Host/WSL2**: Use `localhost:9092` for bootstrap servers
- **From Docker containers**: Use `kafka:29092` for bootstrap servers
- **Kafka Admin Scripts**: Located at `/opt/bitnami/kafka/bin/` inside the Kafka container
- **Default Topic**: `demo` with 1 partition, replication factor 1

## Package Management

This project uses `uv` for Python dependency management. The main dependency is `kafka-python>=2.2.15`.

Install dependencies:
```bash
uv sync
```

## Docker Management

View Kafka UI: http://localhost:8080

Execute commands inside Kafka container:
```bash
docker exec -it kafka bash
```

Stop services:
```bash
docker-compose down
```

Remove volumes (reset data):
```bash
docker-compose down -v
```