from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import User


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = ('username', 'first_name', 'last_name', 'role', 'is_active_employee', 'is_staff')
    list_filter = ('role', 'is_active_employee', 'is_staff')
    fieldsets = UserAdmin.fieldsets + (
        ('Store role & HR info', {'fields': ('role', 'phone_number', 'date_hired', 'is_active_employee')}),
    )
