import json
from decimal import Decimal

from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.utils import timezone

from finance.models import Expense
from inventory.models import Product
from purchases.models import Purchase
from sales.models import Sale


@login_required
def home(request):
    today = timezone.localdate()
    tz = timezone.get_current_timezone()
    day_start = timezone.datetime.combine(today, timezone.datetime.min.time(), tzinfo=tz)
    day_end = day_start + timezone.timedelta(days=1)

    todays_sales = Sale.objects.filter(sale_date__gte=day_start, sale_date__lt=day_end).prefetch_related('items')
    todays_purchases = Purchase.objects.filter(purchase_date__gte=day_start, purchase_date__lt=day_end).prefetch_related('items')
    todays_expenses = Expense.objects.filter(date_incurred=today)

    today_income = sum((s.total_amount for s in todays_sales), start=Decimal('0'))
    today_purchase_cost = sum((p.total_cost for p in todays_purchases), start=Decimal('0'))
    today_other_expenses = sum((e.amount for e in todays_expenses), start=Decimal('0'))
    today_expenses = today_purchase_cost + today_other_expenses
    today_profit = today_income - today_expenses

    products = Product.objects.filter(is_active=True)
    low_stock_products = [p for p in products if p.is_low_stock]
    total_stock_value = sum((p.stock_value for p in products), start=Decimal('0'))

    # Last 7 days sales trend for the chart
    trend_labels, trend_values = [], []
    for i in range(6, -1, -1):
        day = today - timezone.timedelta(days=i)
        d_start = timezone.datetime.combine(day, timezone.datetime.min.time(), tzinfo=tz)
        d_end = d_start + timezone.timedelta(days=1)
        day_sales = Sale.objects.filter(sale_date__gte=d_start, sale_date__lt=d_end).prefetch_related('items')
        day_total = sum((s.total_amount for s in day_sales), start=Decimal('0'))
        trend_labels.append(day.strftime('%a'))
        trend_values.append(float(day_total))

    context = {
        'today_income': today_income,
        'today_expenses': today_expenses,
        'today_profit': today_profit,
        'todays_sales_count': todays_sales.count(),
        'low_stock_products': low_stock_products,
        'total_products': products.count(),
        'total_stock_value': total_stock_value,
        'trend_labels': json.dumps(trend_labels),
        'trend_values': json.dumps(trend_values),
    }
    return render(request, 'dashboard/dashboard.html', context)
