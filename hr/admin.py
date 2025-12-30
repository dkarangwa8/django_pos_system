from django.contrib import admin
from .models import Employee


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ['employee_id', 'full_name', 'position', 'department', 'hire_date', 'salary', 'is_active']
    list_filter = ['department', 'position', 'is_active']
    search_fields = ['employee_id', 'first_name', 'last_name', 'email']
    ordering = ['last_name', 'first_name']
