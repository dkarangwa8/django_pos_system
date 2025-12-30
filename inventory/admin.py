from django.contrib import admin
from .models import Warehouse, Inventory, StockMovement, StockAlert


@admin.register(Warehouse)
class WarehouseAdmin(admin.ModelAdmin):
    list_display = ['name', 'code', 'is_active']
    search_fields = ['name', 'code']


@admin.register(Inventory)
class InventoryAdmin(admin.ModelAdmin):
    list_display = ['product', 'warehouse', 'quantity', 'reorder_level', 'stock_status', 'last_updated']
    list_filter = ['warehouse', 'last_updated']
    search_fields = ['product__name', 'product__sku']
    ordering = ['product__name']
    
    def stock_status(self, obj):
        return obj.stock_status
    stock_status.short_description = 'Status'


@admin.register(StockMovement)
class StockMovementAdmin(admin.ModelAdmin):
    list_display = ['date', 'product', 'warehouse', 'movement_type', 'quantity', 'reference']
    list_filter = ['movement_type', 'warehouse', 'date']
    search_fields = ['product__name', 'reference']
    ordering = ['-date']


@admin.register(StockAlert)
class StockAlertAdmin(admin.ModelAdmin):
    list_display = ['inventory', 'alert_date', 'is_resolved', 'resolved_date']
    list_filter = ['is_resolved', 'alert_date']
    ordering = ['-alert_date']
