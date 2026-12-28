from decimal import Decimal

from django import forms

from accounts.forms import _apply_input_styles

from .models import Product


class ProductForm(forms.ModelForm):
    """Form for creating and validating fashion catalog products."""

    class Meta:
        model = Product
        fields = (
            'category',
            'name',
            'sku',
            'brand',
            'short_description',
            'description',
            'base_price',
            'image',
            'is_featured',
            'is_active',
        )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        _apply_input_styles(self.fields)

    def clean_base_price(self):
        price = self.cleaned_data['base_price']
        if price <= Decimal('0'):
            raise forms.ValidationError('Base price must be greater than zero.')
        return price
