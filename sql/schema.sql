CREATE EXTENSION IF NOT EXISTS timescaledb;

CREATE TABLE IF NOT EXISTS sensor_data (
    time TIMESTAMPTZ NOT NULL,
    sensor_id TEXT,
    temperature FLOAT,
    humidity FLOAT
);

SELECT create_hypertable('sensor_data', 'time', if_not_exists => TRUE);