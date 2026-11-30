from rest_framework import viewsets, filters
from django_filters.rest_framework import DjangoFilterBackend
from .models import TelemetryMetric
from .serializers import TelemetryMetricSerializer

class TelemetryMetricViewSet(viewsets.ReadOnlyModelViewSet):
    """
    API endpoint that allows telemetry data to be viewed and queried.
    Provides standard GET listings out of the box.
    """
    queryset = TelemetryMetric.objects.all()
    serializer_class = TelemetryMetricSerializer
    
    # Enable filtering and sorting configuration layers
    backend_filters = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['metric_name']  # Allows Vue to query: ?metric_name=oil_temperature
    ordering_fields = ['timestamp']
    ordering = ['-timestamp'] # Default to newest logs first

    def get_queryset(self):
        """
        Optional: Limit the payload output so heavy data tracking 
        doesn't crash or slow down the browser rendering process.
        """
        queryset = super().get_queryset()
        limit = self.request.query_params.get('limit', None)
        if limit is not None:
            return queryset[:int(limit)]
        return queryset
