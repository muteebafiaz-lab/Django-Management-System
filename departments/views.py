
from django.shortcuts import render, redirect, get_object_or_404
from .models import Department


def department_list(request):
    departments = Department.objects.all()
    return render(request, 'departments/department_list.html', {
        'departments': departments
    })


def department_add(request):
    if request.method == 'POST':
        department_name = request.POST.get('department_name')
        is_active = request.POST.get('is_active') == 'on'

        Department.objects.create(
            department_name=department_name,
            is_active=is_active
        )
        return redirect('department_list')

    return render(request, 'departments/department_form.html')


def department_edit(request, pk):
    department = get_object_or_404(Department, pk=pk)

    if request.method == 'POST':
        department.department_name = request.POST.get('department_name')
        department.is_active = request.POST.get('is_active') == 'on'
        department.save()
        return redirect('department_list')

    return render(request, 'departments/department_form.html', {
        'department': department
    })


def department_delete(request, pk):
    department = get_object_or_404(Department, pk=pk)

    if request.method == 'POST':
        department.delete()
        return redirect('department_list')

    return render(request, 'departments/department_confirm_delete.html', {
        'department': department
    })
