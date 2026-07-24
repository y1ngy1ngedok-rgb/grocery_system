from django import forms
from django.forms import inlineformset_factory

from .models import Purchase, PurchaseItem

TEXT_INPUT = 'text-input'


class PurchaseForm(forms.ModelForm):
    class Meta:
        model = Purchase
        fields = ['supplier_name', 'notes']
        widgets = {
            'supplier_name': forms.TextInput(attrs={'class': TEXT_INPUT, 'placeholder': 'Supplier name (optional)'}),
            'notes': forms.Textarea(attrs={'class': TEXT_INPUT, 'rows': 2}),
        }


class PurchaseItemForm(forms.ModelForm):
    class Meta:
        model = PurchaseItem
        fields = ['product', 'quantity', 'unit_cost']
        widgets = {
            'product': forms.Select(attrs={'class': TEXT_INPUT}),
            'quantity': forms.NumberInput(attrs={'class': TEXT_INPUT, 'step': '0.01', 'min': '0.01'}),
            'unit_cost': forms.NumberInput(attrs={'class': TEXT_INPUT, 'step': '0.01', 'min': '0'}),
        }


PurchaseItemFormSet = inlineformset_factory(
    Purchase, PurchaseItem, form=PurchaseItemForm,
    extra=3, can_delete=True, min_num=1, validate_min=True,
)
