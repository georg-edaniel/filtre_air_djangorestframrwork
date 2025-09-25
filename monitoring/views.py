from rest_framework import viewsets
from .models import Sensor
from .serializers import SensorSerializer
from django.shortcuts import render
from .models import Sensor  # ou tes modèles exacts

class SensorViewSet(viewsets.ModelViewSet):
    queryset = Sensor.objects.all()
    serializer_class = SensorSerializer

    # Optionnel : filtrer par type de capteur
    def get_queryset(self):
        sensor_type = self.request.query_params.get('sensor_type', None)
        if sensor_type:
            return Sensor.objects.filter(sensor_type=sensor_type)
        return Sensor.objects.all()

def dashboard(request):
    # récupère toutes les mesures (ou filtre par type si tu veux)
    sensors = Sensor.objects.all().order_by('-created_at')[:50]
    return render(request, 'dashboard.html', {'sensors': sensors})