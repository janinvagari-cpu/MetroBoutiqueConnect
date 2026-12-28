import re
from pathlib import Path

from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.management import call_command
from django.test import TestCase
from django.urls import reverse
from django.utils.html import escape

from categories.models import Category
from products.models import Product
from promotions.models import Promotion
from variants.models import ProductVariant

from .models import StoreInquiry
from .storefront_data import STORE_INFO, WEEK2_CATEGORIES

User = get_user_model()


class CorePagesAndSetupTests(TestCase):
    def setUp(self):
        self.category = Category.objects.create(
            name="Women's Linen Edit",
            department=Category.Department.WOMEN,
            tagline='Tailored warm-weather silhouettes',
            description='Breathable linen co-ords and structured boutique jackets.',
            display_order=1,
            is_active=True,
        )
        self.product = Product.objects.create(
            category=self.category,
            name='Sandstone Blazer',
            sku='MBC-TST-001',
            brand='Metro Atelier',
            short_description='Lightweight tailored blazer.',
            description='Detailed woven linen blazer for versatile wear.',
            base_price='2999.00',
            is_featured=True,
            is_active=True,
        )

    def test_health_endpoint_confirms_database_apps_and_folders(self):
        response = self.client.get(reverse('core:health'))
        self.assertEqual(response.status_code, 200)
        payload = response.json()
        self.assertEqual(payload['project'], 'MetroBoutiqueConnect')
        self.assertTrue(payload['database_connected'])
        self.assertEqual(payload['registered_apps_count'], 11)
        self.assertTrue(all(payload['registered_apps'].values()))
        self.assertTrue(payload['folders']['templates'])
        self.assertTrue(payload['folders']['static'])
        self.assertTrue(payload['folders']['media'])

    def test_home_and_about_pages_render_with_base_template_and_viewport(self):
        for route_name in ('core:home', 'core:about'):
            response = self.client.get(reverse(route_name))
            self.assertEqual(response.status_code, 200)
            self.assertContains(response, 'MetroBoutiqueConnect')
            self.assertContains(response, 'name="viewport"')
            self.assertContains(response, '/static/css/main.css')
            self.assertContains(response, '/static/js/main.js')

        home_response = self.client.get(reverse('core:home'))
        self.assertContains(home_response, escape(self.category.name))
        self.assertContains(home_response, escape(self.product.name))

    def test_contact_inquiry_main_success_path(self):
        payload = {
            'name': 'Aarav Mehta',
            'email': 'aarav@example.com',
            'inquiry_type': StoreInquiry.InquiryType.STYLING,
            'subject': 'Blazer sizing inquiry',
            'message': 'Could you share chest measurements for size M and L?',
        }
        response = self.client.post(reverse('core:contact'), data=payload, follow=True)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(StoreInquiry.objects.count(), 1)
        inquiry = StoreInquiry.objects.first()
        self.assertEqual(inquiry.email, 'aarav@example.com')
        self.assertContains(response, 'received by our MetroBoutiqueConnect team')

    def test_contact_inquiry_rejects_invalid_and_missing_inputs(self):
        invalid_payload = {
            'name': 'A',
            'email': 'not-an-email',
            'inquiry_type': StoreInquiry.InquiryType.GENERAL,
            'subject': 'Hi',
            'message': 'Short',
        }
        response = self.client.post(reverse('core:contact'), data=invalid_payload)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(StoreInquiry.objects.count(), 0)
        form = response.context['form']
        self.assertTrue(form.errors)
        self.assertIn('name', form.errors)
        self.assertIn('email', form.errors)
        self.assertIn('subject', form.errors)
        self.assertIn('message', form.errors)

    def test_unknown_route_returns_404(self):
        response = self.client.get('/non-existent-boutique-route/')
        self.assertEqual(response.status_code, 404)
        self.assertContains(response, '404 Not Found', status_code=404)

    def test_favicon_route_does_not_404(self):
        response = self.client.get('/favicon.ico')
        self.assertIn(response.status_code, {200, 302})

    def test_seed_week1_command_is_idempotent(self):
        call_command('seed_week1')
        first_counts = (
            Category.objects.count(),
            Product.objects.count(),
            ProductVariant.objects.count(),
            Promotion.objects.count(),
        )
        call_command('seed_week1')
        second_counts = (
            Category.objects.count(),
            Product.objects.count(),
            ProductVariant.objects.count(),
            Promotion.objects.count(),
        )
        self.assertEqual(first_counts, second_counts)
        self.assertGreaterEqual(first_counts[0], 6)

    def test_public_pages_contain_no_broken_internal_links(self):
        call_command('seed_week2')
        public_paths = [
            reverse('core:home'),
            reverse('core:about'),
            reverse('core:costumes'),
            reverse('core:wigs'),
            reverse('core:lingerie'),
            reverse('core:accessories'),
            reverse('core:shoes'),
            reverse('core:store_info'),
            reverse('core:contact'),
            reverse('categories:list'),
            reverse('products:list'),
            reverse('variants:list'),
            reverse('promotions:list'),
            reverse('cart:index'),
            reverse('accounts:roles'),
            reverse('accounts:login'),
            reverse('accounts:register'),
        ]
        discovered_links = set()
        for path in public_paths:
            resp = self.client.get(path)
            self.assertEqual(resp.status_code, 200, msg=f'Failed loading {path}')
            html = resp.content.decode('utf-8')
            for href in re.findall(r'href="(/[^"]*)"', html):
                if not href.startswith('/static/') and not href.startswith('/media/') and not href.startswith('/admin/'):
                    discovered_links.add(href.split('#')[0])

        for link in discovered_links:
            resp = self.client.get(link)
            self.assertIn(
                resp.status_code,
                {200, 302},
                msg=f'Broken internal link {link} returned {resp.status_code}',
            )


