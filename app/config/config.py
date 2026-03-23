import os
from dotenv import load_dotenv

# Load .env file
load_dotenv()

# Debug (optional - remove later)
print("ENV CHECK:",
      os.getenv("POSTGRES_DB"),
      os.getenv("POSTGRES_USER"),
      os.getenv("POSTGRES_PASSWORD"))

POSTGRES_CONFIG = {
    "host": "localhost",
    "database": os.getenv("POSTGRES_DB") or "iot_db", 
    "user": os.getenv("POSTGRES_USER") or "postgres",
    "password": os.getenv("POSTGRES_PASSWORD") or "postgres",
    "port": 5433
}

MQTT_CONFIG = {
    "broker": os.getenv("MQTT_BROKER") or "localhost",
    "port": int(os.getenv("MQTT_PORT") or 1883),
    "topic": os.getenv("MQTT_TOPIC") or "iot/sensor"
}

# Debug print (VERY IMPORTANT for now)
print("POSTGRES_CONFIG:", POSTGRES_CONFIG)
print("MQTT_CONFIG:", MQTT_CONFIG)

