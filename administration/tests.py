from datetime import date, timedelta
from decimal import Decimal

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from categories.models import Category
from inventory.models import InventoryRecord
from products.forms import ProductForm
from products.models import Product
from promotions.models import Promotion
from variants.models import ProductVariant

User = get_user_model()


class StoreModulesAndAccessControlTests(TestCase):
    def setUp(self):
        self.customer = User.objects.create_user(
            username='buyer_one',
            email='buyer@example.com',
            password='Password!2026',
            role=User.Role.CUSTOMER,
        )
        self.staff = User.objects.create_user(
            username='manager_one',
            email='manager@example.com',
            password='Password!2026',
            role=User.Role.STAFF,
        )
        self.category = Category.objects.create(
            name='Atelier Outerwear',
            department=Category.Department.WOMEN,
            description='Structured coats and layered boutique tailoring.',
            is_active=True,
        )
        self.product = Product.objects.create(
            category=self.category,
            name='Wool Trench Coat',
            sku='MBC-OUT-101',
            brand='Metro Atelier',
            description='Tailored double-breasted wool blend trench coat.',
            base_price=Decimal('5400.00'),
            is_active=True,
        )
        self.variant = ProductVariant.objects.create(
            product=self.product,
            size='M',
            color_name='Camel',
            color_hex='#C19A6B',
            sku_code='MBC-OUT-101-M-CML',
            price_adjustment=Decimal('250.00'),
            is_active=True,
        )
        self.inventory = InventoryRecord.objects.create(
            variant=self.variant,
            quantity_on_hand=3,
            reorder_level=5,
        )
        self.promotion = Promotion.objects.create(
            title='Winter Edit',
            code='WINTER10',
            discount_percent=10,
            start_date=date.today(),
            end_date=date.today() + timedelta(days=15),
            is_active=True,
        )

    def test_staff_only_routes_enforce_permissions(self):
        staff_routes = [
            reverse('administration:dashboard'),
            reverse('administration:inquiries'),
            reverse('inventory:dashboard'),
        ]
        for url in staff_routes:
            anon_resp = self.client.get(url)
            self.assertEqual(anon_resp.status_code, 302)

        self.client.force_login(self.customer)
        for url in staff_routes:
            cust_resp = self.client.get(url)
            self.assertEqual(cust_resp.status_code, 403)

        self.client.force_login(self.staff)
        for url in staff_routes:
            staff_resp = self.client.get(url)
            self.assertEqual(staff_resp.status_code, 200)

    def test_customer_authenticated_routes_require_login(self):
        for route in ('wishlist:index', 'orders:list'):
            url = reverse(route)
            self.assertEqual(self.client.get(url).status_code, 302)

        self.client.force_login(self.customer)
        for route in ('wishlist:index', 'orders:list'):
            url = reverse(route)
            self.assertEqual(self.client.get(url).status_code, 200)

    def test_catalog_variants_cart_promotions_and_orm_computations(self):
        self.assertEqual(self.variant.effective_price, Decimal('5650.00'))
        self.assertTrue(self.inventory.is_low_stock)

        catalog_resp = self.client.get(reverse('products:list'), data={'q': 'Trench'})
        self.assertEqual(catalog_resp.status_code, 200)
        self.assertContains(catalog_resp, 'Wool Trench Coat')

        detail_resp = self.client.get(self.product.get_absolute_url())
        self.assertEqual(detail_resp.status_code, 200)
        self.assertContains(detail_resp, '5650.00')

        variants_resp = self.client.get(reverse('variants:list'))
        self.assertEqual(variants_resp.status_code, 200)
        self.assertContains(variants_resp, self.variant.sku_code)

        promos_resp = self.client.get(reverse('promotions:list'))
        self.assertEqual(promos_resp.status_code, 200)
        self.assertContains(promos_resp, 'WINTER10')

        cart_resp = self.client.get(reverse('cart:index'))
        self.assertEqual(cart_resp.status_code, 200)

    def test_product_form_rejects_non_positive_price(self):
        form = ProductForm(
            data={
                'category': self.category.pk,
                'name': 'Invalid Price Shirt',
                'sku': 'MBC-BAD-001',
                'brand': 'Metro',
                'short_description': 'Test',
                'description': 'Invalid price check description.',
                'base_price': '0.00',
                'is_featured': False,
                'is_active': True,
            }
        )
        self.assertFalse(form.is_valid())
        self.assertIn('base_price', form.errors)
