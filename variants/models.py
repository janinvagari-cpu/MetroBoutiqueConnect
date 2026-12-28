from django.db import models


class ProductVariant(models.Model):
    """Size and color variant tied to a catalog product."""

    product = models.ForeignKey(
        'products.Product',
        on_delete=models.CASCADE,
        related_name='variants',
    )
    size = models.CharField(max_length=20)
    color_name = models.CharField(max_length=50)
    color_hex = models.CharField(max_length=7, default='#1F2937')
    sku_code = models.CharField(max_length=60, unique=True)
    price_adjustment = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['product__name', 'size', 'color_name']
        unique_together = ('product', 'size', 'color_name')

    @property
    def effective_price(self):
        return self.product.base_price + self.price_adjustment

    def __str__(self) -> str:
        return f'{self.product.name} - {self.size} / {self.color_name}'
