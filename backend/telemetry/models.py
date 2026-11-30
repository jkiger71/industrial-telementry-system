from django.db import models
from django.utils import timezone

class TelemetryMetric(models.Model):
    # Timestamps are indexed so your real-time charts load instantly
    timestamp = models.DateTimeField(default=timezone.now, db_index=True)
    
    # What sensor/channel is this? (e.g., "dht11_temp", "mpu6050_gyro_x", "ultrasonic_dist")
    metric_name = models.CharField(max_length=64, db_index=True)
    
    value = models.FloatField()
    
    # Optional metadata parameters to keep things simple
    unit = models.CharField(max_length=16, blank=True, null=True) # e.g., "°C", "cm", "deg/s"
    offset = models.FloatField(default=0.0) # Hardware calibration adjustment if needed

    class Meta:
        ordering = ['-timestamp']
        verbose_name = "Telemetry Metric"
        verbose_name_plural = "Telemetry Metrics"

    def __str__(self):
        return f"[{self.timestamp.strftime('%H:%M:%S')}] {self.metric_name}: {self.value} {self.unit or ''}"
