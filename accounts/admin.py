from django.contrib import admin
from .models import  Staff, Notification

# Register your models here.
@admin.register(Staff)
class StaffAdmin(admin.ModelAdmin):
    list_display = ('username', 'role', 'department')
    list_filter = ('role', 'department', 'last_login')
    search_fields = ('user__username', 'user__first_name', 'user__last_name')

@admin.register(Notification)
class NotificationsAdmin(admin.ModelAdmin):
    list_display = ('recipient', 'created_at')
    list_filter = ('is_read', 'created_at')
    search_fields = ('recipient', 'is_read')