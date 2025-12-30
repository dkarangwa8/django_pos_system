from django.urls import path
from . import views

app_name = 'inventory'

urlpatterns = [
    path('', views.inventory_dashboard, name='inventory_dashboard'),
    path('movements/', views.stock_movements, name='stock_movements'),
    path('alerts/', views.low_stock_alerts, name='low_stock_alerts'),
]
