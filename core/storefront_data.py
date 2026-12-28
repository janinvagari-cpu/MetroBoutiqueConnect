"""Approved Week 2 storefront copy, store details, and fashion category metadata."""

from django.templatetags.static import static

STORE_INFO = {
    'name': 'MetroBoutiqueConnect',
    'tagline': 'Curated Fashion House · Costumes, Wigs, Lingerie, Accessories & Shoes',
    'short_intro': (
        'Step into a cohesive fashion destination uniting statement Costumes, artisan Wigs, '
        'refined Lingerie, architectural Accessories, and handcrafted Shoes—paired with seamless '
        'online catalog discovery and personalized in-store styling.'
    ),
    'about_story': (
        'MetroBoutiqueConnect was created to bridge editorial fashion discovery with dependable '
        'boutique craftsmanship. From stage-ready costumes and natural silk-lace wigs to breathable '
        'silk lingerie, statement leather accessories, and cushioned footwear, every department is '
        'curated in small seasonal runs with transparent sizing, variant availability, and attentive concierge care.'
    ),
    'mission': (
        'Deliver expressive wardrobe pieces across five signature fashion departments while empowering '
        'customers with straightforward browsing, wishlist saving, and responsive local showroom service.'
    ),
    'flagship_name': 'MetroBoutiqueConnect Flagship Atelier',
    'address': '24 Atelier Arcade, CG Road Heritage Fashion Mile, Ahmedabad 380009',
    'phone': '+91 79 4008 2190',
    'whatsapp': '+91 98250 44120',
    'email': 'concierge@metroboutiqueconnect.in',
    'hours': [
        {'days': 'Monday – Friday', 'time': '10:30 AM – 8:30 PM'},
        {'days': 'Saturday', 'time': '10:00 AM – 9:30 PM'},
        {'days': 'Sunday', 'time': '11:30 AM – 7:30 PM'},
    ],
    'services': [
        {
            'title': 'Private Styling & Costume Fittings',
            'detail': 'Complimentary 45-minute fitting suites for theatrical costumes, wigs, and occasion wear.',
        },
        {
            'title': 'Wig Lace Customization',
            'detail': 'In-house hairline blending, steam shaping, and cap-size adjustments by salon specialists.',
        },
        {
            'title': 'Intimate Sizing Consultation',
            'detail': 'Discreet fabric and fit guidance across silk, modal, and structured lace silhouettes.',
        },
        {
            'title': 'Click & Collect + Easy Exchanges',
            'detail': 'Reserve catalog sizes online for same-day boutique pickup with 14-day size exchanges.',
        },
    ],
    'hero_image': 'images/storefront/hero-boutique.jpg',
    'interior_image': 'images/storefront/boutique-interior.svg',
}

