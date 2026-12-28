from django.apps import apps
from django.db.utils import OperationalError, ProgrammingError

from .storefront_data import STORE_INFO, WEEK2_CATEGORIES

STORE_MODULES = (
    ('core', 'Core Pages', 'core:home', 'Storefront, about, store information, and customer contact'),
    ('accounts', 'Accounts & Roles', 'accounts:roles', 'Customer, Store Staff, and Store Admin identity'),
    ('categories', 'Fashion Groups', 'categories:list', 'Curated apparel and accessory departments'),
    ('products', 'Catalog', 'products:list', 'Boutique garment listings, search, and pricing'),
    ('variants', 'Variants', 'variants:list', 'Size, color swatch, and SKU combinations'),
    ('wishlist', 'Wishlist', 'wishlist:index', 'Saved customer fashion favorites'),
    ('cart', 'Shopping Bag', 'cart:index', 'Session and account cart foundation'),
    ('orders', 'Orders', 'orders:list', 'Order lifecycle and fulfillment tracking'),
    ('inventory', 'Inventory', 'inventory:dashboard', 'Staff stock monitoring and reorder levels'),
    ('promotions', 'Promotions', 'promotions:list', 'Seasonal campaigns and voucher codes'),
    ('administration', 'Administration', 'administration:dashboard', 'Staff & admin operations hub'),
)

PROJECT_ABSTRACT = (
    'MetroBoutiqueConnect is a modular Django fashion retail platform engineered to unify '
    'curated fashion merchandising with structured back-office operations. Built across 11 '
    'dedicated domain applications, it connects storefront discovery across Costumes, Wigs, '
    'Lingerie, Accessories, and Shoes with size and color variant tracking, role-governed '
    'customer and staff access, inventory monitoring, promotions, wishlist, shopping bag, and '
    'order workflows within a cohesive mobile-ready retail experience.'
)


def store_context(request):
    """Inject global navigation categories, storefront info, and user bag/wishlist counts."""
    from cart.models import CartItem
    from categories.models import Category
    from wishlist.models import WishlistItem

    nav_categories = []
    cart_count = 0
    wishlist_count = 0

    try:
        nav_categories = list(Category.objects.filter(is_active=True)[:6])
        if request.user.is_authenticated:
            cart_count = CartItem.objects.filter(user=request.user).count()
            wishlist_count = WishlistItem.objects.filter(user=request.user).count()
        elif request.session.session_key:
            cart_count = CartItem.objects.filter(session_key=request.session.session_key).count()
    except (OperationalError, ProgrammingError):
        # Allow templates to render cleanly before initial migrations run.
        pass

    registered_modules = [
        {
            'app_label': label,
            'title': title,
            'url_name': url_name,
            'summary': summary,
            'is_installed': apps.is_installed(label),
        }
        for label, title, url_name, summary in STORE_MODULES
    ]

    return {
        'store_name': STORE_INFO['name'],
        'store_tagline': STORE_INFO['tagline'],
        'store_info': STORE_INFO,
        'storefront_categories': WEEK2_CATEGORIES,
        'project_abstract': PROJECT_ABSTRACT,
        'nav_categories': nav_categories,
        'cart_item_count': cart_count,
        'wishlist_item_count': wishlist_count,
        'registered_modules': registered_modules,
    }
