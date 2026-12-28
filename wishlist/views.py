from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from .models import WishlistItem


@login_required
def wishlist_index_view(request):
    """Authenticated user's saved fashion wishlist."""
    items = WishlistItem.objects.filter(user=request.user).select_related('product', 'product__category')
    return render(request, 'wishlist/wishlist_index.html', {'items': items})
