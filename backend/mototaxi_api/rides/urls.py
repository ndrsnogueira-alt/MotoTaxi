from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import RideViewSet, RideTrackingViewSet

router = DefaultRouter()
router.register(r'rides', RideViewSet)
router.register(r'tracking', RideTrackingViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
