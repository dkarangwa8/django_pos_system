from django.urls import path
from . import views

app_name = 'sales'

urlpatterns = [
    path('', views.sales_list, name='sales_list'),
    path('<int:pk>/', views.sale_detail, name='sale_detail'),
    path('products/', views.products_list, name='products_list'),
]
