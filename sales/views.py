from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import Sale, SaleItem, Product


@login_required
def sales_list(request):
    """View all sales"""
    query = request.GET.get('q', '')
    status_filter = request.GET.get('status', '')
    
    sales = Sale.objects.all()
    
    if query:
        sales = sales.filter(
            Q(sale_number__icontains=query) |
            Q(customer__name__icontains=query)
        )
    
    if status_filter:
        sales = sales.filter(status=status_filter)
    
    context = {
        'sales': sales,
        'query': query,
        'status_filter': status_filter,
    }
    
    return render(request, 'sales/sales_list.html', context)


@login_required
def sale_detail(request, pk):
    """View sale details"""
    sale = get_object_or_404(Sale, pk=pk)
    
    context = {
        'sale': sale,
    }
    
    return render(request, 'sales/sale_detail.html', context)


@login_required
def products_list(request):
    """View all products"""
    query = request.GET.get('q', '')
    
    products = Product.objects.filter(is_active=True)
    
    if query:
        products = products.filter(
            Q(name__icontains=query) |
            Q(sku__icontains=query)
        )
    
    context = {
        'products': products,
        'query': query,
    }
    
    return render(request, 'sales/products_list.html', context)
