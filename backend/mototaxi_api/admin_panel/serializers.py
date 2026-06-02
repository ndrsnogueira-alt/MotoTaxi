from rest_framework import serializers
from .models import AdminLog, SystemStats
from mototaxi_api.users.serializers import UserSerializer

class AdminLogSerializer(serializers.ModelSerializer):
    admin_user_details = UserSerializer(source='admin_user', read_only=True)
    target_user_details = UserSerializer(source='target_user', read_only=True)
    
    class Meta:
        model = AdminLog
        fields = ['id', 'admin_user', 'admin_user_details', 'action', 'target_user', 'target_user_details', 'description', 'created_at']

class SystemStatsSerializer(serializers.ModelSerializer):
    class Meta:
        model = SystemStats
        fields = [
            'id', 'total_users', 'total_passengers', 'total_drivers', 'total_rides',
            'total_revenue', 'average_rating', 'active_rides', 'last_updated'
        ]
