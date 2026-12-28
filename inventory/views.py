from django.shortcuts import render

from accounts.permissions import staff_required

from .models import InventoryRecord


@staff_required
def inventory_dashboard_view(request):
    """Staff-only stock level monitor across product variants."""
    records = InventoryRecord.objects.select_related(
        'variant',
        'variant__product',
        'variant__product__category',
    )
    low_stock_count = sum(1 for rec in records if rec.is_low_stock)
    return render(
        request,
        'inventory/inventory_dashboard.html',
        {'records': records, 'low_stock_count': low_stock_count},
    )
