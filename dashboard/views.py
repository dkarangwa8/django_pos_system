from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.db.models import Sum, Count
from django.utils import timezone
from datetime import timedelta
from .models import DashboardMetric, SalesData


@login_required
def dashboard_view(request):
    """Main dashboard view with metrics and charts"""
    
    # Get or create today's metrics
    today_metric = DashboardMetric.get_or_create_today()
    
    # Update metrics from actual data (to be implemented when sales are added)
    update_dashboard_metrics(today_metric)
    
    # Calculate percentage changes
    revenue_change = today_metric.calculate_revenue_change()
    orders_change = today_metric.calculate_orders_change()
    customers_change = today_metric.calculate_customers_change()
    
    # Get sales data for the chart
    sales_data = SalesData.get_month_data()
    
    context = {
        'total_revenue': today_metric.total_revenue,
        'total_orders': today_metric.total_orders,
        'total_customers': today_metric.total_customers,
        'revenue_change': revenue_change,
        'orders_change': orders_change,
        'customers_change': customers_change,
        'sales_data': sales_data,
    }
    
    return render(request, 'dashboard/index.html', context)


def update_dashboard_metrics(metric):
    """Update dashboard metrics from actual data"""
    from sales.models import Sale
    from customers.models import Customer
    
    today = timezone.now().date()
    
    # Calculate total revenue for today
    today_sales = Sale.objects.filter(date__date=today)
    metric.total_revenue = today_sales.aggregate(
        total=Sum('total_amount')
    )['total'] or 0
    
    # Count total orders for today
    metric.total_orders = today_sales.count()
    
    # Count total unique customers
    metric.total_customers = Customer.objects.count()
    
    metric.save()


@login_required
def sales_chart_data(request):
    """API endpoint for sales chart data"""
    sales_data = SalesData.get_month_data()
    
    data = {
        'labels': [sale.date.strftime('%b %d') for sale in sales_data],
        'values': [float(sale.sales_amount) for sale in sales_data],
    }
    
    return JsonResponse(data)
