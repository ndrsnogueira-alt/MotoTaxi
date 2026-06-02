from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.utils import timezone
import stripe
from django.conf import settings
from .models import Payment, Wallet, WalletTransaction
from .serializers import PaymentSerializer, WalletSerializer, WalletTransactionSerializer

stripe.api_key = settings.STRIPE_SECRET_KEY

class PaymentViewSet(viewsets.ModelViewSet):
    queryset = Payment.objects.all()
    serializer_class = PaymentSerializer
    permission_classes = [IsAuthenticated]
    
    @action(detail=False, methods=['post'])
    def process_payment(self, request):
        """Procesar un pago de un viaje"""
        ride_id = request.data.get('ride_id')
        payment_method = request.data.get('payment_method')
        
        from mototaxi_api.rides.models import Ride
        try:
            ride = Ride.objects.get(id=ride_id, passenger=request.user)
        except Ride.DoesNotExist:
            return Response({'error': 'Viaje no encontrado'}, status=status.HTTP_404_NOT_FOUND)
        
        # Crear pago
        payment = Payment.objects.create(
            ride=ride,
            passenger=request.user,
            driver=ride.driver,
            amount=ride.estimated_fare,
            payment_method=payment_method,
            base_fare=ride.estimated_fare * 0.7,
            distance_fare=ride.estimated_fare * 0.3,
        )
        
        if payment_method == 'card':
            # Procesar con Stripe
            try:
                intent = stripe.PaymentIntent.create(
                    amount=int(float(payment.amount) * 100),
                    currency='pen',
                    metadata={'payment_id': payment.id}
                )
                payment.stripe_payment_intent_id = intent.id
                payment.status = 'pending'
                payment.save()
                
                return Response({
                    'payment': PaymentSerializer(payment).data,
                    'client_secret': intent.client_secret
                })
            except stripe.error.StripeError as e:
                payment.status = 'failed'
                payment.save()
                return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)
        
        elif payment_method == 'wallet':
            # Procesar desde billetera
            try:
                wallet = Wallet.objects.get(user=request.user)
                if wallet.balance >= payment.amount:
                    wallet.balance -= payment.amount
                    wallet.total_spent += payment.amount
                    wallet.save()
                    
                    payment.status = 'completed'
                    payment.completed_at = timezone.now()
                    payment.save()
                    
                    WalletTransaction.objects.create(
                        wallet=wallet,
                        transaction_type='debit',
                        amount=payment.amount,
                        description=f'Pago por viaje #{ride.id}',
                        reference_id=f'payment_{payment.id}'
                    )
                    
                    return Response(PaymentSerializer(payment).data)
                else:
                    return Response({'error': 'Saldo insuficiente'}, status=status.HTTP_400_BAD_REQUEST)
            except Wallet.DoesNotExist:
                return Response({'error': 'Billetera no encontrada'}, status=status.HTTP_404_NOT_FOUND)
        
        else:  # cash
            payment.status = 'completed'
            payment.completed_at = timezone.now()
            payment.save()
        
        return Response(PaymentSerializer(payment).data, status=status.HTTP_201_CREATED)
    
    @action(detail=False, methods=['get'])
    def my_payments(self, request):
        """Obtener mis pagos"""
        payments = Payment.objects.filter(passenger=request.user)
        serializer = PaymentSerializer(payments, many=True)
        return Response(serializer.data)

class WalletViewSet(viewsets.ModelViewSet):
    queryset = Wallet.objects.all()
    serializer_class = WalletSerializer
    permission_classes = [IsAuthenticated]
    
    @action(detail=False, methods=['get'])
    def my_wallet(self, request):
        """Obtener mi billetera"""
        try:
            wallet = Wallet.objects.get(user=request.user)
        except Wallet.DoesNotExist:
            wallet = Wallet.objects.create(user=request.user)
        
        return Response(WalletSerializer(wallet).data)
    
    @action(detail=False, methods=['post'])
    def add_balance(self, request):
        """Agregar saldo a la billetera"""
        amount = request.data.get('amount')
        
        try:
            wallet = Wallet.objects.get(user=request.user)
        except Wallet.DoesNotExist:
            wallet = Wallet.objects.create(user=request.user)
        
        try:
            intent = stripe.PaymentIntent.create(
                amount=int(float(amount) * 100),
                currency='pen',
                metadata={'wallet_id': wallet.id, 'type': 'recharge'}
            )
            
            return Response({
                'client_secret': intent.client_secret,
                'amount': amount
            })
        except stripe.error.StripeError as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=False, methods=['get'])
    def transactions(self, request):
        """Obtener historial de transacciones"""
        try:
            wallet = Wallet.objects.get(user=request.user)
            transactions = wallet.transactions.all()
            serializer = WalletTransactionSerializer(transactions, many=True)
            return Response(serializer.data)
        except Wallet.DoesNotExist:
            return Response({'error': 'Billetera no encontrada'}, status=status.HTTP_404_NOT_FOUND)
