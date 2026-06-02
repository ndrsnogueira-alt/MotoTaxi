from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.utils import timezone
from .models import Ride, RideTracking
from .serializers import RideSerializer, RideTrackingSerializer

class RideViewSet(viewsets.ModelViewSet):
    queryset = Ride.objects.all()
    serializer_class = RideSerializer
    permission_classes = [IsAuthenticated]
    
    @action(detail=False, methods=['post'])
    def request_ride(self, request):
        """Solicitar un nuevo viaje"""
        serializer = RideSerializer(data=request.data)
        if serializer.is_valid():
            ride = serializer.save(passenger=request.user)
            return Response(RideSerializer(ride).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=True, methods=['post'])
    def accept_ride(self, request, pk=None):
        """Aceptar un viaje (solo para conductores)"""
        ride = self.get_object()
        if ride.driver is not None:
            return Response({'error': 'El viaje ya fue aceptado'}, status=status.HTTP_400_BAD_REQUEST)
        
        ride.driver = request.user
        ride.accepted_at = timezone.now()
        ride.status = 'accepted'
        ride.save()
        
        return Response(RideSerializer(ride).data)
    
    @action(detail=True, methods=['post'])
    def start_ride(self, request, pk=None):
        """Iniciar un viaje"""
        ride = self.get_object()
        if ride.driver != request.user:
            return Response({'error': 'No autorizado'}, status=status.HTTP_403_FORBIDDEN)
        
        ride.status = 'ongoing'
        ride.started_at = timezone.now()
        ride.save()
        
        return Response(RideSerializer(ride).data)
    
    @action(detail=True, methods=['post'])
    def complete_ride(self, request, pk=None):
        """Completar un viaje"""
        ride = self.get_object()
        if ride.driver != request.user:
            return Response({'error': 'No autorizado'}, status=status.HTTP_403_FORBIDDEN)
        
        ride.status = 'completed'
        ride.completed_at = timezone.now()
        ride.save()
        
        return Response(RideSerializer(ride).data)
    
    @action(detail=True, methods=['post'])
    def cancel_ride(self, request, pk=None):
        """Cancelar un viaje"""
        ride = self.get_object()
        reason = request.data.get('reason', 'Sin especificar')
        
        ride.status = 'cancelled'
        ride.cancellation_reason = reason
        ride.save()
        
        return Response(RideSerializer(ride).data)
    
    @action(detail=False, methods=['get'])
    def my_rides(self, request):
        """Obtener mis viajes"""
        if request.user.role == 'driver':
            rides = Ride.objects.filter(driver=request.user)
        else:
            rides = Ride.objects.filter(passenger=request.user)
        
        serializer = RideSerializer(rides, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def available_rides(self, request):
        """Obtener viajes disponibles para conductores"""
        rides = Ride.objects.filter(status='pending')
        serializer = RideSerializer(rides, many=True)
        return Response(serializer.data)

class RideTrackingViewSet(viewsets.ModelViewSet):
    queryset = RideTracking.objects.all()
    serializer_class = RideTrackingSerializer
    permission_classes = [IsAuthenticated]
    
    @action(detail=False, methods=['post'])
    def track_location(self, request):
        """Guardar ubicación durante un viaje"""
        ride_id = request.data.get('ride_id')
        latitude = request.data.get('latitude')
        longitude = request.data.get('longitude')
        
        try:
            ride = Ride.objects.get(id=ride_id, driver=request.user)
            tracking = RideTracking.objects.create(
                ride=ride,
                latitude=latitude,
                longitude=longitude
            )
            return Response(RideTrackingSerializer(tracking).data, status=status.HTTP_201_CREATED)
        except Ride.DoesNotExist:
            return Response({'error': 'Viaje no encontrado'}, status=status.HTTP_404_NOT_FOUND)
