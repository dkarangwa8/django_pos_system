from django.contrib import admin
from .models import PayrollPeriod, PayrollEntry


@admin.register(PayrollPeriod)
class PayrollPeriodAdmin(admin.ModelAdmin):
    list_display = ['name', 'start_date', 'end_date', 'is_processed']
    list_filter = ['is_processed']
    ordering = ['-start_date']


@admin.register(PayrollEntry)
class PayrollEntryAdmin(admin.ModelAdmin):
    list_display = ['employee', 'period', 'gross_pay', 'deductions', 'net_pay']
    list_filter = ['period']
    search_fields = ['employee__first_name', 'employee__last_name']
    readonly_fields = ['net_pay']
    ordering = ['-period']
