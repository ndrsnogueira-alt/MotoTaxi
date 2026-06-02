from rest_framework import serializers
from .models import User, Document

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = [
            'id', 'username', 'email', 'first_name', 'last_name', 'phone', 
            'role', 'profile_image', 'rating', 'total_rides', 'is_active_online',
            'latitude', 'longitude', 'vehicle_type', 'vehicle_plate', 'license_number',
            'is_driver_verified'
        ]
        read_only_fields = ['id', 'rating', 'total_rides']

class UserDetailSerializer(UserSerializer):
    documents = serializers.SerializerMethodField()
    
    class Meta(UserSerializer.Meta):
        fields = UserSerializer.Meta.fields + ['documents', 'date_of_birth', 'is_blocked', 'created_at']
    
    def get_documents(self, obj):
        documents = obj.documents.all()
        return DocumentSerializer(documents, many=True).data

class DocumentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Document
        fields = ['id', 'document_type', 'document_image', 'is_verified', 'expiry_date']
