from decimal import Decimal

from django.core.management.base import BaseCommand

from categories.models import Category
from core.storefront_data import WEEK2_CATEGORIES
from inventory.models import InventoryRecord
from products.models import Product
from variants.models import ProductVariant


class Command(BaseCommand):
    help = 'Seed Week 2 storefront fashion categories (Costumes, Wigs, Lingerie, Accessories, Shoes) and catalog items.'

    def handle(self, *args, **options):
        # Push legacy Week 1 categories below the primary Week 2 order without deleting them.
        week2_slugs = {item['slug'] for item in WEEK2_CATEGORIES}
        for idx, legacy in enumerate(Category.objects.exclude(slug__in=week2_slugs).order_by('id'), start=10):
            if legacy.display_order < 10:
                legacy.display_order = idx
                legacy.save(update_fields=['display_order'])

        category_map = {}
        for item in WEEK2_CATEGORIES:
            category, _ = Category.objects.update_or_create(
                slug=item['slug'],
                defaults={
                    'name': item['name'],
                    'department': item['department'],
                    'tagline': item['tagline'],
                    'description': item['description'],
                    'display_order': item['display_order'],
                    'is_active': True,
                },
            )
            category_map[item['slug']] = category

        products = [
            # Costumes
            {
                'category': category_map['costumes'],
                'name': 'Velvet Masquerade Opera Cape',
                'slug': 'velvet-masquerade-opera-cape',
                'sku': 'MBC-COS-101',
                'brand': 'Metro Atelier',
                'short_description': 'Floor-sweeping burgundy velvet cape with gold brocade trim.',
                'description': (
                    'Cut from heavyweight cotton-silk velvet with structured high collar, satin lining, '
                    'and antique brass frog closures tailored for theatrical evenings and gala appearances.'
                ),
                'base_price': Decimal('5499.00'),
                'is_featured': True,
                'variants': [
                    ('S/M', 'Burgundy Velvet', '#5E1D28', 'MBC-COS-101-SM-BRG', Decimal('0.00'), 9),
                    ('L/XL', 'Obsidian Noir', '#18181B', 'MBC-COS-101-LXL-OBS', Decimal('250.00'), 6),
                ],
            },
            {
                'category': category_map['costumes'],
                'name': 'Regency Corseted Evening Ensemble',
                'slug': 'regency-corseted-evening-ensemble',
                'sku': 'MBC-COS-102',
                'brand': 'Metro Atelier',
                'short_description': 'Boned jacquard bodice with layered tulle overskirt.',
                'description': (
                    'Historical-inspired evening costume engineered with flexible steel boning, breathable '
                    'cotton lining, and adjustable ribbon lacing for tailored stage and festive fit.'
                ),
                'base_price': Decimal('6299.00'),
                'is_featured': False,
                'variants': [
                    ('S', 'Emerald Brocade', '#1E4637', 'MBC-COS-102-S-EMR', Decimal('0.00'), 5),
                    ('M', 'Emerald Brocade', '#1E4637', 'MBC-COS-102-M-EMR', Decimal('0.00'), 7),
                ],
            },
            # Wigs
            {
                'category': category_map['wigs'],
                'name': 'Silk-Lace Espresso Wave Wig',
                'slug': 'silk-lace-espresso-wave-wig',
                'sku': 'MBC-WIG-201',
                'brand': 'Metro Salon',
                'short_description': '18-inch HD lace front wig in layered espresso brown waves.',
                'description': (
                    'Breathable 13x4 Swiss HD lace front unit featuring a pre-plucked natural hairline, '
                    'glueless elastic security band, and heat-friendly fibers stylable up to 180°C.'
                ),
                'base_price': Decimal('4899.00'),
                'is_featured': True,
                'variants': [
                    ('Medium Cap', 'Espresso Brown', '#3B2820', 'MBC-WIG-201-M-ESP', Decimal('0.00'), 11),
                    ('Medium Cap', 'Honey Chestnut', '#8A5A36', 'MBC-WIG-201-M-HNY', Decimal('200.00'), 8),
                ],
            },
            {
                'category': category_map['wigs'],
                'name': 'Sculpted Obsidian Lob Wig',
                'slug': 'sculpted-obsidian-lob-wig',
                'sku': 'MBC-WIG-202',
                'brand': 'Metro Salon',
                'short_description': '12-inch razor-sharp collarbone bob with silk top parting.',
                'description': (
                    'Sleek editorial lob styled with natural volume at the crown, invisible knotting along '
                    'a soft center part, and lightweight breathable wefting for all-day salon comfort.'
                ),
                'base_price': Decimal('3999.00'),
                'is_featured': False,
                'variants': [
                    ('Adjustable', 'Obsidian Jet', '#141417', 'MBC-WIG-202-ADJ-JET', Decimal('0.00'), 14),
                ],
            },
            # Lingerie
            {
                'category': category_map['lingerie'],
                'name': 'Champagne Silk Bias Camisole Set',
                'slug': 'champagne-silk-bias-camisole-set',
                'sku': 'MBC-LNG-301',
                'brand': 'Metro Intimates',
                'short_description': '22-momme mulberry silk camisole and matching French-seamed shorts.',
                'description': (
                    'Bias-cut luxury silk sleepwear set featuring rose-gold strap sliders, delicate eyelash '
                    'lace edging, and breathable natural temperature regulation.'
                ),
                'base_price': Decimal('3299.00'),
                'is_featured': True,
                'variants': [
                    ('S', 'Champagne Ivory', '#E8DAC6', 'MBC-LNG-301-S-CHM', Decimal('0.00'), 12),
                    ('M', 'Champagne Ivory', '#E8DAC6', 'MBC-LNG-301-M-CHM', Decimal('0.00'), 15),
                    ('L', 'Midnight Plum', '#3A2334', 'MBC-LNG-301-L-PLM', Decimal('0.00'), 6),
                ],
            },
            {
                'category': category_map['lingerie'],
                'name': 'Ivory Floral Lace Kimono Robe',
                'slug': 'ivory-floral-lace-kimono-robe',
                'sku': 'MBC-LNG-302',
                'brand': 'Metro Intimates',
                'short_description': 'Draped modal-satin wrap robe with sheer floral lace sleeves.',
                'description': (
                    'An effortless boutique wrap silhouette finished with wide kimono sleeves, interior tie '
                    'anchor, and scalloped lace cuffs for refined evening lounging.'
                ),
                'base_price': Decimal('2899.00'),
                'is_featured': False,
                'variants': [
                    ('S/M', 'Warm Ivory', '#F4EEE4', 'MBC-LNG-302-SM-IVR', Decimal('0.00'), 10),
                    ('L/XL', 'Warm Ivory', '#F4EEE4', 'MBC-LNG-302-LXL-IVR', Decimal('0.00'), 8),
                ],
            },
            # Accessories
            {
                'category': category_map['accessories'],
                'name': 'Cognac Travertine Structured Tote',
                'slug': 'cognac-travertine-structured-tote',
                'sku': 'MBC-ACC-401',
                'brand': 'Metro Craft',
                'short_description': 'Pebbled leather architectural handbag with brushed brass clasp.',
                'description': (
                    'Crafted with reinforced twin shoulder handles, suede-lined zippered center divider, '
                    'and detachable crossbody strap sized for daily city carry.'
                ),
                'base_price': Decimal('3799.00'),
                'is_featured': True,
                'variants': [
                    ('One Size', 'Warm Cognac', '#9B5B34', 'MBC-ACC-401-OS-COG', Decimal('0.00'), 10),
                    ('One Size', 'Espresso Black', '#221E1D', 'MBC-ACC-401-OS-ESP', Decimal('0.00'), 9),
                ],
            },
            {
                'category': category_map['accessories'],
                'name': 'Atelier Hand-Rolled Silk Scarf',
                'slug': 'atelier-hand-rolled-silk-scarf',
                'sku': 'MBC-ACC-402',
                'brand': 'Metro Craft',
                'short_description': '90cm square pure silk twill scarf in geometric terracotta print.',
                'description': (
                    'Lustrous silk twill printed with warm architectural motifs and finished with traditional '
                    'hand-rolled hems for neck, hair, or handbag styling.'
                ),
                'base_price': Decimal('1599.00'),
                'is_featured': False,
                'variants': [
                    ('90x90 cm', 'Terracotta Cream', '#B86F45', 'MBC-ACC-402-90-TER', Decimal('0.00'), 16),
                ],
            },
            # Shoes
            {
                'category': category_map['shoes'],
                'name': 'Sculpted Satin Block-Heel Sandal',
                'slug': 'sculpted-satin-block-heel-sandal',
                'sku': 'MBC-SHO-501',
                'brand': 'Metro Walk',
                'short_description': 'Cushioned 65mm architectural block heel in champagne satin.',
                'description': (
                    'Minimalist square-toe evening sandal featuring padded leather insoles, delicate ankle '
                    'buckle, and balanced 65mm geometric block heel built for comfortable all-night poise.'
                ),
                'base_price': Decimal('4499.00'),
                'is_featured': True,
                'variants': [
                    ('UK 5', 'Champagne Satin', '#DECBB4', 'MBC-SHO-501-5-CHM', Decimal('0.00'), 7),
                    ('UK 6', 'Champagne Satin', '#DECBB4', 'MBC-SHO-501-6-CHM', Decimal('0.00'), 9),
                    ('UK 7', 'Espresso Satin', '#433027', 'MBC-SHO-501-7-ESP', Decimal('0.00'), 5),
                ],
            },
            {
                'category': category_map['shoes'],
                'name': 'Burnished Calf Chelsea Boot',
                'slug': 'burnished-calf-chelsea-boot',
                'sku': 'MBC-SHO-502',
                'brand': 'Metro Walk',
                'short_description': 'Hand-burnished leather ankle boot with stacked crepe welt.',
                'description': (
                    'Tailored city ankle boot constructed with elastic side gussets, breathable calfskin '
                    'lining, and memory-foam cushioned sole for everyday refinement.'
                ),
                'base_price': Decimal('4999.00'),
                'is_featured': False,
                'variants': [
                    ('UK 7', 'Espresso Calf', '#3E2B22', 'MBC-SHO-502-7-ESP', Decimal('0.00'), 6),
                    ('UK 8', 'Espresso Calf', '#3E2B22', 'MBC-SHO-502-8-ESP', Decimal('0.00'), 8),
                ],
            },
        ]

        for p_data in products:
            variant_rows = p_data.pop('variants')
            slug = p_data.pop('slug')
            product, _ = Product.objects.update_or_create(
                sku=p_data['sku'],
                defaults={**p_data, 'slug': slug, 'is_active': True},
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
                        'reorder_level': 4,
                        'warehouse_location': 'Main Boutique Floor',
                    },
                )

        self.stdout.write(
            self.style.SUCCESS(
                f'Week 2 storefront ready: {Category.objects.filter(slug__in=week2_slugs).count()} '
                f'primary categories and {Product.objects.filter(category__slug__in=week2_slugs).count()} '
                'curated catalog products seeded.'
            )
        )
