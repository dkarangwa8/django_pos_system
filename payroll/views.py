from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import PayrollEntry, PayrollPeriod


@login_required
def payroll_dashboard(request):
    """Payroll dashboard"""
    periods = PayrollPeriod.objects.all()[:12]
    recent_entries = PayrollEntry.objects.all()[:20]
    
    context = {
        'periods': periods,
        'recent_entries': recent_entries,
    }
    
    return render(request, 'payroll/dashboard.html', context)
