from django.db import models # Importation du module qui permet de creer des modèles
from django.utils import timezone # pour gerer la date/heure avec prise en compte du fuseau horaire

# 1. Capteurs
class Sensor(models.Model):
    name = models.CharField(max_length=50)  # Nom du capteurs
    type = models.CharField(max_length=50)  # Type exact du capteur 
    unit = models.CharField(max_length=10)  # unité de mesure
    
    #Lorsqu'on affiche un objet sensor on verra "Temperature" au lieu de sensor object
    def __str__(self):
        return f"{self.name} ({self.unit})"

# 2. Mesures prises par les capteurs
class Mesure(models.Model):
    # Relation avec la table Sensor (un capteur peut avoir plusieurs mesures)
    sensor = models.ForeignKey(Sensor, on_delete=models.CASCADE, related_name="mesures")
    
    #Valeur mesurée par le capteur 
    value = models.FloatField()
    
    # Dtae et heure exactes ou la mesure a ete prise
    timestamp = models.DateTimeField(default=timezone.now)
    
    #Lorsqu'on affichera un objet mesure, on verra "Temperature 25.4°C"
    def __str__(self):
        return f"{self.sensor.name}: {self.value}{self.sensor.unit}"
    
# 3. Etat du filtre
class FilterStatus(models.Model):
    # Nom du filtre
    filter_name = models.CharField(max_length=50, default="filtre Principal")
    
    #Mesure de la difference de pression à travers le filtre
    pressure_drop = models.FloatField(help_text="Difference de pression")
    
    # etat actuel du filtre
    status = models.CharField(
        max_length=20,
        choices=[("OK", "OK"), ("CLOGGED", "Encrassé"), ("REPLACE", "A remplacer")],
        default="OK"
    )
    
    # Date et heure du dernier etat enregistrer
    timestamp = models.DateTimeField(default=timezone.now)
    
    # Quand on affiche un objet FilterStatus, on verra Filtre Principal - Encrassé (2025-09-11)
    def __str__(self):
        return f"{self.filter_name} - {self.status} ({self.timestamp})"