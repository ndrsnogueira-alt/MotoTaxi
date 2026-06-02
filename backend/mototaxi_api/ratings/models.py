from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from mototaxi_api.users.models import User
from mototaxi_api.rides.models import Ride

class Rating(models.Model):
    ride = models.OneToOneField(Ride, on_delete=models.CASCADE, related_name='rating')
    
    # Calificación del conductor por pasajero
    passenger_rating = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)], null=True, blank=True)
    passenger_comment = models.TextField(blank=True, null=True)
    
    # Calificación del pasajero por conductor
    driver_rating = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)], null=True, blank=True)
    driver_comment = models.TextField(blank=True, null=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Calificación'
        verbose_name_plural = 'Calificaciones'
    
    def __str__(self):
        return f"Calificación para Viaje {self.ride.id}"

class Review(models.Model):
    rated_user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='received_reviews')
    rater_user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='given_reviews')
    ride = models.ForeignKey(Ride, on_delete=models.SET_NULL, null=True, blank=True)
    
    rating = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    comment = models.TextField(blank=True, null=True)
    
    cleanliness = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)], null=True, blank=True)
    safety = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)], null=True, blank=True)
    communication = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)], null=True, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Reseña'
        verbose_name_plural = 'Reseñas'
    
    def __str__(self):
        return f"{self.rater_user} calificó a {self.rated_user} - {self.rating}⭐"
