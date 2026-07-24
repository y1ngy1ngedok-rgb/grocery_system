import csv
from decimal import Decimal

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from accounts.decorators import admin_required
from purchases.models import Purchase
from sales.models import Sale

from .forms import ExpenseForm, ReportFilterForm
from .models import Expense


def _period_bounds(period, ref_date):
    """Return (start_datetime, end_datetime, label) for the given period and reference date."""
    tz = timezone.get_current_timezone()
    if period == 'daily':
        start = timezone.datetime.combine(ref_date, timezone.datetime.min.time(), tzinfo=tz)
        end = start + timezone.timedelta(days=1)
        label = ref_date.strftime('%B %d, %Y')
    elif period == 'monthly':
        start = timezone.datetime(ref_date.year, ref_date.month, 1, tzinfo=tz)
        if ref_date.month == 12:
            end = timezone.datetime(ref_date.year + 1, 1, 1, tzinfo=tz)
        else:
            end = timezone.datetime(ref_date.year, ref_date.month + 1, 1, tzinfo=tz)
        label = ref_date.strftime('%B %Y')
    else:  # yearly
        start = timezone.datetime(ref_date.year, 1, 1, tzinfo=tz)
        end = timezone.datetime(ref_date.year + 1, 1, 1, tzinfo=tz)
        label = str(ref_date.year)
    return start, end, label


def _calculate_summary(period, ref_date):
    start, end, label = _period_bounds(period, ref_date)

    sales_qs = Sale.objects.filter(sale_date__gte=start, sale_date__lt=end).prefetch_related('items')
    purchases_qs = Purchase.objects.filter(purchase_date__gte=start, purchase_date__lt=end).prefetch_related('items')
    expenses_qs = Expense.objects.filter(date_incurred__gte=start.date(), date_incurred__lt=end.date())

    total_income = sum((s.total_amount for s in sales_qs), start=Decimal('0'))
    total_purchase_cost = sum((p.total_cost for p in purchases_qs), start=Decimal('0'))
    total_other_expenses = sum((e.amount for e in expenses_qs), start=Decimal('0'))
    total_expenses = total_purchase_cost + total_other_expenses
    profit = total_income - total_expenses

    return {
        'label': label,
        'total_income': total_income,
        'total_purchase_cost': total_purchase_cost,
        'total_other_expenses': total_other_expenses,
        'total_expenses': total_expenses,
        'profit': profit,
        'sales_count': sales_qs.count() if hasattr(sales_qs, 'count') else len(sales_qs),
        'expenses': expenses_qs,
    }


@admin_required
def report_view(request):
    form = ReportFilterForm(request.GET or {'period': 'daily'})
    period = 'daily'
    ref_date = timezone.localdate()
    if form.is_valid():
        period = form.cleaned_data['period'] or 'daily'
        ref_date = form.cleaned_data['date'] or timezone.localdate()

    summary = _calculate_summary(period, ref_date)
    return render(request, 'finance/report.html', {
        'form': form, 'period': period, 'ref_date': ref_date, **summary,
    })


@admin_required
def report_export_csv(request):
    period = request.GET.get('period', 'daily')
    date_str = request.GET.get('date')
    ref_date = timezone.datetime.strptime(date_str, '%Y-%m-%d').date() if date_str else timezone.localdate()
    summary = _calculate_summary(period, ref_date)

    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = f'attachment; filename="financial_report_{period}_{ref_date}.csv"'
    writer = csv.writer(response)
    writer.writerow(['Financial Report', summary['label']])
    writer.writerow([])
    writer.writerow(['Metric', 'Amount'])
    writer.writerow(['Total Income (Sales)', summary['total_income']])
    writer.writerow(['Stock Purchase Cost', summary['total_purchase_cost']])
    writer.writerow(['Other Operating Expenses', summary['total_other_expenses']])
    writer.writerow(['Total Expenses', summary['total_expenses']])
    writer.writerow(['Net Profit', summary['profit']])
    return response


@login_required
def expense_list(request):
    expenses = Expense.objects.select_related('recorded_by').all()[:100]
    return render(request, 'finance/expense_list.html', {'expenses': expenses})


@login_required
def expense_create(request):
    if request.method == 'POST':
        form = ExpenseForm(request.POST)
        if form.is_valid():
            expense = form.save(commit=False)
            expense.recorded_by = request.user
            expense.save()
            messages.success(request, 'Expense recorded.')
            return redirect('finance:expense_list')
    else:
        form = ExpenseForm()
    return render(request, 'finance/expense_form.html', {'form': form})


@admin_required
def expense_delete(request, pk):
    expense = get_object_or_404(Expense, pk=pk)
    if request.method == 'POST':
        expense.delete()
        messages.success(request, 'Expense deleted.')
        return redirect('finance:expense_list')
    return render(request, 'finance/expense_confirm_delete.html', {'expense': expense})
