from django import forms
from firstapp.models import Order, OrderDetails


class BasketAddProductForm(forms.Form):
    count = forms.IntegerField(
        min_value=1,
        label="Количество",
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'value': 1,
        })
    )
    reload = forms.BooleanField(
        required=False,
        initial=False,
        label="Перезаписать количество",
        widget=forms.CheckboxInput(attrs={
            'class': 'form-check-input',
        })
    )

class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['delivery_address']

class OrderDetailsForm(forms.ModelForm):
    class Meta:
        model = OrderDetails
        fields = ['product', 'amount', 'order']
        widgets = {
            'product': forms.Select(attrs={'class': 'form-select'}),
            'amount': forms.NumberInput(attrs={'class': 'form-control'}),
            'order': forms.Select(attrs={'class': 'form-select'}),
        }