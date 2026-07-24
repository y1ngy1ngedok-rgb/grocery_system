from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render

from accounts.decorators import admin_required

from .forms import PurchaseForm, PurchaseItemFormSet
from .models import Purchase


@login_required
def purchase_list(request):
    purchases = Purchase.objects.select_related('purchased_by').prefetch_related('items__product').all()
    return render(request, 'purchases/purchase_list.html', {'purchases': purchases})


@login_required
def purchase_create(request):
    """Any logged-in employee can record a stock purchase; it updates inventory automatically."""
    if request.method == 'POST':
        form = PurchaseForm(request.POST)
        formset = PurchaseItemFormSet(request.POST, instance=Purchase())
        if form.is_valid() and formset.is_valid():
            with transaction.atomic():
                purchase = form.save(commit=False)
                purchase.purchased_by = request.user
                purchase.save()
                formset.instance = purchase
                formset.save()
            messages.success(request, 'Purchase recorded and inventory updated.')
            return redirect('purchases:purchase_list')
    else:
        form = PurchaseForm()
        formset = PurchaseItemFormSet(instance=Purchase())
    return render(request, 'purchases/purchase_form.html', {'form': form, 'formset': formset})


@login_required
def purchase_detail(request, pk):
    purchase = get_object_or_404(Purchase.objects.prefetch_related('items__product'), pk=pk)
    return render(request, 'purchases/purchase_detail.html', {'purchase': purchase})


@admin_required
def purchase_delete(request, pk):
    purchase = get_object_or_404(Purchase, pk=pk)
    if request.method == 'POST':
        purchase.delete()
        messages.success(request, 'Purchase deleted and stock reversed.')
        return redirect('purchases:purchase_list')
    return render(request, 'purchases/purchase_confirm_delete.html', {'purchase': purchase})
