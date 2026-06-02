from rest_framework import serializers
from .models import Ride, RideTracking
from mototaxi_api.users.serializers import UserSerializer

class RideSerializer(serializers.ModelSerializer):
    passenger_details = UserSerializer(source='passenger', read_only=True)
    driver_details = UserSerializer(source='driver', read_only=True)
    
    class Meta:
        model = Ride
        fields = [
            'id', 'passenger', 'driver', 'passenger_details', 'driver_details',
            'pickup_address', 'dropoff_address', 'pickup_latitude', 'pickup_longitude',
            'dropoff_latitude', 'dropoff_longitude', 'status', 'estimated_distance',
            'estimated_time', 'estimated_fare', 'requested_at', 'accepted_at',
            'started_at', 'completed_at', 'special_requests'
        ]
        read_only_fields = ['id', 'requested_at', 'accepted_at', 'started_at', 'completed_at']

class RideTrackingSerializer(serializers.ModelSerializer):
    class Meta:
        model = RideTracking
        fields = ['id', 'ride', 'latitude', 'longitude', 'timestamp']
