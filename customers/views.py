from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from .models import Customer


@login_required
def customers_list(request):
    """View all customers"""
    query = request.GET.get('q', '')
    
    customers = Customer.objects.filter(is_active=True)
    
    if query:
        customers = customers.filter(
            Q(name__icontains=query) |
            Q(email__icontains=query) |
            Q(phone__icontains=query)
        )
    
    context = {
        'customers': customers,
        'query': query,
    }
    
    return render(request, 'customers/customers_list.html', context)


@login_required
def customer_detail(request, pk):
    """View customer details and purchase history"""
    customer = get_object_or_404(Customer, pk=pk)
    
    # Get customer's sales
    from sales.models import Sale
    sales = Sale.objects.filter(customer=customer).order_by('-date')[:10]
    
    context = {
        'customer': customer,
        'recent_sales': sales,
    }
    
    return render(request, 'customers/customer_detail.html', context)