class Week2PublicStorefrontTests(TestCase):
    def setUp(self):
        self.customer = User.objects.create_user(
            username='week2_shopper',
            email='shopper2@example.com',
            password='Password!2026',
            role=User.Role.CUSTOMER,
        )
        self.staff = User.objects.create_user(
            username='week2_staff',
            email='staff2@example.com',
            password='Password!2026',
            role=User.Role.STAFF,
        )

    def test_seed_week2_command_is_idempotent_and_static_assets_exist(self):
        call_command('seed_week2')
        first_counts = (
            Category.objects.count(),
            Product.objects.count(),
            ProductVariant.objects.count(),
        )
        call_command('seed_week2')
        second_counts = (
            Category.objects.count(),
            Product.objects.count(),
            ProductVariant.objects.count(),
        )
        self.assertEqual(first_counts, second_counts)
        self.assertEqual(Category.objects.filter(slug__in=[c['slug'] for c in WEEK2_CATEGORIES]).count(), 5)
        self.assertGreaterEqual(Product.objects.count(), 10)

        static_root = Path(settings.BASE_DIR) / 'static'
        self.assertTrue((static_root / STORE_INFO['hero_image']).is_file())
        self.assertTrue((static_root / STORE_INFO['interior_image']).is_file())
        for cat in WEEK2_CATEGORIES:
            self.assertTrue((static_root / cat['static_image']).is_file(), msg=f"Missing {cat['static_image']}")

    def test_all_week2_public_pages_render_layout_search_account_and_category_links(self):
        call_command('seed_week2')
        pages = [
            ('core:home', 'MetroBoutiqueConnect'),
            ('core:about', 'About MetroBoutiqueConnect'),
            ('core:costumes', 'Costumes'),
            ('core:wigs', 'Wigs'),
            ('core:lingerie', 'Lingerie'),
            ('core:accessories', 'Accessories'),
            ('core:shoes', 'Shoes'),
            ('core:store_info', 'Store Information'),
            ('core:contact', 'Contact MetroBoutiqueConnect'),
        ]
        for route_name, expected_heading in pages:
            resp = self.client.get(reverse(route_name))
            self.assertEqual(resp.status_code, 200, msg=f'{route_name} returned {resp.status_code}')
            self.assertContains(resp, expected_heading)
            self.assertContains(resp, 'action="/products/"')
            self.assertContains(resp, reverse('accounts:register'))
            self.assertContains(resp, reverse('accounts:login'))
            self.assertContains(resp, 'data-nav-toggle')
            for cat in WEEK2_CATEGORIES:
                self.assertContains(resp, reverse(cat['url_name']))

    def test_category_pages_link_to_category_listings_and_product_details(self):
        call_command('seed_week2')
        for cat in WEEK2_CATEGORIES:
            resp = self.client.get(reverse(cat['url_name']))
            self.assertEqual(resp.status_code, 200)
            db_cat = Category.objects.get(slug=cat['slug'])
            self.assertContains(resp, db_cat.get_absolute_url())
            self.assertContains(resp, f"{reverse('products:list')}?category={cat['slug']}")
            first_product = db_cat.products.filter(is_active=True).first()
            self.assertIsNotNone(first_product)
            self.assertContains(resp, first_product.get_absolute_url())
            self.assertContains(resp, escape(first_product.name))

    def test_category_showcase_renders_gracefully_even_when_unseeded(self):
        for cat in WEEK2_CATEGORIES:
            resp = self.client.get(reverse(cat['url_name']))
            self.assertEqual(resp.status_code, 200)
            self.assertContains(resp, cat['name'])
            self.assertContains(resp, 'Arrivals Coming Soon')

    def test_header_search_and_invalid_catalog_queries(self):
        call_command('seed_week2')
        # Valid header search finds matching item
        match_resp = self.client.get(reverse('products:list'), data={'q': 'Opera Cape'})
        self.assertEqual(match_resp.status_code, 200)
        self.assertContains(match_resp, 'Velvet Masquerade Opera Cape')

        # Whitespace-only query gracefully displays all active products
        blank_resp = self.client.get(reverse('products:list'), data={'q': '   '})
        self.assertEqual(blank_resp.status_code, 200)
        self.assertGreaterEqual(blank_resp.context['products'].count(), 10)

        # Unmatched query and invalid category slug do not crash
        no_match = self.client.get(
            reverse('products:list'),
            data={'q': 'NonExistentItemXYZ', 'category': 'no-such-category'},
        )
        self.assertEqual(no_match.status_code, 200)
        self.assertContains(no_match, 'No Matching Products')

    def test_storefront_account_links_for_guest_customer_and_staff(self):
        # Guest sees Sign In & Register, not Staff Portal
        guest_home = self.client.get(reverse('core:home'))
        self.assertContains(guest_home, reverse('accounts:login'))
        self.assertContains(guest_home, reverse('accounts:register'))
        self.assertNotContains(guest_home, reverse('administration:dashboard'))

        # Logged-in customer sees Profile/Wishlist/Orders, not Staff Portal
        self.client.force_login(self.customer)
        cust_home = self.client.get(reverse('core:home'))
        self.assertEqual(cust_home.status_code, 200)
        self.assertContains(cust_home, reverse('accounts:profile'))
        self.assertContains(cust_home, reverse('wishlist:index'))
        self.assertContains(cust_home, reverse('orders:list'))
        self.assertNotContains(cust_home, reverse('administration:dashboard'))

        # Staff user sees Staff Portal
        self.client.force_login(self.staff)
        staff_home = self.client.get(reverse('core:home'))
        self.assertEqual(staff_home.status_code, 200)
        self.assertContains(staff_home, reverse('administration:dashboard'))

    def test_inactive_category_hides_merchandise_across_public_views(self):
        call_command('seed_week2')
        wigs_cat = Category.objects.get(slug='wigs')
        wigs_cat.is_active = False
        wigs_cat.save()

        # Public showcase avoids leaking inactive products
        wigs_page = self.client.get(reverse('core:wigs'))
        self.assertEqual(wigs_page.status_code, 200)
        self.assertContains(wigs_page, 'Collection Is Refreshing')
        self.assertNotContains(wigs_page, 'Silk-Lace Espresso Wave Wig')

        # Category detail and product detail return 404 when category is inactive
        self.assertEqual(self.client.get(wigs_cat.get_absolute_url()).status_code, 404)
        wig_product = Product.objects.get(sku='MBC-WIG-201')
        self.assertEqual(self.client.get(wig_product.get_absolute_url()).status_code, 404)

    def test_authenticated_contact_inquiry_links_user_and_prepopulates_form(self):
        self.client.force_login(self.customer)
        get_resp = self.client.get(reverse('core:contact'))
        self.assertEqual(get_resp.status_code, 200)
        self.assertEqual(get_resp.context['form'].initial['email'], self.customer.email)

        post_resp = self.client.post(
            reverse('core:contact'),
            data={
                'name': 'Week Two Shopper',
                'email': self.customer.email,
                'inquiry_type': StoreInquiry.InquiryType.ORDER,
                'subject': 'Showroom fitting time',
                'message': 'Can I book a costume fitting slot on Saturday afternoon?',
            },
            follow=True,
        )
        self.assertEqual(post_resp.status_code, 200)
        inquiry = StoreInquiry.objects.get(subject='Showroom fitting time')
        self.assertEqual(inquiry.user, self.customer)

    def test_css_contains_responsive_desktop_and_mobile_breakpoints(self):
        css_path = Path(settings.BASE_DIR) / 'static' / 'css' / 'main.css'
        css_text = css_path.read_text(encoding='utf-8')
        self.assertIn('@media (max-width: 960px)', css_text)
        self.assertIn('@media (max-width: 600px)', css_text)
        self.assertIn('.nav-panel.is-open', css_text)
        self.assertIn('.nav-search-form', css_text)
