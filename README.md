# IoT Sensor Data Pipeline (MQTT + TimescaleDB)

This project demonstrates a real-time IoT data pipeline using MQTT for data ingestion and TimescaleDB for time-series storage.

## Overview

The pipeline simulates IoT sensors that continuously send temperature and humidity data. The data flows through MQTT and is stored in TimescaleDB for further analysis.

Architecture:

Producer (Sensor Simulator) → MQTT Broker → Consumer → TimescaleDB

---

## Technologies

* Python
* MQTT (Mosquitto)
* TimescaleDB (PostgreSQL)
* Docker
* psycopg2
* paho-mqtt

---

## Features

* Real-time data streaming
* Multiple sensor simulation
* Time-series database storage
* Dockerized infrastructure
* Secure environment configuration using `.env`

---

## Project Structure

```
iot-data-pipeline/
│
├── app/
│   ├── producer/
│   │   └── producer.py
│   ├── consumer/
│   │   └── consumer.py
│   └── config/
│       └── config.py
│
├── sql/
│   └── schema.sql
│
├── docker-compose.yml
├── requirements.txt
├── .env
├── .env.example
└── README.md
```

---

## Setup Instructions

### 1. Clone Repository

```
git clone <your-repo-url>
cd iot-data-pipeline
```

---

### 2. Setup Environment Variables

Create a `.env` file:

```
POSTGRES_USER=postgres
POSTGRES_PASSWORD=postgres
POSTGRES_DB=iot_db

MQTT_BROKER=localhost
MQTT_PORT=1883
MQTT_TOPIC=iot/sensor
```

---

### 3. Start Services (Docker)

```
docker-compose up -d
```

---

### 4. Install Dependencies

```
pip install -r requirements.txt
```

---

### 5. Setup Database

```
docker exec -it timescaledb psql -U postgres -d iot_db
```

Run SQL file:

```
\i sql/schema.sql
```

---

### 6. Run Consumer

```
python -m app.consumer.consumer
```

---

### 7. Run Producer

```
python -m app.producer.producer
```

---

## SQL Schema

Create a file: `sql/schema.sql`

```
CREATE EXTENSION IF NOT EXISTS timescaledb;

CREATE TABLE IF NOT EXISTS sensor_data (
    time TIMESTAMPTZ NOT NULL,
    sensor_id TEXT,
    temperature FLOAT,
    humidity FLOAT
);

SELECT create_hypertable('sensor_data', 'time', if_not_exists => TRUE);
```

---

---

## Example Query

```
SELECT sensor_id, COUNT(*)
FROM sensor_data
GROUP BY sensor_id;
```

---


## Conclusion

This project demonstrates a complete real-time IoT pipeline using modern data engineering tools and practices.
