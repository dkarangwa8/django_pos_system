from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Purchase, Supplier


@login_required
def purchases_list(request):
    """View all purchases"""
    purchases = Purchase.objects.all()[:50]
    context = {'purchases': purchases}
    return render(request, 'purchases/purchases_list.html', context)
