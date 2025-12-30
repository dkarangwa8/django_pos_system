from django.contrib import admin
from .models import Product, Sale, SaleItem


class SaleItemInline(admin.TabularInline):
    model = SaleItem
    extra = 1
    fields = ['product', 'quantity', 'unit_price', 'discount', 'subtotal']
    readonly_fields = ['subtotal']


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'sku', 'price', 'cost', 'profit_margin', 'is_active']
    list_filter = ['is_active', 'created_at']
    search_fields = ['name', 'sku']
    ordering = ['name']


@admin.register(Sale)
class SaleAdmin(admin.ModelAdmin):
    list_display = ['sale_number', 'date', 'customer', 'total_amount', 'payment_method', 'status']
    list_filter = ['status', 'payment_method', 'date']
    search_fields = ['sale_number', 'customer__name']
    readonly_fields = ['sale_number', 'created_at', 'updated_at']
    inlines = [SaleItemInline]
    ordering = ['-date']
