from rest_framework import serializers
from .models import Rating, Review
from mototaxi_api.users.serializers import UserSerializer

class RatingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Rating
        fields = [
            'id', 'ride', 'passenger_rating', 'passenger_comment',
            'driver_rating', 'driver_comment', 'created_at'
        ]

class ReviewSerializer(serializers.ModelSerializer):
    rated_user_details = UserSerializer(source='rated_user', read_only=True)
    rater_user_details = UserSerializer(source='rater_user', read_only=True)
    
    class Meta:
        model = Review
        fields = [
            'id', 'rated_user', 'rated_user_details', 'rater_user', 'rater_user_details',
            'rating', 'comment', 'cleanliness', 'safety', 'communication', 'created_at'
        ]
        read_only_fields = ['id', 'created_at']
