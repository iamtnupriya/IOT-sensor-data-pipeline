import json
import time
import random
import paho.mqtt.client as mqtt
from app.config.config import MQTT_CONFIG

client = mqtt.Client()

client.connect(
    MQTT_CONFIG["broker"],
    MQTT_CONFIG["port"],
    60
)

print("Producer connected to MQTT")

while True:
    data = {
        "sensor_id": "sensor_1",
        "temperature": round(random.uniform(20, 35), 2),
        "humidity": round(random.uniform(40, 70), 2)
    }

    client.publish(MQTT_CONFIG["topic"], json.dumps(data))

    print("Sent:", data)

    time.sleep(2)