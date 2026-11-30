from rest_framework import serializers
from .models import TelemetryMetric

class TelemetryMetricSerializer(serializers.ModelSerializer):
    class Meta:
        model = TelemetryMetric
        # Include all fields from your future-proof universal sensor model
        fields = ['id', 'timestamp', 'metric_name', 'value', 'unit', 'offset']
