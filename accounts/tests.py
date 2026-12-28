import io
import tempfile

from django.contrib.auth import get_user_model
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase, override_settings
from django.urls import reverse
from PIL import Image

User = get_user_model()


def _make_test_png(name: str = 'avatar.png', size=(32, 32)) -> SimpleUploadedFile:
    buf = io.BytesIO()
    Image.new('RGB', size, color=(156, 95, 52)).save(buf, format='PNG')
    return SimpleUploadedFile(name, buf.getvalue(), content_type='image/png')


class AccountsAndRolesTests(TestCase):
    def setUp(self):
        self.customer_password = 'CustomerPass!2026'
        self.staff_password = 'StaffPass!2026'

    def test_customer_registration_success_and_privilege_escalation_blocked(self):
        payload = {
            'username': 'riya_shopper',
            'first_name': 'Riya',
            'last_name': 'Patel',
            'email': 'riya@example.com',
            'phone': '9876543210',
            'password1': self.customer_password,
            'password2': self.customer_password,
            # Attempt to spoof privileged fields via POST
            'role': User.Role.ADMIN,
            'is_staff': 'true',
            'is_superuser': 'true',
        }
        response = self.client.post(reverse('accounts:register'), data=payload)
        self.assertRedirects(response, reverse('accounts:profile'))

        created = User.objects.get(username='riya_shopper')
        self.assertEqual(created.role, User.Role.CUSTOMER)
        self.assertFalse(created.is_staff)
        self.assertFalse(created.is_superuser)
        self.assertTrue(created.is_customer)
        self.assertFalse(created.is_staff_member)

    def test_registration_rejects_missing_or_duplicate_email_and_password_mismatch(self):
        User.objects.create_user(
            username='existing_user',
            email='taken@example.com',
            password=self.customer_password,
        )
        bad_payload = {
            'username': 'new_user',
            'first_name': '',
            'last_name': 'Shah',
            'email': 'TAKEN@example.com',
            'password1': self.customer_password,
            'password2': 'DifferentPass!2026',
        }
        response = self.client.post(reverse('accounts:register'), data=bad_payload)
        self.assertEqual(response.status_code, 200)
        form = response.context['form']
        self.assertIn('first_name', form.errors)
        self.assertIn('email', form.errors)
        self.assertIn('password2', form.errors)
        self.assertFalse(User.objects.filter(username='new_user').exists())

    def test_login_and_post_only_logout(self):
        user = User.objects.create_user(
            username='login_tester',
            email='login@example.com',
            password=self.customer_password,
        )
        # Invalid password rejected
        bad_login = self.client.post(
            reverse('accounts:login'),
            data={'username': user.username, 'password': 'WrongPassword!'},
        )
        self.assertEqual(bad_login.status_code, 200)
        self.assertFalse(bad_login.wsgi_request.user.is_authenticated)

        # Valid login redirects to home
        ok_login = self.client.post(
            reverse('accounts:login'),
            data={'username': user.username, 'password': self.customer_password},
        )
        self.assertRedirects(ok_login, reverse('core:home'))

        # GET logout rejected with 405; POST logout succeeds
        get_logout = self.client.get(reverse('accounts:logout'))
        self.assertEqual(get_logout.status_code, 405)

        post_logout = self.client.post(reverse('accounts:logout'))
        self.assertRedirects(post_logout, reverse('core:home'))
        profile_after_logout = self.client.get(reverse('accounts:profile'))
        self.assertEqual(profile_after_logout.status_code, 302)

    def test_profile_requires_login_and_supports_avatar_upload(self):
        anon_resp = self.client.get(reverse('accounts:profile'))
        self.assertEqual(anon_resp.status_code, 302)

        user = User.objects.create_user(
            username='profile_user',
            email='profile@example.com',
            password=self.customer_password,
        )
        self.client.force_login(user)

        with tempfile.TemporaryDirectory() as tmp_media:
            with override_settings(MEDIA_ROOT=tmp_media):
                avatar_file = _make_test_png('profile_pic.png')
                resp = self.client.post(
                    reverse('accounts:profile'),
                    data={
                        'first_name': 'Meera',
                        'last_name': 'Desai',
                        'email': 'meera@example.com',
                        'phone': '9123456780',
                        'city': 'Ahmedabad',
                        'bio': 'Curated linen enthusiast.',
                        'avatar': avatar_file,
                    },
                )
                self.assertRedirects(resp, reverse('accounts:profile'))
                user.refresh_from_db()
                self.assertEqual(user.city, 'Ahmedabad')
                self.assertTrue(bool(user.avatar.name))

                # Reject non-image avatar upload
                bad_avatar = SimpleUploadedFile('bad.txt', b'not an image', content_type='text/plain')
                bad_resp = self.client.post(
                    reverse('accounts:profile'),
                    data={
                        'first_name': 'Meera',
                        'last_name': 'Desai',
                        'email': 'meera@example.com',
                        'avatar': bad_avatar,
                    },
                )
                self.assertEqual(bad_resp.status_code, 200)
                self.assertIn('avatar', bad_resp.context['form'].errors)

    def test_staff_and_admin_role_synchronization(self):
        staff_user = User.objects.create_user(
            username='store_staff',
            email='staff@example.com',
            password=self.staff_password,
            role=User.Role.STAFF,
        )
        self.assertTrue(staff_user.is_staff)
        self.assertTrue(staff_user.is_staff_member)
        self.assertFalse(staff_user.is_admin_role)

        admin_user = User.objects.create_superuser(
            username='store_admin',
            email='admin@example.com',
            password=self.staff_password,
        )
        self.assertEqual(admin_user.role, User.Role.ADMIN)
        self.assertTrue(admin_user.is_staff_member)
        self.assertTrue(admin_user.is_admin_role)
