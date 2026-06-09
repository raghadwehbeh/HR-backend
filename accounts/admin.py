from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display  = ['email', 'username', 'role', 'is_active']
    list_filter   = ['role']
    ordering      = ['-created_at']
    fieldsets     = (
        (None,          {'fields': ('email', 'username', 'password')}),
        ('الصلاحيات',   {'fields': ('role', 'is_active', 'is_staff', 'is_superuser')}),
    )
    add_fieldsets = (
        (None, {'fields': ('email', 'username', 'password1', 'password2', 'role')}),
    )
