from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/users/', include('mototaxi_api.users.urls')),
    path('api/rides/', include('mototaxi_api.rides.urls')),
    path('api/payments/', include('mototaxi_api.payments.urls')),
    path('api/ratings/', include('mototaxi_api.ratings.urls')),
    path('api/admin/', include('mototaxi_api.admin_panel.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
