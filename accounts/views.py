from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse_lazy

from .decorators import admin_required
from .forms import EmployeeCreateForm, EmployeeUpdateForm, StyledAuthenticationForm
from .models import User


class StyledLoginView(LoginView):
    template_name = 'registration/login.html'
    authentication_form = StyledAuthenticationForm
    redirect_authenticated_user = True


@login_required
def logout_view(request):
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('accounts:login')


@admin_required
def employee_list(request):
    employees = User.objects.all().order_by('-is_active_employee', 'first_name', 'username')
    return render(request, 'accounts/employee_list.html', {'employees': employees})


@admin_required
def employee_create(request):
    if request.method == 'POST':
        form = EmployeeCreateForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Employee account created.')
            return redirect('accounts:employee_list')
    else:
        form = EmployeeCreateForm()
    return render(request, 'accounts/employee_form.html', {'form': form, 'title': 'Add Employee'})


@admin_required
def employee_update(request, pk):
    employee = get_object_or_404(User, pk=pk)
    if request.method == 'POST':
        form = EmployeeUpdateForm(request.POST, instance=employee)
        if form.is_valid():
            form.save()
            messages.success(request, 'Employee details updated.')
            return redirect('accounts:employee_list')
    else:
        form = EmployeeUpdateForm(instance=employee)
    return render(request, 'accounts/employee_form.html', {'form': form, 'title': f'Edit {employee.username}'})


@admin_required
def employee_delete(request, pk):
    employee = get_object_or_404(User, pk=pk)
    if request.method == 'POST':
        if employee == request.user:
            messages.error(request, "You can't delete your own account.")
        else:
            employee.delete()
            messages.success(request, 'Employee account removed.')
        return redirect('accounts:employee_list')
    return render(request, 'accounts/employee_confirm_delete.html', {'employee': employee})
