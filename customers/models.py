from django.db import models


class Customer(models.Model):
    """Customer information"""
    name = models.CharField(max_length=200)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=20, blank=True)
    address = models.TextField(blank=True)
    city = models.CharField(max_length=100, blank=True)
    country = models.CharField(max_length=100, blank=True)
    total_purchases = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    loyalty_points = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['name']
    
    def __str__(self):
        return self.name
    
    def update_total_purchases(self):
        """Update total purchases from sales"""
        from sales.models import Sale
        total = Sale.objects.filter(
            customer=self, 
            status='COMPLETED'
        ).aggregate(total=models.Sum('total_amount'))['total'] or 0
        self.total_purchases = total
        self.save()
