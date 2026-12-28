from django.db.models import Q
from django.shortcuts import get_object_or_404, render

from categories.models import Category
from core.storefront_data import WEEK2_CATEGORY_MAP

from .models import Product


def product_list_view(request):
    """Public catalog landing page with category filtering and keyword product search."""
    products = Product.objects.select_related('category').filter(
        is_active=True,
        category__is_active=True,
    )
    selected_category = request.GET.get('category', '').strip()
    search_query = request.GET.get('q', '').strip()
    selected_category_obj = None

    if selected_category:
        selected_category_obj = Category.objects.filter(
            slug=selected_category,
            is_active=True,
        ).first()
        products = products.filter(category__slug=selected_category)

    if search_query:
        products = products.filter(
            Q(name__icontains=search_query)
            | Q(brand__icontains=search_query)
            | Q(sku__icontains=search_query)
            | Q(short_description__icontains=search_query)
            | Q(description__icontains=search_query)
            | Q(category__name__icontains=search_query)
        )

    context = {
        'products': products,
        'categories': Category.objects.filter(is_active=True),
        'selected_category': selected_category,
        'selected_category_obj': selected_category_obj,
        'search_query': search_query,
    }
    return render(request, 'products/product_list.html', context)


def product_detail_view(request, slug):
    """Display product metadata, imagery, price, related picks, and size/color variants."""
    product = get_object_or_404(
        Product.objects.select_related('category'),
        slug=slug,
        is_active=True,
        category__is_active=True,
    )
    variants = product.variants.filter(is_active=True).select_related('inventory')
    related_products = (
        Product.objects.select_related('category')
        .filter(
            category=product.category,
            is_active=True,
            category__is_active=True,
        )
        .exclude(pk=product.pk)[:3]
    )
    showcase_meta = WEEK2_CATEGORY_MAP.get(product.category.slug)
    return render(
        request,
        'products/product_detail.html',
        {
            'product': product,
            'variants': variants,
            'related_products': related_products,
            'showcase_meta': showcase_meta,
        },
    )
