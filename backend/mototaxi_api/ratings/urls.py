from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import RatingViewSet, ReviewViewSet

router = DefaultRouter()
router.register(r'ratings', RatingViewSet)
router.register(r'reviews', ReviewViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
