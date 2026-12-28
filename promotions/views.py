from django.shortcuts import render

from .models import Promotion


def promotion_list_view(request):
    """Public seasonal promotions and voucher overview page."""
    promotions = Promotion.objects.filter(is_active=True)
    return render(request, 'promotions/promotion_list.html', {'promotions': promotions})
