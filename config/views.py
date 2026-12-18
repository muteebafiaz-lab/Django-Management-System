
from django.shortcuts import render
from employees.models import Employee
from departments.models import Department


def home(request):
    total_employees = Employee.objects.count()
    total_departments = Department.objects.count()

    return render(request, 'home.html', {
        'total_employees': total_employees,
        'total_departments': total_departments,
    })
