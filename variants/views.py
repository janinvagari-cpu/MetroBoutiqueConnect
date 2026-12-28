from django.shortcuts import render

from .models import ProductVariant


def variant_index_view(request):
    """Initial size & color variants matrix overview."""
    variants = ProductVariant.objects.select_related('product', 'product__category').filter(
        is_active=True,
        product__is_active=True,
        product__category__is_active=True,
    )
    return render(request, 'variants/variant_list.html', {'variants': variants})
