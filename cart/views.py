from decimal import Decimal

from django.shortcuts import render

from .models import CartItem


def cart_index_view(request):
    """Shopping bag page showing items for the active user or session."""
    if request.user.is_authenticated:
        items = CartItem.objects.filter(user=request.user).select_related(
            'variant',
            'variant__product',
        )
    elif request.session.session_key:
        items = CartItem.objects.filter(session_key=request.session.session_key).select_related(
            'variant',
            'variant__product',
        )
    else:
        items = CartItem.objects.none()

    subtotal = sum((item.line_total for item in items), Decimal('0.00'))
    return render(request, 'cart/cart_index.html', {'items': items, 'subtotal': subtotal})
