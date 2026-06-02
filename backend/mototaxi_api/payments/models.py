from django.db import models
from mototaxi_api.users.models import User
from mototaxi_api.rides.models import Ride

class Payment(models.Model):
    PAYMENT_METHOD_CHOICES = [
        ('cash', 'Efectivo'),
        ('card', 'Tarjeta'),
        ('wallet', 'Billetera Digital'),
    ]
    
    STATUS_CHOICES = [
        ('pending', 'Pendiente'),
        ('completed', 'Completado'),
        ('failed', 'Fallido'),
        ('refunded', 'Reembolsado'),
    ]
    
    ride = models.OneToOneField(Ride, on_delete=models.CASCADE, related_name='payment')
    passenger = models.ForeignKey(User, on_delete=models.CASCADE, related_name='payments_made')
    driver = models.ForeignKey(User, on_delete=models.CASCADE, related_name='payments_received')
    
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_method = models.CharField(max_length=20, choices=PAYMENT_METHOD_CHOICES)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    
    # Desglose del pago
    base_fare = models.DecimalField(max_digits=10, decimal_places=2)
    distance_fare = models.DecimalField(max_digits=10, decimal_places=2)
    surge_multiplier = models.FloatField(default=1.0)
    commission = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    
    # Para pagos con Stripe
    stripe_payment_intent_id = models.CharField(max_length=255, blank=True, null=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Pago'
        verbose_name_plural = 'Pagos'
    
    def __str__(self):
        return f"Pago {self.id} - {self.amount} - {self.get_status_display()}"

class Wallet(models.Model):
    """Billetera digital para saldo del usuario"""
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='wallet')
    balance = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    total_credited = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    total_spent = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Billetera'
        verbose_name_plural = 'Billeteras'
    
    def __str__(self):
        return f"Billetera {self.user} - Saldo: ${self.balance}"

class WalletTransaction(models.Model):
    TRANSACTION_TYPE = [
        ('credit', 'Crédito'),
        ('debit', 'Débito'),
    ]
    
    wallet = models.ForeignKey(Wallet, on_delete=models.CASCADE, related_name='transactions')
    transaction_type = models.CharField(max_length=20, choices=TRANSACTION_TYPE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.CharField(max_length=255)
    reference_id = models.CharField(max_length=255, blank=True, null=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Transacción de Billetera'
        verbose_name_plural = 'Transacciones de Billetera'
    
    def __str__(self):
        return f"{self.wallet.user} - {self.get_transaction_type_display()} ${self.amount}"
