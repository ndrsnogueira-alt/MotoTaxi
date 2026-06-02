from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import PaymentViewSet, WalletViewSet

router = DefaultRouter()
router.register(r'payments', PaymentViewSet)
router.register(r'wallet', WalletViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
