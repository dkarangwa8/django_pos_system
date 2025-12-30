from django.db import models
from django.utils import timezone


class Supplier(models.Model):
    """Supplier management"""
    name = models.CharField(max_length=200)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=20, blank=True)
    address = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.name


class Purchase(models.Model):
    """Purchase orders"""
    STATUS_CHOICES = [
        ('PENDING', 'Pending'),
        ('APPROVED', 'Approved'),
        ('RECEIVED', 'Received'),
        ('CANCELLED', 'Cancelled'),
    ]
    
    po_number = models.CharField(max_length=50, unique=True, editable=False)
    date = models.DateTimeField(default=timezone.now)
    supplier = models.ForeignKey(Supplier, on_delete=models.PROTECT)
    total_amount = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PENDING')
    delivery_date = models.DateField(null=True, blank=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-date']
    
    def __str__(self):
        return f"PO {self.po_number}"
    
    def save(self, *args, **kwargs):
        if not self.po_number:
            last_po = Purchase.objects.order_by('-id').first()
            if last_po and last_po.po_number:
                last_num = int(last_po.po_number.split('-')[1])
                self.po_number = f"PO-{last_num + 1:06d}"
            else:
                self.po_number = "PO-000001"
        super().save(*args, **kwargs)
