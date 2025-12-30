from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User


class Product(models.Model):
    """Product catalog"""
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    sku = models.CharField(max_length=100, unique=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    cost = models.DecimalField(max_digits=10, decimal_places=2, help_text="Cost price")
    image = models.ImageField(upload_to='products/', blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['name']
    
    def __str__(self):
        return self.name
    
    @property
    def profit_margin(self):
        """Calculate profit margin percentage"""
        if self.cost > 0:
            return round(((self.price - self.cost) / self.cost) * 100, 2)
        return 0


class Sale(models.Model):
    """Sales transactions"""
    PAYMENT_METHODS = [
        ('CASH', 'Cash'),
        ('CARD', 'Card'),
        ('MOBILE', 'Mobile Money'),
        ('CREDIT', 'Credit'),
    ]
    
    STATUS_CHOICES = [
        ('PENDING', 'Pending'),
        ('COMPLETED', 'Completed'),
        ('CANCELLED', 'Cancelled'),
    ]
    
    sale_number = models.CharField(max_length=50, unique=True, editable=False)
    date = models.DateTimeField(default=timezone.now)
    customer = models.ForeignKey('customers.Customer', on_delete=models.SET_NULL, null=True, blank=True)
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    total_amount = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    tax_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    discount_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    payment_method = models.CharField(max_length=10, choices=PAYMENT_METHODS, default='CASH')
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='COMPLETED')
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-date']
    
    def __str__(self):
        return f"Sale {self.sale_number}"
    
    def save(self, *args, **kwargs):
        if not self.sale_number:
            # Generate sale number
            last_sale = Sale.objects.order_by('-id').first()
            if last_sale and last_sale.sale_number:
                last_num = int(last_sale.sale_number.split('-')[1])
                self.sale_number = f"SALE-{last_num + 1:06d}"
            else:
                self.sale_number = "SALE-000001"
        super().save(*args, **kwargs)
    
    def calculate_total(self):
        """Calculate total from sale items"""
        items_total = self.items.aggregate(
            total=models.Sum(models.F('quantity') * models.F('unit_price'))
        )['total'] or 0
        self.total_amount = items_total + self.tax_amount - self.discount_amount
        self.save()


class SaleItem(models.Model):
    """Line items for each sale"""
    sale = models.ForeignKey(Sale, related_name='items', on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.PROTECT)
    quantity = models.DecimalField(max_digits=10, decimal_places=2)
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)
    discount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    subtotal = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    
    def __str__(self):
        return f"{self.product.name} x {self.quantity}"
    
    def save(self, *args, **kwargs):
        # Calculate subtotal
        self.subtotal = (self.quantity * self.unit_price) - self.discount
        super().save(*args, **kwargs)
        # Update sale total
        self.sale.calculate_total()
