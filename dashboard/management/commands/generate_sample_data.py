from django.core.management.base import BaseCommand
from django.utils import timezone
from django.db import models
from datetime import timedelta
import random

from customers.models import Customer
from sales.models import Product, Sale, SaleItem
from inventory.models import Warehouse, Inventory
from dashboard.models import DashboardMetric, SalesData


class Command(BaseCommand):
    help = 'Generate sample data for demonstration'

    def handle(self, *args, **options):
        self.stdout.write('Generating sample data...')

        # Create Warehouse
        warehouse, _ = Warehouse.objects.get_or_create(
            code='MAIN',
            defaults={'name': 'Main Warehouse', 'address': '123 Main St'}
        )
        self.stdout.write('✓ Created warehouse')

        # Create Customers
        customers = []
        customer_names = [
            'John Doe', 'Jane Smith', 'Bob Johnson', 'Alice Williams',
            'Charlie Brown', 'Diana Prince', 'Edward Norton', 'Fiona Green'
        ]
        
        for name in customer_names:
            first, last = name.split()
            customer, _ = Customer.objects.get_or_create(
                name=name,
                defaults={
                    'email': f'{first.lower()}.{last.lower()}@example.com',
                    'phone': f'+250 78{random.randint(1000000, 9999999)}',
                    'city': 'Kigali'
                }
            )
            customers.append(customer)
        
        self.stdout.write(f'✓ Created {len(customers)} customers')

        # Create Products
        products_data = [
            {'name': 'Primus Beer', 'sku': 'BVR-001', 'price': 1500, 'cost': 1000},
            {'name': 'Turbo King', 'sku': 'BVR-002', 'price': 2000, 'cost': 1400},
            {'name': 'Coca Cola', 'sku': 'SOFT-001', 'price': 800, 'cost': 500},
            {'name': 'Fanta Orange', 'sku': 'SOFT-002', 'price': 800, 'cost': 500},
            {'name': 'Amstel Beer', 'sku': 'BVR-003', 'price': 1800, 'cost': 1200},
            {'name': 'Water (500ml)', 'sku': 'SOFT-003', 'price': 500, 'cost': 300},
        ]

        products = []
        for data in products_data:
            product, _ = Product.objects.get_or_create(
                sku=data['sku'],
                defaults=data
            )
            products.append(product)
            
            # Create inventory for each product
            Inventory.objects.get_or_create(
                product=product,
                warehouse=warehouse,
                defaults={
                    'quantity': random.randint(50, 200),
                    'reorder_level': 20,
                    'reorder_quantity': 100
                }
            )
        
        self.stdout.write(f'✓ Created {len(products)} products with inventory')

        # Create Sales for the last 30 days
        today = timezone.now().date()
        sales_count = 0
        
        for days_ago in range(30, -1, -1):
            sale_date = timezone.make_aware(
                timezone.datetime.combine(
                    today - timedelta(days=days_ago),
                    timezone.datetime.min.time()
                )
            )
            
            # Create 2-5 sales per day
            num_sales = random.randint(2, 5)
            
            for _ in range(num_sales):
                sale = Sale.objects.create(
                    date=sale_date,
                    customer=random.choice(customers) if random.random() > 0.3 else None,
                    payment_method=random.choice(['CASH', 'CARD', 'MOBILE']),
                    status='COMPLETED'
                )
                
                # Add 1-4 items to each sale
                num_items = random.randint(1, 4)
                selected_products = random.sample(products, num_items)
                
                for product in selected_products:
                    quantity = random.randint(1, 5)
                    SaleItem.objects.create(
                        sale=sale,
                        product=product,
                        quantity=quantity,
                        unit_price=product.price
                    )
                
                sales_count += 1
            
            # Create sales data for chart
            day_sales = Sale.objects.filter(date__date=sale_date.date())
            total_amount = sum(s.total_amount for s in day_sales)
            
            SalesData.objects.get_or_create(
                date=sale_date.date(),
                defaults={
                    'sales_amount': total_amount,
                    'orders_count': day_sales.count()
                }
            )
        
        self.stdout.write(f'✓ Created {sales_count} sales transactions')

        # Create dashboard metrics for today
        today_metric = DashboardMetric.get_or_create_today()
        self.stdout.write('✓ Created dashboard metrics')

        self.stdout.write(self.style.SUCCESS('Sample data generated successfully!'))
        self.stdout.write(f'\nQuick Stats:')
        self.stdout.write(f'  - Customers: {Customer.objects.count()}')
        self.stdout.write(f'  - Products: {Product.objects.count()}')
        self.stdout.write(f'  - Sales: {Sale.objects.count()}')
        self.stdout.write(f'  - Total Revenue: ${Sale.objects.aggregate(total=models.Sum("total_amount"))["total"] or 0:,.2f}')
