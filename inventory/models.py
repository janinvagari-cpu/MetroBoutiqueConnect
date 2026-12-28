from django.db import models


class InventoryRecord(models.Model):
    """Stock tracking per product variant."""

    variant = models.OneToOneField(
        'variants.ProductVariant',
        on_delete=models.CASCADE,
        related_name='inventory',
    )
    quantity_on_hand = models.PositiveIntegerField(default=0)
    reorder_level = models.PositiveIntegerField(default=5)
    warehouse_location = models.CharField(max_length=80, default='Main Boutique Floor')
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['variant__product__name', 'variant__size']

    @property
    def is_low_stock(self) -> bool:
        return self.quantity_on_hand <= self.reorder_level

    def __str__(self) -> str:
        return f'{self.variant.sku_code}: {self.quantity_on_hand} units'
