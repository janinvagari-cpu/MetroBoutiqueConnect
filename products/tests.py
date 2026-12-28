from decimal import Decimal

from django.test import TestCase
from django.urls import reverse

from categories.models import Category
from inventory.models import InventoryRecord
from variants.models import ProductVariant

from .models import Product


class ProductCatalogAndSearchTests(TestCase):
    def setUp(self):
        self.wigs = Category.objects.create(
            name='Wigs',
            slug='wigs',
            department=Category.Department.WIGS,
            description='Salon HD lace front wigs.',
            is_active=True,
        )
        self.hidden_cat = Category.objects.create(
            name='Hidden Archive',
            slug='hidden-archive',
            department=Category.Department.COSTUMES,
            description='Not visible publicly.',
            is_active=False,
        )
        self.active_wig = Product.objects.create(
            category=self.wigs,
            name='Silk-Lace Espresso Wave Wig',
            slug='silk-lace-espresso-wave-wig',
            sku='MBC-WIG-901',
            brand='Metro Salon',
            short_description='Breathable 13x4 lace unit.',
            description='Heat-friendly fiber styled in waves.',
            base_price=Decimal('4899.00'),
            is_active=True,
        )
        self.inactive_wig = Product.objects.create(
            category=self.wigs,
            name='Draft Sample Wig',
            slug='draft-sample-wig',
            sku='MBC-WIG-902',
            brand='Metro Salon',
            description='Not published yet.',
            base_price=Decimal('2999.00'),
            is_active=False,
        )
        self.hidden_cat_product = Product.objects.create(
            category=self.hidden_cat,
            name='Hidden Category Cape',
            slug='hidden-category-cape',
            sku='MBC-HID-001',
            brand='Metro Atelier',
            description='Belongs to an inactive category.',
            base_price=Decimal('3999.00'),
            is_active=True,
        )
        self.variant = ProductVariant.objects.create(
            product=self.active_wig,
            size='Medium Cap',
            color_name='Espresso Brown',
            color_hex='#3B2820',
            sku_code='MBC-WIG-901-M-ESP',
            price_adjustment=Decimal('0.00'),
            is_active=True,
        )
        InventoryRecord.objects.create(
            variant=self.variant,
            quantity_on_hand=7,
            reorder_level=3,
        )
        self.hidden_variant = ProductVariant.objects.create(
            product=self.hidden_cat_product,
            size='M',
            color_name='Obsidian',
            color_hex='#18181B',
            sku_code='MBC-HID-001-M-OBS',
            is_active=True,
        )

    def test_catalog_search_matches_name_sku_brand_description_and_category(self):
        for query in ('Espresso', 'MBC-WIG-901', 'Metro Salon', 'Heat-friendly', 'Wigs'):
            resp = self.client.get(reverse('products:list'), data={'q': query})
            self.assertEqual(resp.status_code, 200)
            self.assertContains(resp, self.active_wig.name)
            self.assertNotContains(resp, self.inactive_wig.name)
            self.assertNotContains(resp, self.hidden_cat_product.name)

    def test_product_detail_shows_variants_and_blocks_inactive_category_items(self):
        ok_resp = self.client.get(self.active_wig.get_absolute_url())
        self.assertEqual(ok_resp.status_code, 200)
        self.assertContains(ok_resp, self.variant.sku_code)
        self.assertContains(ok_resp, '7 in stock')
        self.assertContains(ok_resp, reverse('core:wigs'))

        # Inactive product -> 404
        self.assertEqual(self.client.get(self.inactive_wig.get_absolute_url()).status_code, 404)
        # Active product inside inactive category -> 404
        self.assertEqual(self.client.get(self.hidden_cat_product.get_absolute_url()).status_code, 404)

    def test_variants_list_excludes_inactive_category_variants(self):
        resp = self.client.get(reverse('variants:list'))
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, self.variant.sku_code)
        self.assertNotContains(resp, self.hidden_variant.sku_code)
