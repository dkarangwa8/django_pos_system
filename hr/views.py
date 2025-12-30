from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Employee


@login_required
def employees_list(request):
    """View all employees"""
    employees = Employee.objects.filter(is_active=True)
    context = {'employees': employees}
    return render(request, 'hr/employees_list.html', context)
