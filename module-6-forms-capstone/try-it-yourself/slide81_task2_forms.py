# file: wallet/forms.py
class SendMoneyForm(forms.ModelForm):
    # … Meta and __init__ stay the same …

    def clean_amount(self):
        amount = self.cleaned_data["amount"]
        if amount <= 0:
            raise forms.ValidationError("Amount must be more than ₱0.")
        if amount > 5000:
            raise forms.ValidationError(
                "You can send at most ₱5,000 at a time.")
        return amount
