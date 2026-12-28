from django.apps import apps
from django.conf import settings
from django.contrib import messages
from django.db import connection
from django.http import JsonResponse
from django.shortcuts import redirect, render

from categories.models import Category
from products.models import Product
from promotions.models import Promotion

from .context_processors import PROJECT_ABSTRACT, STORE_MODULES
from .forms import StoreInquiryForm
from .storefront_data import STORE_INFO, WEEK2_CATEGORIES, WEEK2_CATEGORY_MAP


def home_view(request):
    """Storefront landing page showcasing fashion categories, featured arrivals, and offers."""
    categories = Category.objects.filter(is_active=True)[:6]
    featured_products = Product.objects.select_related('category').filter(
        is_active=True,
        is_featured=True,
        category__is_active=True,
    )[:5]
    if not featured_products:
        featured_products = Product.objects.select_related('category').filter(
            is_active=True,
            category__is_active=True,
        )[:5]
    active_promotions = Promotion.objects.filter(is_active=True)[:2]

    return render(
        request,
        'core/home.html',
        {
            'categories': categories,
            'featured_products': featured_products,
            'active_promotions': active_promotions,
        },
    )


def about_view(request):
    """Store introduction, curation philosophy, and 11-app architecture overview."""
    return render(
        request,
        'core/about.html',
        {
            'project_abstract': PROJECT_ABSTRACT,
            'store_info': STORE_INFO,
            'week2_categories': WEEK2_CATEGORIES,
        },
    )


def store_info_view(request):
    """Public flagship showroom details, opening hours, services, and directory."""
    active_categories = Category.objects.filter(is_active=True)
    return render(
        request,
        'core/store_info.html',
        {
            'store_info': STORE_INFO,
            'active_categories': active_categories,
        },
    )


def _render_category_showcase(request, category_slug: str, template_name: str):
    """Shared helper powering dedicated public fashion category showcase views."""
    meta = WEEK2_CATEGORY_MAP[category_slug]
    category = Category.objects.filter(slug=category_slug).first()

    if category is not None and category.is_active:
        products = (
            category.products.filter(is_active=True)
            .select_related('category')
            .prefetch_related('variants')
            .order_by('-is_featured', 'name')
        )
        category_active = True
    elif category is not None and not category.is_active:
        products = Product.objects.none()
        category_active = False
    else:
        products = Product.objects.none()
        category_active = True

    sibling_categories = [item for item in WEEK2_CATEGORIES if item['slug'] != category_slug]

    return render(
        request,
        template_name,
        {
            'category': category,
            'category_meta': meta,
            'category_active': category_active,
            'products': products,
            'sibling_categories': sibling_categories,
        },
    )


def costumes_view(request):
    """Public storefront page for the Costumes fashion category."""
    return _render_category_showcase(request, 'costumes', 'core/categories/costumes.html')


def wigs_view(request):
    """Public storefront page for the Wigs fashion category."""
    return _render_category_showcase(request, 'wigs', 'core/categories/wigs.html')


def lingerie_view(request):
    """Public storefront page for the Lingerie fashion category."""
    return _render_category_showcase(request, 'lingerie', 'core/categories/lingerie.html')


def accessories_view(request):
    """Public storefront page for the Accessories fashion category."""
    return _render_category_showcase(request, 'accessories', 'core/categories/accessories.html')


def shoes_view(request):
    """Public storefront page for the Shoes fashion category."""
    return _render_category_showcase(request, 'shoes', 'core/categories/shoes.html')


def contact_view(request):
    """Store contact page backed by StoreInquiryForm and SQLite persistence."""
    initial = {}
    if request.user.is_authenticated:
        initial = {
            'name': request.user.get_full_name() or request.user.username,
            'email': request.user.email,
        }

    if request.method == 'POST':
        form = StoreInquiryForm(request.POST)
        if form.is_valid():
            inquiry = form.save(commit=False)
            if request.user.is_authenticated:
                inquiry.user = request.user
            inquiry.save()
            messages.success(
                request,
                'Thank you! Your inquiry has been received by our MetroBoutiqueConnect team.',
            )
            return redirect('core:contact')
        messages.error(request, 'Please correct the errors below before submitting.')
    else:
        form = StoreInquiryForm(initial=initial)

    return render(
        request,
        'core/contact.html',
        {'form': form, 'store_info': STORE_INFO},
    )


def health_check_view(request):
    """Verify database connectivity, registered local apps, and core folders."""
    with connection.cursor() as cursor:
        cursor.execute('SELECT 1')
        db_ok = cursor.fetchone() == (1,)

    local_apps = {
        label: apps.is_installed(label)
        for label, _, _, _ in STORE_MODULES
    }
    folders = {
        'templates': (settings.BASE_DIR / 'templates').is_dir(),
        'static': (settings.BASE_DIR / 'static').is_dir(),
        'media': (settings.BASE_DIR / 'media').is_dir(),
    }

    return JsonResponse(
        {
            'project': 'MetroBoutiqueConnect',
            'database_connected': db_ok,
            'database_engine': settings.DATABASES['default']['ENGINE'],
            'registered_apps_count': sum(1 for installed in local_apps.values() if installed),
            'registered_apps': local_apps,
            'folders': folders,
        }
    )


def permission_denied_view(request, exception=None):
    """Render styled 403 page for unauthorized access."""
    return render(request, '403.html', status=403)


def page_not_found_view(request, exception=None):
    """Render styled 404 page for unknown routes."""
    return render(request, '404.html', status=404)
