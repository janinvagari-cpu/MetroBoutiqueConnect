from django.conf import settings
from django.db import models


class StoreInquiry(models.Model):
    """Visitor and customer inquiry captured on the store contact page."""

    class InquiryType(models.TextChoices):
        GENERAL = 'general', 'General Store Inquiry'
        STYLING = 'styling', 'Personal Styling Request'
        ORDER = 'order', 'Boutique / Bulk Order'
        SUPPORT = 'support', 'Account & Technical Help'

    name = models.CharField(max_length=120)
    email = models.EmailField()
    inquiry_type = models.CharField(
        max_length=20,
        choices=InquiryType.choices,
        default=InquiryType.GENERAL,
    )
    subject = models.CharField(max_length=160)
    message = models.TextField()
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='inquiries',
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = 'Store Inquiries'

    def __str__(self) -> str:
        return f'{self.subject} ({self.email})'
