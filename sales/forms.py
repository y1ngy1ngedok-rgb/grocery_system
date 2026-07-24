from django import forms
from django.forms import inlineformset_factory

from .models import Sale, SaleItem

TEXT_INPUT = 'text-input'


class SaleForm(forms.ModelForm):
    class Meta:
        model = Sale
        fields = ['customer_name', 'notes']
        widgets = {
            'customer_name': forms.TextInput(attrs={'class': TEXT_INPUT, 'placeholder': 'Customer name (optional)'}),
            'notes': forms.Textarea(attrs={'class': TEXT_INPUT, 'rows': 2}),
        }


class SaleItemForm(forms.ModelForm):
    class Meta:
        model = SaleItem
        fields = ['product', 'quantity', 'unit_price']
        widgets = {
            'product': forms.Select(attrs={'class': TEXT_INPUT}),
            'quantity': forms.NumberInput(attrs={'class': TEXT_INPUT, 'step': '0.01', 'min': '0.01'}),
            'unit_price': forms.NumberInput(attrs={'class': TEXT_INPUT, 'step': '0.01', 'min': '0'}),
        }

    def clean(self):
        cleaned = super().clean()
        product = cleaned.get('product')
        quantity = cleaned.get('quantity')
        if product and quantity and not cleaned.get('DELETE'):
            if quantity > product.quantity_in_stock:
                raise forms.ValidationError(
                    f'Only {product.quantity_in_stock} {product.get_unit_display()} of "{product.name}" left in stock.'
                )
        return cleaned


SaleItemFormSet = inlineformset_factory(
    Sale, SaleItem, form=SaleItemForm,
    extra=3, can_delete=True, min_num=1, validate_min=True,
)
