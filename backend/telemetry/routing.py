# your_app_name/routing.py
from django.urls import re_path
from telemetry import consumers

websocket_urlpatterns = [
    re_path(r'^ws/test/$', consumers.TestConsumer.as_asgi()), # type: ignore 
    re_path(r'^ws/telemetry/.*$', consumers.TelemetryConsumer.as_asgi()),  # type: ignore 
    
]
