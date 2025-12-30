from django.contrib import admin
from .models import Supplier, Purchase


@admin.register(Supplier)
class SupplierAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'phone', 'is_active']
    search_fields = ['name', 'email']


@admin.register(Purchase)
class PurchaseAdmin(admin.ModelAdmin):
    list_display = ['po_number', 'date', 'supplier', 'total_amount', 'status']
    list_filter = ['status', 'date']
    search_fields = ['po_number', 'supplier__name']
    readonly_fields = ['po_number']
    ordering = ['-date']
