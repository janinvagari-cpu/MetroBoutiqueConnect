from django.db import models


class Promotion(models.Model):
    """Seasonal fashion campaign and coupon code metadata."""

    title = models.CharField(max_length=140)
    code = models.CharField(max_length=30, unique=True)
    discount_percent = models.PositiveSmallIntegerField()
    description = models.TextField(blank=True)
    start_date = models.DateField()
    end_date = models.DateField()
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['-start_date', 'title']

    def __str__(self) -> str:
        return f'{self.code} ({self.discount_percent}% OFF)'
