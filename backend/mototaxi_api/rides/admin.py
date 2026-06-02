from django.contrib import admin
from .models import Ride, RideTracking

@admin.register(Ride)
class RideAdmin(admin.ModelAdmin):
    list_display = ('id', 'passenger', 'driver', 'status', 'requested_at', 'completed_at')
    list_filter = ('status', 'requested_at')
    search_fields = ('passenger__username', 'driver__username')
    readonly_fields = ('requested_at', 'accepted_at', 'started_at', 'completed_at')

@admin.register(RideTracking)
class RideTrackingAdmin(admin.ModelAdmin):
    list_display = ('ride', 'latitude', 'longitude', 'timestamp')
    list_filter = ('timestamp',)
