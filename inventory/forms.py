from django import forms

from .models import Category, Product

TEXT_INPUT = 'text-input'


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = [
            'name', 'sku', 'category', 'unit', 'cost_price', 'selling_price',
            'quantity_in_stock', 'reorder_level', 'is_active',
        ]
        widgets = {
            'name': forms.TextInput(attrs={'class': TEXT_INPUT}),
            'sku': forms.TextInput(attrs={'class': TEXT_INPUT}),
            'category': forms.Select(attrs={'class': TEXT_INPUT}),
            'unit': forms.Select(attrs={'class': TEXT_INPUT}),
            'cost_price': forms.NumberInput(attrs={'class': TEXT_INPUT, 'step': '0.01', 'min': '0'}),
            'selling_price': forms.NumberInput(attrs={'class': TEXT_INPUT, 'step': '0.01', 'min': '0'}),
            'quantity_in_stock': forms.NumberInput(attrs={'class': TEXT_INPUT, 'step': '0.01', 'min': '0'}),
            'reorder_level': forms.NumberInput(attrs={'class': TEXT_INPUT, 'step': '0.01', 'min': '0'}),
        }


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name']
        widgets = {'name': forms.TextInput(attrs={'class': TEXT_INPUT})}
