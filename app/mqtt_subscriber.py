import time
import json
import math
import os

import paho.mqtt.client as mqtt

from app.database import Base, SessionLocal, engine
from app.models import AlertSettings, Measurement


TOPIC = "dustlab/pm25"
SETTINGS_TOPIC = "dustlab/settings/threshold"


def on_connect(client, userdata, flags, reason_code, properties):
    if reason_code == 0:
        client.subscribe(TOPIC)
        print(f"Subscribed to {TOPIC}", flush=True)
    else:
        print(f"MQTT connection failed: {reason_code}", flush=True)


def on_message(client, userdata, message):
    try:
        data = json.loads(message.payload.decode("utf-8"))
        value = data["pm25"]
        source = data.get("source", "simulated")

        if source not in ("simulated", "sensor"):
            raise ValueError("Invalid measurement source")

        if isinstance(value, bool):
            raise ValueError("PM2.5 must be a number")

        pm25 = float(value)

        if not math.isfinite(pm25) or pm25 < 0:
            raise ValueError("Invalid PM2.5 value")

    except (ValueError, TypeError, KeyError) as error:
        print(f"Ignored message: {error}", flush=True)
        return

    with SessionLocal() as db:
        db.add(Measurement(pm25=pm25, source=source))
        db.commit()

    print(f"Saved MQTT PM2.5: {pm25}", flush=True)

def publish_threshold(client):
    with SessionLocal() as db:
        settings = db.get(AlertSettings, 1)

        if settings is None:
            return

        threshold = settings.threshold

    message = json.dumps({"threshold": threshold})

    result = client.publish(
        SETTINGS_TOPIC,
        message,
        qos=1,
        retain=True,
    )

    if result.rc != mqtt.MQTT_ERR_SUCCESS:
        print("Could not publish alert threshold", flush=True)
        return

    try:
        result.wait_for_publish(timeout=5)
    except (RuntimeError, ValueError) as error:
        print(f"Threshold publish error: {error}", flush=True)
        return

    if result.is_published():
        print(f"Published alert threshold: {threshold}", flush=True)
    else:
        print("Threshold was not acknowledged by broker", flush=True)

def main():
    Base.metadata.create_all(bind=engine)

    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
    client.username_pw_set(
        os.environ["MQTT_USERNAME"],
        os.environ["MQTT_PASSWORD"],
    )

    client.on_connect = on_connect
    client.on_message = on_message

    client.connect(os.getenv("MQTT_HOST", "mosquitto"), 1883, 60)
    client.loop_start()

    try:
        while True:
            if client.is_connected():
                publish_threshold(client)

            time.sleep(10)
    finally:
        client.loop_stop()
        client.disconnect()


if __name__ == "__main__":
    main()
