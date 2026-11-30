import json
from channels.generic.websocket import AsyncWebsocketConsumer


class TestConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        # Accept the incoming connection from Vue
        await self.accept()
        print("🚀 Vue WebSocket connected!")

    async def disconnect(self, close_code):
        print(f"❌ WebSocket disconnected with code: {close_code}")

    async def receive(self, text_data):
        # Listen for data coming from Vue and echo it back
        data = json.loads(text_data)
        message = data.get('message', '')

        await self.send(text_data=json.dumps({
            'status': 'Message received!',
            'echo': message
        }))

class TelemetryConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        # 1. Dynamically read the scope path to log any connection info
        print(f"[CHANNELS] Inbound handshake caught with scope path: {self.scope['path']}")
        
        # 2. Force this channel connection into the matching group our bridge uses
        await self.channel_layer.group_add("live_telemetry", self.channel_name)
        
        # 3. Accept the connection protocol handshake safely
        await self.accept()
        print("[CHANNELS] Telemetry pipe successfully authorized and locked to live_telemetry group.")

    async def disconnect(self, close_code):
        # Leave the group channel on disconnect
        await self.channel_layer.group_discard("live_telemetry", self.channel_name)
        print(f"❌ WebSocket closed connection with code: {close_code}")

    async def send_telemetry_update(self, event):
        payload = event["payload"]
        await self.send(text_data=json.dumps(payload))