from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """Custom user supporting customer, store staff, and store admin roles."""

    class Role(models.TextChoices):
        CUSTOMER = 'customer', 'Customer'
        STAFF = 'staff', 'Store Staff'
        ADMIN = 'admin', 'Store Admin'

    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.CUSTOMER,
    )
    phone = models.CharField(max_length=20, blank=True)
    city = models.CharField(max_length=100, blank=True)
    bio = models.TextField(blank=True)
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)

    class Meta:
        ordering = ['username']

    def save(self, *args, **kwargs):
        # Keep Django's built-in staff/superuser flags aligned with domain roles.
        if self.is_superuser:
            self.role = self.Role.ADMIN
            self.is_staff = True
        elif self.role in {self.Role.STAFF, self.Role.ADMIN}:
            self.is_staff = True
        else:
            self.is_staff = False
        super().save(*args, **kwargs)

    @property
    def is_customer(self) -> bool:
        return self.role == self.Role.CUSTOMER and not self.is_superuser

    @property
    def is_staff_member(self) -> bool:
        return self.is_superuser or self.is_staff or self.role in {
            self.Role.STAFF,
            self.Role.ADMIN,
        }

    @property
    def is_admin_role(self) -> bool:
        return self.is_superuser or self.role == self.Role.ADMIN

    def __str__(self) -> str:
        return f'{self.username} ({self.get_role_display()})'
