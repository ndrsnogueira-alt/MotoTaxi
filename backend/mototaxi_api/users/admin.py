from django.contrib import admin
from .models import User, Document

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('username', 'email', 'role', 'rating', 'is_active_online', 'created_at')
    list_filter = ('role', 'is_active_online', 'is_driver_verified', 'created_at')
    search_fields = ('username', 'email', 'phone', 'first_name', 'last_name')
    readonly_fields = ('created_at', 'updated_at', 'rating')

@admin.register(Document)
class DocumentAdmin(admin.ModelAdmin):
    list_display = ('user', 'document_type', 'is_verified', 'expiry_date')
    list_filter = ('document_type', 'is_verified')
    search_fields = ('user__username', 'user__email')
