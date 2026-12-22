
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden

from .models import Department


@login_required
def department_list(request):
    departments = Department.objects.all()

    return render(request, 'departments/department_list.html', {
        'departments': departments
    })


@login_required
def department_add(request):
    if not request.user.is_staff:
        return HttpResponseForbidden("You are not authorized to add departments.")

    if request.method == 'POST':
        department_name = request.POST.get('department_name')
        is_active = request.POST.get('is_active') == 'on'

        Department.objects.create(
            department_name=department_name,
            is_active=is_active
        )

        return redirect('department_list')

    return render(request, 'departments/department_form.html')


@login_required
def department_edit(request, pk):
    if not request.user.is_staff:
        return HttpResponseForbidden("You are not authorized to edit departments.")

    department = get_object_or_404(Department, pk=pk)

    if request.method == 'POST':
        department.department_name = request.POST.get('department_name')
        department.is_active = request.POST.get('is_active') == 'on'
        department.save()

        return redirect('department_list')

    return render(request, 'departments/department_form.html', {
        'department': department
    })


@login_required
def department_delete(request, pk):
    if not request.user.is_staff:
        return HttpResponseForbidden("You are not authorized to delete departments.")

    department = get_object_or_404(Department, pk=pk)

    if request.method == 'POST':
        department.delete()
        return redirect('department_list')

    return render(request, 'departments/department_confirm_delete.html', {
        'department': department
    })
