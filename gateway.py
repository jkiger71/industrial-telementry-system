# gateway.py (Run locally inside your WSL terminal)
import serial
import json
import paho.mqtt.client as mqtt
import time

# 1. Configure Connection Paths
# Switch this to your actual device path discovered in WSL via 'ls /dev/ttyACM*'
SERIAL_PORT = '/dev/ttyACM0' 
BAUD_RATE = 115200

# Connect to Mosquitto mapping to localhost port exposed in docker-compose
MQTT_BROKER = '127.0.0.1' 
MQTT_PORT = 1883
MQTT_TOPIC = 'telemetry/industrial_pico'

print("🌉 Initializing Pico-to-MQTT Bridge Gateway...")

# 2. Setup MQTT Client
mqtt_client = mqtt.Client(callback_api_version=mqtt.CallbackAPIVersion.VERSION2)
try:
    mqtt_client.connect(MQTT_BROKER, MQTT_PORT, 60)
    mqtt_client.loop_start()
    print("✅ Successfully linked to Docker Mosquitto Broker")
except Exception as e:
    print(f"❌ Failed to connect to MQTT broker: {e}")
    exit(1)

# 3. Read Serial Stream and Forward Data
try:
    with serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=1) as ser:
        print(f"🔌 Listening to Pico on {SERIAL_PORT}...")
        
        while True:
            if ser.in_waiting > 0:
                # Read a line from the Pico USB stream
                line = ser.readline().decode('utf-8', errors='ignore').strip()
                
                # Check for your specific C printf header identifier
                if line.startswith("DATA:"):
                    # Strip 'DATA:' prefix and split csv parameters
                    csv_data = line.replace("DATA:", "")
                    parts = csv_data.split(',')
                    
                    if len(parts) >= 4:
                        # Build a clean structured JSON telemetry packet
                        payload = {
                            "oil_temperature_c": float(parts[0]),
                            "motor_rpm": float(parts[1]),
                            "fluid_viscosity_cst": float(parts[2]),
                            "phase_string": parts[3],
                            "sequence_id": int(time.time()), 
                            "anomaly_flag": 1 if float(parts[0]) > 80.0 else 0
                        }
                        
                        # Publish directly onto the Docker MQTT message highway!
                        mqtt_client.publish(MQTT_TOPIC, json.dumps(payload))
                        print(f"🚀 Forwarded to MQTT: {payload}")

except KeyboardInterrupt:
    print("\nStopping Gateway...")
finally:
    mqtt_client.loop_stop()
    mqtt_client.disconnect()
