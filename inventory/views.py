from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.db.models import Q, Sum, F
from django.db import models
from .models import Inventory, StockMovement, StockAlert, Warehouse


@login_required
def inventory_dashboard(request):
    """Overview of current stock levels"""
    warehouse_id = request.GET.get('warehouse', '')
    
    inventories = Inventory.objects.select_related('product', 'warehouse')
    
    if warehouse_id:
        inventories = inventories.filter(warehouse_id=warehouse_id)
    
    # Calculate totals
    total_value = sum(
        inv.quantity * inv.product.cost 
        for inv in inventories
    )
    
    low_stock_count = inventories.filter(quantity__lte=models.F('reorder_level')).count()
    out_of_stock_count = inventories.filter(quantity=0).count()
    
    warehouses = Warehouse.objects.filter(is_active=True)
    
    context = {
        'inventories': inventories,
        'total_value': total_value,
        'low_stock_count': low_stock_count,
        'out_of_stock_count': out_of_stock_count,
        'warehouses': warehouses,
        'selected_warehouse': warehouse_id,
    }
    
    return render(request, 'inventory/inventory_dashboard.html', context)


@login_required
def stock_movements(request):
    """View all stock movements (history)"""
    movements = StockMovement.objects.select_related('product', 'warehouse', 'user')
    
    movement_type = request.GET.get('type', '')
    if movement_type:
        movements = movements.filter(movement_type=movement_type)
    
    context = {
        'movements': movements[:100],  # Limit to recent 100
        'movement_type': movement_type,
    }
    
    return render(request, 'inventory/stock_movements.html', context)


@login_required
def low_stock_alerts(request):
    """View products below reorder level"""
    low_stock = Inventory.objects.filter(
        quantity__lte=models.F('reorder_level')
    ).select_related('product', 'warehouse')
    
    context = {
        'low_stock_items': low_stock,
    }
    
    return render(request, 'inventory/low_stock_alerts.html', context)
