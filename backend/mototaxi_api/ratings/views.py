from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import Rating, Review
from .serializers import RatingSerializer, ReviewSerializer
from mototaxi_api.rides.models import Ride

class RatingViewSet(viewsets.ModelViewSet):
    queryset = Rating.objects.all()
    serializer_class = RatingSerializer
    permission_classes = [IsAuthenticated]
    
    @action(detail=False, methods=['post'])
    def rate_driver(self, request):
        """Calificar al conductor"""
        ride_id = request.data.get('ride_id')
        rating = request.data.get('rating')
        comment = request.data.get('comment', '')
        
        try:
            ride = Ride.objects.get(id=ride_id, passenger=request.user)
            rating_obj, created = Rating.objects.get_or_create(ride=ride)
            rating_obj.passenger_rating = rating
            rating_obj.passenger_comment = comment
            rating_obj.save()
            
            # Actualizar rating del conductor
            if ride.driver:
                reviews = Review.objects.filter(rated_user=ride.driver)
                avg_rating = sum([r.rating for r in reviews]) / len(reviews) if reviews else 5
                ride.driver.rating = avg_rating
                ride.driver.save()
            
            return Response(RatingSerializer(rating_obj).data)
        except Ride.DoesNotExist:
            return Response({'error': 'Viaje no encontrado'}, status=status.HTTP_404_NOT_FOUND)
    
    @action(detail=False, methods=['post'])
    def rate_passenger(self, request):
        """Calificar al pasajero"""
        ride_id = request.data.get('ride_id')
        rating = request.data.get('rating')
        comment = request.data.get('comment', '')
        
        try:
            ride = Ride.objects.get(id=ride_id, driver=request.user)
            rating_obj, created = Rating.objects.get_or_create(ride=ride)
            rating_obj.driver_rating = rating
            rating_obj.driver_comment = comment
            rating_obj.save()
            
            # Actualizar rating del pasajero
            reviews = Review.objects.filter(rated_user=ride.passenger)
            avg_rating = sum([r.rating for r in reviews]) / len(reviews) if reviews else 5
            ride.passenger.rating = avg_rating
            ride.passenger.save()
            
            return Response(RatingSerializer(rating_obj).data)
        except Ride.DoesNotExist:
            return Response({'error': 'Viaje no encontrado'}, status=status.HTTP_404_NOT_FOUND)

class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    permission_classes = [IsAuthenticated]
    
    @action(detail=False, methods=['post'])
    def create_review(self, request):
        """Crear una reseña"""
        serializer = ReviewSerializer(data=request.data)
        if serializer.is_valid():
            review = serializer.save(rater_user=request.user)
            return Response(ReviewSerializer(review).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=False, methods=['get'])
    def my_reviews(self, request):
        """Obtener mis reseñas recibidas"""
        reviews = Review.objects.filter(rated_user=request.user)
        serializer = ReviewSerializer(reviews, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def given_reviews(self, request):
        """Obtener reseñas que he dado"""
        reviews = Review.objects.filter(rater_user=request.user)
        serializer = ReviewSerializer(reviews, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['get'])
    def user_reviews(self, request, pk=None):
        """Obtener reseñas de un usuario"""
        from mototaxi_api.users.models import User
        try:
            user = User.objects.get(id=pk)
            reviews = Review.objects.filter(rated_user=user)
            serializer = ReviewSerializer(reviews, many=True)
            return Response(serializer.data)
        except User.DoesNotExist:
            return Response({'error': 'Usuario no encontrado'}, status=status.HTTP_404_NOT_FOUND)
