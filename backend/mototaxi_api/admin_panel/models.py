from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class AdminLog(models.Model):
    ACTION_CHOICES = [
        ('verify_user', 'Verificar Usuario'),
        ('block_user', 'Bloquear Usuario'),
        ('unblock_user', 'Desbloquear Usuario'),
        ('verify_document', 'Verificar Documento'),
        ('reject_document', 'Rechazar Documento'),
        ('approve_ride', 'Aprobar Viaje'),
        ('cancel_ride', 'Cancelar Viaje'),
    ]
    
    admin_user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='admin_logs')
    action = models.CharField(max_length=50, choices=ACTION_CHOICES)
    target_user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='admin_actions')
    description = models.TextField()
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Log de Administrador'
        verbose_name_plural = 'Logs de Administrador'
    
    def __str__(self):
        return f"{self.admin_user} - {self.get_action_display()} - {self.created_at}"

class SystemStats(models.Model):
    total_users = models.IntegerField(default=0)
    total_passengers = models.IntegerField(default=0)
    total_drivers = models.IntegerField(default=0)
    total_rides = models.IntegerField(default=0)
    total_revenue = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    average_rating = models.FloatField(default=0)
    
    active_rides = models.IntegerField(default=0)
    
    last_updated = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Estadísticas del Sistema'
        verbose_name_plural = 'Estadísticas del Sistema'
    
    def __str__(self):
        return f"Estadísticas - {self.last_updated}"
