from django.conf import settings
from django.db import models


class WishlistItem(models.Model):
    """Saved fashion items per customer account."""

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='wishlist_items',
    )
    product = models.ForeignKey(
        'products.Product',
        on_delete=models.CASCADE,
        related_name='wishlisted_by',
    )
    added_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-added_at']
        unique_together = ('user', 'product')

    def __str__(self) -> str:
        return f'{self.user.username} -> {self.product.name}'
