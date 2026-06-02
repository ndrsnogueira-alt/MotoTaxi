from django.contrib import admin
from .models import AdminLog, SystemStats

@admin.register(AdminLog)
class AdminLogAdmin(admin.ModelAdmin):
    list_display = ('admin_user', 'action', 'target_user', 'created_at')
    list_filter = ('action', 'created_at')
    search_fields = ('admin_user__username', 'target_user__username')
    readonly_fields = ('created_at',)

@admin.register(SystemStats)
class SystemStatsAdmin(admin.ModelAdmin):
    list_display = ('total_users', 'total_rides', 'total_revenue', 'last_updated')
    readonly_fields = ('last_updated',)
