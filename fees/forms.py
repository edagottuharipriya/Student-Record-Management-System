from django import forms
from .models import FeeRecord


class FeeForm(forms.ModelForm):
    class Meta:
        model = FeeRecord
        fields = [
            'student',
            'fee_type',
            'academic_year',
            'total_amount',
            'amount_paid',
            'due_date',
        ]
        widgets = {
            'student': forms.Select(attrs={'class': 'form-select'}),
            'fee_type': forms.TextInput(attrs={'class': 'form-control'}),
            'academic_year': forms.TextInput(attrs={'class': 'form-control'}),
            'total_amount': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'amount_paid': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'due_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        }
