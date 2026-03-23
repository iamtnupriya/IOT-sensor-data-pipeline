import json
import psycopg2
import paho.mqtt.client as mqtt
from datetime import datetime
from app.config.config import POSTGRES_CONFIG, MQTT_CONFIG

# Database connection
conn = psycopg2.connect(**POSTGRES_CONFIG)
cursor = conn.cursor()

def on_connect(client, userdata, flags, rc):
    print("Connected to MQTT Broker")
    client.subscribe(MQTT_CONFIG["topic"])

def on_message(client, userdata, msg):
    try:
        data = json.loads(msg.payload.decode())

        print("Received:", data)

        cursor.execute(
            """
            INSERT INTO sensor_data (time, sensor_id, temperature, humidity)
            VALUES (%s, %s, %s, %s)
            """,
            (
                datetime.now(),
                data["sensor_id"],
                data["temperature"],
                data["humidity"]
            )
        )
        conn.commit()

        print("Inserted into DB")

    except Exception as e:
        conn.rollback()  
        print("Error:", e)

        
# MQTT setup
client = mqtt.Client()
client.on_connect = on_connect
client.on_message = on_message

client.connect(
    MQTT_CONFIG["broker"],
    MQTT_CONFIG["port"],
    60
)

client.loop_forever()