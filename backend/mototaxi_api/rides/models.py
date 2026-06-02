from django.db import models
from mototaxi_api.users.models import User

class Ride(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pendiente'),
        ('accepted', 'Aceptado'),
        ('ongoing', 'En curso'),
        ('completed', 'Completado'),
        ('cancelled', 'Cancelado'),
    ]
    
    passenger = models.ForeignKey(User, on_delete=models.CASCADE, related_name='rides_as_passenger')
    driver = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='rides_as_driver')
    
    # Ubicaciones
    pickup_latitude = models.FloatField()
    pickup_longitude = models.FloatField()
    dropoff_latitude = models.FloatField()
    dropoff_longitude = models.FloatField()
    
    pickup_address = models.CharField(max_length=255)
    dropoff_address = models.CharField(max_length=255)
    
    # Detalles del viaje
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    estimated_distance = models.FloatField(null=True, blank=True)  # en km
    estimated_time = models.IntegerField(null=True, blank=True)  # en minutos
    estimated_fare = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    
    # Tiempos
    requested_at = models.DateTimeField(auto_now_add=True)
    accepted_at = models.DateTimeField(null=True, blank=True)
    started_at = models.DateTimeField(null=True, blank=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    
    # Notas
    special_requests = models.TextField(blank=True, null=True)
    cancellation_reason = models.CharField(max_length=255, blank=True, null=True)
    
    class Meta:
        ordering = ['-requested_at']
        verbose_name = 'Viaje'
        verbose_name_plural = 'Viajes'
    
    def __str__(self):
        return f"Viaje {self.id} - {self.passenger} a {self.dropoff_address}"

class RideTracking(models.Model):
    """Modelo para rastrear ubicación en tiempo real durante el viaje"""
    ride = models.ForeignKey(Ride, on_delete=models.CASCADE, related_name='tracking_points')
    latitude = models.FloatField()
    longitude = models.FloatField()
    timestamp = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Rastreo de Viaje'
        verbose_name_plural = 'Rastreos de Viajes'
    
    def __str__(self):
        return f"Tracking - Viaje {self.ride.id} - {self.timestamp}"
