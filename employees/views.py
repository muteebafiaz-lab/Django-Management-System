
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden

from .models import Employee
from departments.models import Department


@login_required
def employee_list(request):
    employees = Employee.objects.select_related('department').all()

    return render(request, 'employees/employee_list.html', {
        'employees': employees
    })


@login_required
def employee_add(request):
    if not request.user.is_staff:
        return HttpResponseForbidden("You are not authorized to add employees.")

    if request.method == 'POST':
        Employee.objects.create(
            employee_name=request.POST.get('employee_name'),
            email=request.POST.get('email'),
            phone=request.POST.get('phone'),
            salary=request.POST.get('salary'),
            department_id=request.POST.get('department') or None
        )
        return redirect('employee_list')

    departments = Department.objects.filter(is_active=True)

    return render(request, 'employees/employee_form.html', {
        'departments': departments
    })


@login_required
def employee_edit(request, pk):
    if not request.user.is_staff:
        return HttpResponseForbidden("You are not authorized to edit employees.")

    employee = get_object_or_404(Employee, pk=pk)

    if request.method == 'POST':
        employee.employee_name = request.POST.get('employee_name')
        employee.email = request.POST.get('email')
        employee.phone = request.POST.get('phone')
        employee.salary = request.POST.get('salary')
        employee.department_id = request.POST.get('department') or None
        employee.save()

        return redirect('employee_list')

    departments = Department.objects.filter(is_active=True)

    return render(request, 'employees/employee_form.html', {
        'employee': employee,
        'departments': departments
    })


@login_required
def employee_delete(request, pk):
    if not request.user.is_staff:
        return HttpResponseForbidden("You are not authorized to delete employees.")

    employee = get_object_or_404(Employee, pk=pk)

    if request.method == 'POST':
        employee.delete()
        return redirect('employee_list')

    return render(request, 'employees/employee_confirm_delete.html', {
        'employee': employee
    })
