import json, os
import paho.mqtt.client as mqtt
from django.core.management.base import BaseCommand
from asgiref.sync import async_to_sync
from channels.layers import get_channel_layer
from telemetry.models import TelemetryMetric 
from django.utils import timezone

channel_layer = get_channel_layer()

def on_message(client, userdata, msg):
    try:
        # 1. Parse your gateway's incoming MQTT payload
        payload = json.loads(msg.payload.decode('utf-8'))
        print(f"Bridge {payload}")
        now = timezone.now()
        
        # 1. Dynamically unpack the metrics dictionary, matching your plan!
        # This handles the simulated metrics now, and seamlessly adapts to Kepler sensors later.
        metrics_to_save = {
            "oil_temperature": (payload.get('oil_temperature_c'), "°C"),
            "motor_rpm": (payload.get('motor_rpm'), "RPM"),
            "fluid_viscosity": (payload.get('fluid_viscosity_cst'), "cSt")
        }
        
        # Bulk insert into PostgreSQL for maximum speed
        logs = []
        for name, (val, unit) in metrics_to_save.items():
            if val is not None:
                logs.append(TelemetryMetric(
                    timestamp=now,
                    metric_name=name,
                    value=float(val),
                    unit=unit,
                    offset=0.0  # Ready for manual hardware configuration adjustments
                ))
        TelemetryMetric.objects.bulk_create(logs)

        # 3. Broadcast directly to all listening Vue 3 clients via Channels!
        async_to_sync(channel_layer.group_send)(
            "live_telemetry",
            {
                "type": "send_telemetry_update",
                "payload": payload
            }
        )
    except Exception as e:
        print(f"Error bridging telemetry message: {e}")

class Command(BaseCommand):
    help = "Bridges incoming Mosquitto MQTT packets to Django Channels"

    def handle(self, *args, **options):
        client = mqtt.Client()
        client.on_message = on_message
        broker_ip = os.environ.get("MQTT_BROKER_HOST", "127.0.0.1")
        client.connect(broker_ip, 1883, 60)
        client.subscribe("telemetry/industrial_pico")
        
        self.stdout.write(self.style.SUCCESS("MQTT-to-Channels Real-Time Bridge Active..."))
        client.loop_forever()
