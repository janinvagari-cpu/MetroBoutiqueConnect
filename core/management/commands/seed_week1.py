from datetime import date, timedelta
from decimal import Decimal

from django.core.management.base import BaseCommand

from categories.models import Category
from inventory.models import InventoryRecord
from products.models import Product
from promotions.models import Promotion
from variants.models import ProductVariant


class Command(BaseCommand):
    help = 'Seed initial fashion product groups, showcase products, variants, inventory, and promotions.'

    def handle(self, *args, **options):
        groups = [
            {
                'name': "Women's Contemporary",
                'department': Category.Department.WOMEN,
                'tagline': 'Tailored silhouettes, linen separates, and studio dresses',
                'description': (
                    'Elevated everyday womenswear featuring structured blazers, breathable '
                    'linen co-ords, and evening-ready midi silhouettes.'
                ),
                'display_order': 1,
            },
            {
                'name': "Men's Urban Tailoring",
                'department': Category.Department.MEN,
                'tagline': 'Crisp overshirts, chinos, and smart-casual essentials',
                'description': (
                    'Modern menswear engineered for city movement with organic cotton '
                    'button-downs, relaxed trousers, and lightweight layering.'
                ),
                'display_order': 2,
            },
            {
                'name': 'Kids & Youth Studio',
                'department': Category.Department.KIDS,
                'tagline': 'Play-ready organic denim, knits, and weekend sets',
                'description': (
                    'Durable, soft-touch apparel crafted for active kids and teens with '
                    'easy-care weaves and seasonal color palettes.'
                ),
                'display_order': 3,
            },
            {
                'name': 'Boutique Footwear',
                'department': Category.Department.FOOTWEAR,
                'tagline': 'Handcrafted loafers, minimalist sneakers, and block heels',
                'description': (
                    'Comfort-cushioned footwear pairing classic leather craftsmanship with '
                    'versatile metropolitan styling.'
                ),
                'display_order': 4,
            },
            {
                'name': 'Accessories & Leather Goods',
                'department': Category.Department.ACCESSORIES,
                'tagline': 'Structured totes, silk scarves, belts, and eyewear',
                'description': (
                    'Finishing pieces that complete every wardrobe with timeless hardware '
                    'and everyday functionality.'
                ),
                'display_order': 5,
            },
            {
                'name': 'Ethnic & Occasion Edit',
                'department': Category.Department.ETHNIC,
                'tagline': 'Festive kurtas, embroidered dupattas, and celebration wear',
                'description': (
                    'Heritage textiles reimagined with contemporary cuts for weddings, '
                    'festivals, and evening celebrations.'
                ),
                'display_order': 6,
            },
        ]

        category_map = {}
        for item in groups:
            category, _ = Category.objects.update_or_create(
                name=item['name'],
                defaults={**item, 'is_active': True},
            )
            category_map[item['name']] = category

        products = [
            {
                'category': category_map["Women's Contemporary"],
                'name': 'Ivory Linen Wrap Blazer',
                'sku': 'MBC-WOM-001',
                'brand': 'Metro Atelier',
                'short_description': 'Breathable European flax blazer with tonal waist tie.',
                'description': 'A softly tailored double-breasted linen blazer designed for desk-to-dinner versatility.',
                'base_price': Decimal('3499.00'),
                'is_featured': True,
                'variants': [
                    ('S', 'Ivory Sand', '#EFE9DF', 'MBC-WOM-001-S-IVR', Decimal('0.00'), 14),
                    ('M', 'Ivory Sand', '#EFE9DF', 'MBC-WOM-001-M-IVR', Decimal('0.00'), 18),
                    ('L', 'Espresso', '#4A3528', 'MBC-WOM-001-L-ESP', Decimal('100.00'), 4),
                ],
            },
            {
                'category': category_map["Men's Urban Tailoring"],
                'name': 'Selvedge Twill Overshirt',
                'sku': 'MBC-MEN-002',
                'brand': 'Metro Studio',
                'short_description': 'Midweight cotton twill overshirt with utility chest pockets.',
                'description': 'Cut in a structured regular fit with corozo buttons for effortless three-season layering.',
                'base_price': Decimal('2799.00'),
                'is_featured': True,
                'variants': [
                    ('M', 'Olive Slate', '#4F5D4E', 'MBC-MEN-002-M-OLV', Decimal('0.00'), 20),
                    ('L', 'Charcoal Ink', '#27272A', 'MBC-MEN-002-L-CHR', Decimal('0.00'), 9),
                ],
            },
            {
                'category': category_map['Boutique Footwear'],
                'name': 'Suede Penny Loafer',
                'sku': 'MBC-FTW-003',
                'brand': 'Metro Walk',
                'short_description': 'Cushioned calf-suede loafer with stacked crepe sole.',
                'description': 'Hand-stitched apron silhouette offering all-day comfort and refined smart-casual poise.',
                'base_price': Decimal('4299.00'),
                'is_featured': True,
                'variants': [
                    ('UK 7', 'Warm Cognac', '#9B5B34', 'MBC-FTW-003-7-COG', Decimal('0.00'), 8),
                    ('UK 9', 'Warm Cognac', '#9B5B34', 'MBC-FTW-003-9-COG', Decimal('0.00'), 3),
                ],
            },
            {
                'category': category_map['Accessories & Leather Goods'],
                'name': 'Architectural Everyday Tote',
                'sku': 'MBC-ACC-004',
                'brand': 'Metro Craft',
                'short_description': 'Pebbled vegan leather tote with 14-inch laptop sleeve.',
                'description': 'Clean vertical proportions with reinforced shoulder straps and brass-tone clasp.',
                'base_price': Decimal('2499.00'),
                'is_featured': True,
                'variants': [
                    ('One Size', 'Terracotta', '#A86B3E', 'MBC-ACC-004-OS-TER', Decimal('0.00'), 12),
                    ('One Size', 'Obsidian', '#18181B', 'MBC-ACC-004-OS-OBS', Decimal('0.00'), 7),
                ],
            },
        ]

        for p_data in products:
            variant_rows = p_data.pop('variants')
            product, _ = Product.objects.update_or_create(
                sku=p_data['sku'],
                defaults={**p_data, 'is_active': True},
            )
            for size, color_name, color_hex, sku_code, price_adj, qty in variant_rows:
                variant, _ = ProductVariant.objects.update_or_create(
                    sku_code=sku_code,
                    defaults={
                        'product': product,
                        'size': size,
                        'color_name': color_name,
                        'color_hex': color_hex,
                        'price_adjustment': price_adj,
                        'is_active': True,
                    },
                )
                InventoryRecord.objects.update_or_create(
                    variant=variant,
                    defaults={
                        'quantity_on_hand': qty,
                        'reorder_level': 5,
                        'warehouse_location': 'Main Boutique Floor',
                    },
                )

        today = date.today()
        promotions = [
            {
                'title': 'Week 1 Boutique Launch Preview',
                'code': 'METRO15',
                'discount_percent': 15,
                'description': 'Enjoy 15% off curated essentials across Women, Men, and Accessories.',
                'start_date': today,
                'end_date': today + timedelta(days=30),
                'is_active': True,
            },
            {
                'title': 'Festive & Footwear Edit',
                'code': 'ATELIER20',
                'discount_percent': 20,
                'description': 'Seasonal celebration savings on boutique footwear and ethnic collections.',
                'start_date': today,
                'end_date': today + timedelta(days=45),
                'is_active': True,
            },
        ]
        for promo in promotions:
            Promotion.objects.update_or_create(code=promo['code'], defaults=promo)

        self.stdout.write(
            self.style.SUCCESS(
                f'Seeded {Category.objects.count()} categories, '
                f'{Product.objects.count()} products, '
                f'{ProductVariant.objects.count()} variants, '
                f'and {Promotion.objects.count()} promotions.'
            )
        )
