import io
import tempfile

from django.contrib.auth import get_user_model
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase, override_settings
from django.urls import reverse
from django.utils.html import escape
from PIL import Image

from .models import Category

User = get_user_model()


def _make_category_image() -> SimpleUploadedFile:
    buf = io.BytesIO()
    Image.new('RGB', (48, 32), color=(40, 40, 45)).save(buf, format='PNG')
    return SimpleUploadedFile('banner.png', buf.getvalue(), content_type='image/png')


class CategoryAndPermissionTests(TestCase):
    def setUp(self):
        self.customer = User.objects.create_user(
            username='cust1',
            email='cust1@example.com',
            password='Password!2026',
            role=User.Role.CUSTOMER,
        )
        self.staff = User.objects.create_user(
            username='staff1',
            email='staff1@example.com',
            password='Password!2026',
            role=User.Role.STAFF,
        )
        self.active_group = Category.objects.create(
            name="Men's Denim",
            department=Category.Department.MEN,
            tagline='Selvedge jackets and tapered fits',
            description='Modern denim essentials engineered for everyday durability.',
            is_active=True,
        )
        self.hidden_group = Category.objects.create(
            name='Archived Capsule',
            department=Category.Department.WOMEN,
            description='Hidden seasonal archive not shown in public storefront.',
            is_active=False,
        )

    def test_public_list_filters_and_hides_inactive_categories(self):
        list_resp = self.client.get(reverse('categories:list'))
        self.assertEqual(list_resp.status_code, 200)
        self.assertContains(list_resp, escape(self.active_group.name))
        self.assertNotContains(list_resp, escape(self.hidden_group.name))

        filtered = self.client.get(
            reverse('categories:list'),
            data={'department': Category.Department.WOMEN},
        )
        self.assertEqual(filtered.status_code, 200)
        self.assertEqual(list(filtered.context['categories']), [])
        self.assertContains(filtered, 'No Matching Fashion Groups')

        filtered_men = self.client.get(
            reverse('categories:list'),
            data={'department': Category.Department.MEN, 'q': 'Denim'},
        )
        self.assertEqual(filtered_men.status_code, 200)
        self.assertEqual(list(filtered_men.context['categories']), [self.active_group])

        hidden_detail = self.client.get(
            reverse('categories:detail', kwargs={'slug': self.hidden_group.slug})
        )
        self.assertEqual(hidden_detail.status_code, 404)

    def test_category_management_permissions_for_anonymous_customer_and_staff(self):
        protected_urls = [
            reverse('categories:manage'),
            reverse('categories:create'),
            reverse('categories:edit', kwargs={'slug': self.active_group.slug}),
        ]
        # Anonymous -> redirect to login
        for url in protected_urls:
            resp = self.client.get(url)
            self.assertEqual(resp.status_code, 302)
            self.assertIn(reverse('accounts:login'), resp.url)

        # Customer -> 403 Forbidden
        self.client.force_login(self.customer)
        for url in protected_urls:
            resp = self.client.get(url)
            self.assertEqual(resp.status_code, 403)
            self.assertContains(resp, 'Permission Required', status_code=403)

        # Staff -> 200 OK
        self.client.force_login(self.staff)
        for url in protected_urls:
            resp = self.client.get(url)
            self.assertEqual(resp.status_code, 200)

    def test_staff_create_and_edit_category_with_media_upload(self):
        self.client.force_login(self.staff)
        with tempfile.TemporaryDirectory() as tmp_media:
            with override_settings(MEDIA_ROOT=tmp_media):
                create_resp = self.client.post(
                    reverse('categories:create'),
                    data={
                        'name': 'Resort Footwear',
                        'department': Category.Department.FOOTWEAR,
                        'tagline': 'Leather slides and woven espadrilles',
                        'description': 'Handcrafted warm-weather footwear designed for city strolls.',
                        'image': _make_category_image(),
                        'display_order': 4,
                        'is_active': True,
                    },
                )
                self.assertRedirects(create_resp, reverse('categories:manage'))
                created = Category.objects.get(name='Resort Footwear')
                self.assertEqual(created.slug, 'resort-footwear')
                self.assertTrue(bool(created.image.name))

                edit_resp = self.client.post(
                    reverse('categories:edit', kwargs={'slug': created.slug}),
                    data={
                        'name': 'Resort Footwear Edit',
                        'department': Category.Department.FOOTWEAR,
                        'tagline': 'Updated tagline',
                        'description': 'Updated detailed footwear description for testing.',
                        'display_order': 2,
                        'is_active': True,
                    },
                )
                self.assertRedirects(edit_resp, reverse('categories:manage'))
                created.refresh_from_db()
                self.assertEqual(created.name, 'Resort Footwear Edit')
                self.assertEqual(created.display_order, 2)

    def test_category_form_rejects_invalid_and_duplicate_inputs(self):
        self.client.force_login(self.staff)
        resp = self.client.post(
            reverse('categories:create'),
            data={
                'name': 'X',
                'department': Category.Department.MEN,
                'tagline': '',
                'description': 'Too short',
                'display_order': 0,
            },
        )
        self.assertEqual(resp.status_code, 200)
        form = resp.context['form']
        self.assertIn('name', form.errors)
        self.assertIn('description', form.errors)

        dup_resp = self.client.post(
            reverse('categories:create'),
            data={
                'name': "men's denim",
                'department': Category.Department.MEN,
                'description': 'Duplicate name should be rejected cleanly.',
                'display_order': 1,
            },
        )
        self.assertEqual(dup_resp.status_code, 200)
        self.assertIn('name', dup_resp.context['form'].errors)
