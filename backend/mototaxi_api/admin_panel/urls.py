from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import AdminLogViewSet, SystemStatsViewSet

router = DefaultRouter()
router.register(r'logs', AdminLogViewSet)
router.register(r'stats', SystemStatsViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
