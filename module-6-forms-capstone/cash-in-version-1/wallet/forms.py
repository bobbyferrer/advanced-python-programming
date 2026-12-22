# wallet/forms.py
from django import forms

from .models import Transaction


class CashInForm(forms.ModelForm):
    class Meta:
        model = Transaction
        fields = ["amount", "note"]
        labels = {"note": "Source (optional)"}

