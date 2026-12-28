from django.conf import settings
from django.shortcuts import render

from accounts.models import User
from accounts.permissions import staff_required
from categories.models import Category
from core.models import StoreInquiry
from inventory.models import InventoryRecord
from products.models import Product
from promotions.models import Promotion
from variants.models import ProductVariant


@staff_required
def administration_dashboard_view(request):
    """Staff and Admin hub summarizing system setup, roles, and store entities."""
    folder_checks = [
        {'name': 'templates/', 'exists': (settings.BASE_DIR / 'templates').is_dir()},
        {'name': 'static/', 'exists': (settings.BASE_DIR / 'static').is_dir()},
        {'name': 'media/', 'exists': (settings.BASE_DIR / 'media').is_dir()},
    ]
    role_summary = {
        'customers': User.objects.filter(role=User.Role.CUSTOMER).count(),
        'staff': User.objects.filter(role=User.Role.STAFF).count(),
        'admins': User.objects.filter(role=User.Role.ADMIN).count(),
    }
    stats = {
        'categories': Category.objects.count(),
        'active_categories': Category.objects.filter(is_active=True).count(),
        'products': Product.objects.count(),
        'variants': ProductVariant.objects.count(),
        'inventory_records': InventoryRecord.objects.count(),
        'promotions': Promotion.objects.filter(is_active=True).count(),
        'inquiries': StoreInquiry.objects.count(),
    }
    recent_inquiries = StoreInquiry.objects.all()[:5]

    return render(
        request,
        'administration/dashboard.html',
        {
            'folder_checks': folder_checks,
            'role_summary': role_summary,
            'stats': stats,
            'recent_inquiries': recent_inquiries,
        },
    )


@staff_required
def inquiry_list_view(request):
    """Staff view of customer and visitor inquiries submitted via /contact/."""
    inquiries = StoreInquiry.objects.select_related('user').all()
    return render(request, 'administration/inquiries.html', {'inquiries': inquiries})
