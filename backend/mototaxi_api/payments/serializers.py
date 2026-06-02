from rest_framework import serializers
from .models import Payment, Wallet, WalletTransaction

class PaymentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Payment
        fields = [
            'id', 'ride', 'amount', 'payment_method', 'status', 
            'base_fare', 'distance_fare', 'surge_multiplier', 'commission',
            'created_at', 'completed_at'
        ]
        read_only_fields = ['id', 'created_at', 'completed_at']

class WalletSerializer(serializers.ModelSerializer):
    class Meta:
        model = Wallet
        fields = ['id', 'user', 'balance', 'total_credited', 'total_spent', 'created_at', 'updated_at']
        read_only_fields = ['id', 'balance', 'total_credited', 'total_spent', 'created_at', 'updated_at']

class WalletTransactionSerializer(serializers.ModelSerializer):
    class Meta:
        model = WalletTransaction
        fields = ['id', 'wallet', 'transaction_type', 'amount', 'description', 'reference_id', 'created_at']
        read_only_fields = ['id', 'created_at']
