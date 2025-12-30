from django.urls import path
from . import views

app_name = 'hr'

urlpatterns = [
    path('', views.employees_list, name='employees_list'),
]
