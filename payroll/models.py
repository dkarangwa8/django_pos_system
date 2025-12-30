from django.db import models
from hr.models import Employee


class PayrollPeriod(models.Model):
    """Payroll cycles"""
    name = models.CharField(max_length=100)
    start_date = models.DateField()
    end_date = models.DateField()
    is_processed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-start_date']
    
    def __str__(self):
        return self.name


class PayrollEntry(models.Model):
    """Individual payroll records"""
    period = models.ForeignKey(PayrollPeriod, on_delete=models.CASCADE)
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE)
    gross_pay = models.DecimalField(max_digits=10, decimal_places=2)
    deductions = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    net_pay = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ['period', 'employee']
        ordering = ['-period']
    
    def __str__(self):
        return f"{self.employee.full_name} - {self.period.name}"
    
    def save(self, *args, **kwargs):
        self.net_pay = self.gross_pay - self.deductions
        super().save(*args, **kwargs)
