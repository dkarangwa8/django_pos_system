from django.urls import path
from . import views

app_name = 'customers'

urlpatterns = [
    path('', views.customers_list, name='customers_list'),
    path('<int:pk>/', views.customer_detail, name='customer_detail'),
]
