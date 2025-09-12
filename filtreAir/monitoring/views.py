from django.shortcuts import render
from .models import Sensor, Mesure

def dashboard(request):
    sensors = Sensor.objects.all() # recupere tous les capteurs
    mesures = Mesure.objects.all().order_by('-timestamp')[:20]  # les dernieres 20 mesures
    return render(request, 'dashboard.html', {
        'sensors': sensors, 
        'mesures': mesures
    
    })
