from django.contrib import messages
from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import redirect


def admin_required(view_func):
    """Only allow users with role=ADMIN. Employees are redirected with a message."""

    def check(user):
        return user.is_authenticated and user.is_admin

    decorated = login_required(user_passes_test(check, login_url='accounts:login')(view_func))

    def wrapper(request, *args, **kwargs):
        if request.user.is_authenticated and not request.user.is_admin:
            messages.error(request, "You need admin access to view that page.")
            return redirect('dashboard:home')
        return decorated(request, *args, **kwargs)

    return wrapper
