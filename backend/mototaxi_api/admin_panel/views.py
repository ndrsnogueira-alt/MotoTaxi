from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from django.db.models import Q, Sum, Avg
from .models import AdminLog, SystemStats
from .serializers import AdminLogSerializer, SystemStatsSerializer
from mototaxi_api.users.models import User, Document
from mototaxi_api.rides.models import Ride
from mototaxi_api.payments.models import Payment

class AdminLogViewSet(viewsets.ModelViewSet):
    queryset = AdminLog.objects.all()
    serializer_class = AdminLogSerializer
    permission_classes = [IsAuthenticated, IsAdminUser]

class SystemStatsViewSet(viewsets.ModelViewSet):
    queryset = SystemStats.objects.all()
    serializer_class = SystemStatsSerializer
    permission_classes = [IsAuthenticated, IsAdminUser]
    
    @action(detail=False, methods=['get'])
    def dashboard(self, request):
        """Obtener estadísticas del dashboard"""
        stats, created = SystemStats.objects.get_or_create(id=1)
        
        stats.total_users = User.objects.count()
        stats.total_passengers = User.objects.filter(role='passenger').count()
        stats.total_drivers = User.objects.filter(role='driver').count()
        stats.total_rides = Ride.objects.count()
        stats.active_rides = Ride.objects.filter(status__in=['pending', 'accepted', 'ongoing']).count()
        
        total_revenue = Payment.objects.filter(status='completed').aggregate(Sum('amount'))['amount__sum'] or 0
        stats.total_revenue = total_revenue
        
        avg_rating = User.objects.filter(role='driver').aggregate(Avg('rating'))['rating__avg'] or 0
        stats.average_rating = avg_rating
        
        stats.save()
        
        return Response(SystemStatsSerializer(stats).data)
    
    @action(detail=False, methods=['get'])
    def pending_verifications(self, request):
        """Obtener documentos pendientes de verificación"""
        pending_docs = Document.objects.filter(is_verified=False)
        from mototaxi_api.users.serializers import DocumentSerializer
        serializer = DocumentSerializer(pending_docs, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['post'])
    def verify_document(self, request):
        """Verificar un documento"""
        doc_id = request.data.get('document_id')
        try:
            doc = Document.objects.get(id=doc_id)
            doc.is_verified = True
            doc.save()
            
            AdminLog.objects.create(
                admin_user=request.user,
                action='verify_document',
                target_user=doc.user,
                description=f'Documento verificado: {doc.get_document_type_display()}'
            )
            
            return Response({'status': 'Documento verificado'})
        except Document.DoesNotExist:
            return Response({'error': 'Documento no encontrado'}, status=status.HTTP_404_NOT_FOUND)
    
    @action(detail=False, methods=['post'])
    def block_user(self, request):
        """Bloquear un usuario"""
        user_id = request.data.get('user_id')
        reason = request.data.get('reason', 'Sin especificar')
        
        try:
            user = User.objects.get(id=user_id)
            user.is_blocked = True
            user.save()
            
            AdminLog.objects.create(
                admin_user=request.user,
                action='block_user',
                target_user=user,
                description=f'Usuario bloqueado. Razón: {reason}'
            )
            
            return Response({'status': f'Usuario {user.username} bloqueado'})
        except User.DoesNotExist:
            return Response({'error': 'Usuario no encontrado'}, status=status.HTTP_404_NOT_FOUND)
    
    @action(detail=False, methods=['post'])
    def unblock_user(self, request):
        """Desbloquear un usuario"""
        user_id = request.data.get('user_id')
        
        try:
            user = User.objects.get(id=user_id)
            user.is_blocked = False
            user.save()
            
            AdminLog.objects.create(
                admin_user=request.user,
                action='unblock_user',
                target_user=user,
                description='Usuario desbloqueado'
            )
            
            return Response({'status': f'Usuario {user.username} desbloqueado'})
        except User.DoesNotExist:
            return Response({'error': 'Usuario no encontrado'}, status=status.HTTP_404_NOT_FOUND)
