from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from django.utils import timezone

from accounts.decorators import admin_required

from .models import Attendance


@login_required
def attendance_home(request):
    """Employee-facing check-in / check-out screen and personal history."""
    open_record = Attendance.objects.filter(employee=request.user, check_out__isnull=True).first()
    history = Attendance.objects.filter(employee=request.user)[:30]
    return render(request, 'attendance/attendance.html', {
        'open_record': open_record,
        'history': history,
    })


@login_required
def check_in(request):
    if request.method == 'POST':
        already_open = Attendance.objects.filter(employee=request.user, check_out__isnull=True).exists()
        if already_open:
            messages.warning(request, "You're already checked in.")
        else:
            Attendance.objects.create(employee=request.user, check_in=timezone.now())
            messages.success(request, 'Checked in. Have a great shift!')
    return redirect('attendance:home')


@login_required
def check_out(request):
    if request.method == 'POST':
        record = Attendance.objects.filter(employee=request.user, check_out__isnull=True).first()
        if not record:
            messages.warning(request, "You don't have an open check-in.")
        else:
            record.check_out = timezone.now()
            record.save()
            messages.success(request, f'Checked out. Hours worked: {record.hours_worked}')
    return redirect('attendance:home')


@admin_required
def attendance_report(request):
    """Admin view of everyone's attendance records."""
    records = Attendance.objects.select_related('employee').all()[:200]
    return render(request, 'attendance/attendance_report.html', {'records': records})
