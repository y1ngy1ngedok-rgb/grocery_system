from django import forms

from .models import Expense

TEXT_INPUT = 'text-input'


class ExpenseForm(forms.ModelForm):
    class Meta:
        model = Expense
        fields = ['description', 'category', 'amount', 'date_incurred']
        widgets = {
            'description': forms.TextInput(attrs={'class': TEXT_INPUT}),
            'category': forms.Select(attrs={'class': TEXT_INPUT}),
            'amount': forms.NumberInput(attrs={'class': TEXT_INPUT, 'step': '0.01', 'min': '0'}),
            'date_incurred': forms.DateInput(attrs={'class': TEXT_INPUT, 'type': 'date'}),
        }


class ReportFilterForm(forms.Form):
    PERIOD_CHOICES = [('daily', 'Daily'), ('monthly', 'Monthly'), ('yearly', 'Yearly')]
    period = forms.ChoiceField(choices=PERIOD_CHOICES, widget=forms.Select(attrs={'class': TEXT_INPUT}))
    date = forms.DateField(widget=forms.DateInput(attrs={'class': TEXT_INPUT, 'type': 'date'}), required=False)
