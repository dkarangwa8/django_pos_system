from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Transaction, Account


@login_required
def accounting_dashboard(request):
    """Accounting dashboard"""
    recent_transactions = Transaction.objects.all()[:20]
    accounts = Account.objects.filter(is_active=True)
    
    context = {
        'recent_transactions': recent_transactions,
        'accounts': accounts,
    }
    
    return render(request, 'accounting/dashboard.html', context)
