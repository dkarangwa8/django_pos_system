from django.db import models
from django.utils import timezone


class Warehouse(models.Model):
    """Multiple warehouse/location support"""
    name = models.CharField(max_length=200)
    code = models.CharField(max_length=50, unique=True)
    address = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.name


class Inventory(models.Model):
    """Current stock levels for each product"""
    product = models.ForeignKey('sales.Product', on_delete=models.CASCADE)
    warehouse = models.ForeignKey(Warehouse, on_delete=models.CASCADE)
    quantity = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    reorder_level = models.DecimalField(max_digits=10, decimal_places=2, default=10)
    reorder_quantity = models.DecimalField(max_digits=10, decimal_places=2, default=50)
    last_updated = models.DateTimeField(auto_now=True)
    
    class Meta:
        unique_together = ['product', 'warehouse']
        verbose_name_plural = 'Inventories'
        ordering = ['product__name']
    
    def __str__(self):
        return f"{self.product.name} - {self.warehouse.name}: {self.quantity}"
    
    @property
    def is_low_stock(self):
        """Check if stock is below reorder level"""
        return self.quantity <= self.reorder_level
    
    @property
    def stock_status(self):
        """Get stock status color code"""
        if self.quantity == 0:
            return 'out'  # Red
        elif self.is_low_stock:
            return 'low'  # Yellow
        else:
            return 'good'  # Green


class StockMovement(models.Model):
    """Track all inventory movements (in/out)"""
    MOVEMENT_TYPES = [
        ('IN', 'Stock In'),
        ('OUT', 'Stock Out'),
        ('ADJUSTMENT', 'Adjustment'),
        ('TRANSFER', 'Transfer'),
        ('RETURN', 'Return'),
    ]
    
    product = models.ForeignKey('sales.Product', on_delete=models.CASCADE)
    warehouse = models.ForeignKey(Warehouse, on_delete=models.CASCADE)
    movement_type = models.CharField(max_length=20, choices=MOVEMENT_TYPES)
    quantity = models.DecimalField(max_digits=10, decimal_places=2)
    date = models.DateTimeField(default=timezone.now)
    reference = models.CharField(max_length=100, blank=True, help_text="Reference number (PO, Sale, etc.)")
    reason = models.TextField(blank=True)
    user = models.ForeignKey('auth.User', on_delete=models.SET_NULL, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-date']
    
    def __str__(self):
        return f"{self.movement_type}: {self.product.name} ({self.quantity})"
    
    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        # Update inventory
        self.update_inventory()
    
    def update_inventory(self):
        """Update inventory quantity based on movement"""
        inventory, created = Inventory.objects.get_or_create(
            product=self.product,
            warehouse=self.warehouse
        )
        
        if self.movement_type in ['IN', 'RETURN']:
            inventory.quantity += self.quantity
        elif self.movement_type in ['OUT', 'TRANSFER']:
            inventory.quantity -= self.quantity
        elif self.movement_type == 'ADJUSTMENT':
            # For adjustments, quantity can be positive or negative
            inventory.quantity = self.quantity
        
        inventory.save()


class StockAlert(models.Model):
    """Low stock alerts and notifications"""
    inventory = models.ForeignKey(Inventory, on_delete=models.CASCADE)
    alert_date = models.DateTimeField(default=timezone.now)
    is_resolved = models.BooleanField(default=False)
    resolved_date = models.DateTimeField(null=True, blank=True)
    notes = models.TextField(blank=True)
    
    class Meta:
        ordering = ['-alert_date']
    
    def __str__(self):
        return f"Alert: {self.inventory.product.name} - {self.inventory.warehouse.name}"
