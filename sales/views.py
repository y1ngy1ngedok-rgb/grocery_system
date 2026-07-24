from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render

from accounts.decorators import admin_required

from .forms import SaleForm, SaleItemFormSet
from .models import Sale


@login_required
def sale_list(request):
    sales = Sale.objects.select_related('sold_by').prefetch_related('items__product').all()
    return render(request, 'sales/sale_list.html', {'sales': sales})


@login_required
def sale_create(request):
    """Any logged-in employee can record a sale; it deducts inventory automatically."""
    if request.method == 'POST':
        form = SaleForm(request.POST)
        formset = SaleItemFormSet(request.POST, instance=Sale())
        if form.is_valid() and formset.is_valid():
            with transaction.atomic():
                sale = form.save(commit=False)
                sale.sold_by = request.user
                sale.save()
                formset.instance = sale
                formset.save()
            messages.success(request, 'Sale recorded and inventory updated.')
            return redirect('sales:sale_list')
    else:
        form = SaleForm()
        formset = SaleItemFormSet(instance=Sale())
    return render(request, 'sales/sale_form.html', {'form': form, 'formset': formset})


@login_required
def sale_detail(request, pk):
    sale = get_object_or_404(Sale.objects.prefetch_related('items__product'), pk=pk)
    return render(request, 'sales/sale_detail.html', {'sale': sale})


@admin_required
def sale_delete(request, pk):
    sale = get_object_or_404(Sale, pk=pk)
    if request.method == 'POST':
        sale.delete()
        messages.success(request, 'Sale voided and stock restored.')
        return redirect('sales:sale_list')
    return render(request, 'sales/sale_confirm_delete.html', {'sale': sale})
