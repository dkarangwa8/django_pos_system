from django.contrib import admin
from .models import DashboardMetric, SalesData


@admin.register(DashboardMetric)
class DashboardMetricAdmin(admin.ModelAdmin):
    list_display = ['date', 'total_revenue', 'total_orders', 'total_customers']
    list_filter = ['date']
    ordering = ['-date']


@admin.register(SalesData)
class SalesDataAdmin(admin.ModelAdmin):
    list_display = ['date', 'sales_amount', 'orders_count']
    list_filter = ['date']
    ordering = ['-date']
