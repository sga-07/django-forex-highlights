# forex_highlights/forms.py
from django import forms

class BuyCurrencyForm(forms.Form):
    base_currency = forms.ChoiceField(choices=[])
    target_currency = forms.ChoiceField(choices=[])
    amount_to_buy = forms.DecimalField(max_digits=10, decimal_places=2)

    def __init__(self, *args, **kwargs):
        available_currencies = kwargs.pop('available_currencies', [])
        super(BuyCurrencyForm, self).__init__(*args, **kwargs)

        # Populate choices for base_currency and target_currency fields
        self.fields['base_currency'].choices = [(currency, currency) for currency in available_currencies]
        self.fields['target_currency'].choices = [(currency, currency) for currency in available_currencies]
