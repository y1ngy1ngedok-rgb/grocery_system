from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm

from .models import User

TEXT_INPUT = 'text-input'


class StyledAuthenticationForm(AuthenticationForm):
    username = forms.CharField(widget=forms.TextInput(attrs={'class': TEXT_INPUT, 'autofocus': True}))
    password = forms.CharField(widget=forms.PasswordInput(attrs={'class': TEXT_INPUT}))


class EmployeeCreateForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'phone_number', 'role', 'date_hired']
        widgets = {
            'username': forms.TextInput(attrs={'class': TEXT_INPUT}),
            'first_name': forms.TextInput(attrs={'class': TEXT_INPUT}),
            'last_name': forms.TextInput(attrs={'class': TEXT_INPUT}),
            'email': forms.EmailInput(attrs={'class': TEXT_INPUT}),
            'phone_number': forms.TextInput(attrs={'class': TEXT_INPUT}),
            'role': forms.Select(attrs={'class': TEXT_INPUT}),
            'date_hired': forms.DateInput(attrs={'class': TEXT_INPUT, 'type': 'date'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['password1'].widget.attrs.update({'class': TEXT_INPUT})
        self.fields['password2'].widget.attrs.update({'class': TEXT_INPUT})


class EmployeeUpdateForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'email', 'phone_number', 'role', 'date_hired', 'is_active_employee']
        widgets = {
            'first_name': forms.TextInput(attrs={'class': TEXT_INPUT}),
            'last_name': forms.TextInput(attrs={'class': TEXT_INPUT}),
            'email': forms.EmailInput(attrs={'class': TEXT_INPUT}),
            'phone_number': forms.TextInput(attrs={'class': TEXT_INPUT}),
            'role': forms.Select(attrs={'class': TEXT_INPUT}),
            'date_hired': forms.DateInput(attrs={'class': TEXT_INPUT, 'type': 'date'}),
        }
