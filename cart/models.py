from django.conf import settings
from django.db import models


class CartItem(models.Model):
    """Shopping bag item linked to a user or anonymous session."""

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='cart_items',
    )
    session_key = models.CharField(max_length=40, blank=True, db_index=True)
    variant = models.ForeignKey(
        'variants.ProductVariant',
        on_delete=models.CASCADE,
        related_name='cart_items',
    )
    quantity = models.PositiveIntegerField(default=1)
    added_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-added_at']

    @property
    def line_total(self):
        return self.variant.effective_price * self.quantity

    def __str__(self) -> str:
        return f'{self.variant.sku_code} x {self.quantity}'
