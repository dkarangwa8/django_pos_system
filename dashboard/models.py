from django.db import models
from django.utils import timezone
from datetime import timedelta


class DashboardMetric(models.Model):
    """Store dashboard metrics for historical tracking"""
    date = models.DateField(default=timezone.now)
    total_revenue = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    total_orders = models.IntegerField(default=0)
    total_customers = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['-date']
        unique_together = ['date']
    
    def __str__(self):
        return f"Metrics for {self.date}"
    
    @classmethod
    def get_or_create_today(cls):
        """Get or create today's metrics"""
        today = timezone.now().date()
        metric, created = cls.objects.get_or_create(date=today)
        return metric
    
    @classmethod
    def get_yesterday(cls):
        """Get yesterday's metrics"""
        yesterday = timezone.now().date() - timedelta(days=1)
        try:
            return cls.objects.get(date=yesterday)
        except cls.DoesNotExist:
            return None
    
    def calculate_revenue_change(self):
        """Calculate percentage change in revenue from previous day"""
        yesterday = self.get_yesterday()
        if yesterday and yesterday.total_revenue > 0:
            change = ((self.total_revenue - yesterday.total_revenue) / yesterday.total_revenue) * 100
            return round(change, 1)
        return 0
    
    def calculate_orders_change(self):
        """Calculate percentage change in orders from previous day"""
        yesterday = self.get_yesterday()
        if yesterday and yesterday.total_orders > 0:
            change = ((self.total_orders - yesterday.total_orders) / yesterday.total_orders) * 100
            return round(change, 1)
        return 0
    
    def calculate_customers_change(self):
        """Calculate percentage change in customers from previous day"""
        yesterday = self.get_yesterday()
        if yesterday and yesterday.total_customers > 0:
            change = ((self.total_customers - yesterday.total_customers) / yesterday.total_customers) * 100
            return round(change, 1)
        return 0


class SalesData(models.Model):
    """Time-series data for sales charts"""
    date = models.DateField(default=timezone.now)
    sales_amount = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    orders_count = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['date']
        unique_together = ['date']
    
    def __str__(self):
        return f"Sales on {self.date}: ${self.sales_amount}"
    
    @classmethod
    def get_month_data(cls):
        """Get sales data for current month"""
        today = timezone.now().date()
        first_day = today.replace(day=1)
        return cls.objects.filter(date__gte=first_day, date__lte=today)
