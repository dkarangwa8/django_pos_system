from django.urls import path
from . import views

app_name = 'dashboard'

urlpatterns = [
    path('', views.dashboard_view, name='index'),
    path('api/sales-chart/', views.sales_chart_data, name='sales_chart_data'),
]