WEEK2_CATEGORIES = (
    {
        'slug': 'costumes',
        'name': 'Costumes',
        'url_name': 'core:costumes',
        'department': 'costumes',
        'display_order': 1,
        'eyebrow': 'Theatrical & Occasion Atelier',
        'tagline': 'Embroidered capes, tailored corsetry, masquerade silhouettes, and stage-ready ensembles',
        'description': (
            'Dramatic, impeccably constructed costumes crafted for gala evenings, stage productions, '
            'editorial shoots, and themed celebrations—combining rich velvets, metallic brocade, and '
            'structured tailoring that moves effortlessly.'
        ),
        'static_image': 'images/storefront/costumes.jpg',
        'styling_tip': 'Pair structured velvet capes with metallic accessories and ankle boots for balanced silhouette contrast.',
        'highlights': [
            'Reinforced boning and breathable cotton lining for multi-hour comfort',
            'Small-batch brocade, velvet, and hand-embroidered trim details',
            'Available in tailored XS–XXL fits with adjustable back lacing',
        ],
    },
    {
        'slug': 'wigs',
        'name': 'Wigs',
        'url_name': 'core:wigs',
        'department': 'wigs',
        'display_order': 2,
        'eyebrow': 'Salon Hair Couture',
        'tagline': 'HD silk-lace units, natural waves, sleek bobs, and heat-friendly editorial styles',
        'description': (
            'Salon-finished wigs designed with breathable Swiss lace caps, pre-plucked natural hairlines, '
            'and multi-tonal color dimension—offering instant editorial transformation with effortless all-day wear.'
        ),
        'static_image': 'images/storefront/wigs.jpg',
        'styling_tip': 'Use an adjustable velvet wig grip band and wide-tooth comb to preserve curl definition and lace longevity.',
        'highlights': [
            'Breathable 13x4 HD lace fronts with adjustable internal cap straps',
            'Heat-stylable fibers and virgin textures up to 180°C',
            'Pre-toned dimensional shades from Espresso Noir to Honey Chestnut',
        ],
    },
    {
        'slug': 'lingerie',
        'name': 'Lingerie',
        'url_name': 'core:lingerie',
        'department': 'lingerie',
        'display_order': 3,
        'eyebrow': 'Silk & Lace Intimates',
        'tagline': 'Champagne mulberry silk camisoles, delicate floral lace sets, and lounge robes',
        'description': (
            'Refined intimates and evening sleepwear tailored in mulberry silk satin, soft French-inspired '
            'lace, and modal blends—crafted for weightless drape, breathable support, and understated elegance.'
        ),
        'static_image': 'images/storefront/lingerie.svg',
        'styling_tip': 'Layer satin camisoles beneath tailored blazers or pair matching silk robes for relaxed evening lounging.',
        'highlights': [
            '22-momme silk satin and hypoallergenic soft-touch lace edges',
            'Nickel-free rose-gold hardware with customizable strap tension',
            'Inclusive cup and band grading with gentle hand-wash care',
        ],
    },
    {
        'slug': 'accessories',
        'name': 'Accessories',
        'url_name': 'core:accessories',
        'department': 'accessories',
        'display_order': 4,
        'eyebrow': 'Finishing Accents & Leather Goods',
        'tagline': 'Architectural totes, silk twill scarves, sculptural earrings, and studio eyewear',
        'description': (
            'Elevated everyday finishing pieces designed to sharpen any outfit—featuring structured '
            'leather bags, hand-rolled silk scarves, gold-plated hardware, and UV-protected acetate frames.'
        ),
        'static_image': 'images/storefront/accessories.svg',
        'styling_tip': 'Anchor monochrome outfits with a warm cognac tote or knot a printed silk twill scarf at the handle.',
        'highlights': [
            'Vegetable-tanned leather and durable pebbled vegan-grain options',
            'Tarnish-resistant 18k gold-vermeil clasps and sculptural accents',
            'Thoughtful interior compartments sized for daily essentials',
        ],
    },
    {
        'slug': 'shoes',
        'name': 'Shoes',
        'url_name': 'core:shoes',
        'department': 'footwear',
        'display_order': 5,
        'eyebrow': 'Handcrafted Boutique Footwear',
        'tagline': 'Cushioned suede loafers, sculpted block heels, and artisan leather ankle boots',
        'description': (
            'Balanced architectural footwear engineered with memory-foam footbeds, supple calf suede, '
            'and slip-resistant leather outsoles—taking you smoothly from gallery walks to evening events.'
        ),
        'static_image': 'images/storefront/shoes.svg',
        'styling_tip': 'Match warm suede loafers with tailored separates or elevate evening costumes with satin block heels.',
        'highlights': [
            'Ergonomic dual-density cushioned insoles for full-day wear',
            'Hand-burnished uppers in cognac suede, espresso calf, and satin',
            'True-to-size UK 4–UK 11 grading with breathable leather linings',
        ],
    },
)

WEEK2_CATEGORY_MAP = {item['slug']: item for item in WEEK2_CATEGORIES}

LEGACY_CATEGORY_IMAGE_MAP = {
    'womens-contemporary': 'images/storefront/hero-boutique.jpg',
    'mens-urban-tailoring': 'images/storefront/hero-boutique.jpg',
    'kids-youth-studio': 'images/storefront/boutique-interior.svg',
    'boutique-footwear': 'images/storefront/shoes.svg',
    'accessories-leather-goods': 'images/storefront/accessories.svg',
    'ethnic-occasion-edit': 'images/storefront/costumes.jpg',
}


def get_category_static_image(slug: str) -> str:
    """Return the static image path for a category slug."""
    if slug in WEEK2_CATEGORY_MAP:
        return WEEK2_CATEGORY_MAP[slug]['static_image']
    return LEGACY_CATEGORY_IMAGE_MAP.get(slug, STORE_INFO['hero_image'])


def get_category_image_url(category) -> str:
    """Resolve uploaded media URL or fallback static fashion image for a Category."""
    if category is not None and getattr(category, 'image', None):
        if getattr(category.image, 'name', ''):
            return category.image.url
    slug = getattr(category, 'slug', '') if category is not None else ''
    return static(get_category_static_image(slug))


def get_product_image_url(product) -> str:
    """Resolve uploaded media URL or category static fashion image for a Product."""
    if product is not None and getattr(product, 'image', None):
        if getattr(product.image, 'name', ''):
            return product.image.url
    category = getattr(product, 'category', None) if product is not None else None
    return get_category_image_url(category)
