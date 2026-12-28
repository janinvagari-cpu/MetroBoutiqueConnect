from django.db import models
from django.urls import reverse
from django.utils.text import slugify


class Category(models.Model):
    """Fashion product group / category model."""

    class Department(models.TextChoices):
        COSTUMES = 'costumes', 'Costumes & Atelier'
        WIGS = 'wigs', 'Wigs & Hair Couture'
        LINGERIE = 'lingerie', 'Lingerie & Loungewear'
        ACCESSORIES = 'accessories', 'Accessories & Bags'
        FOOTWEAR = 'footwear', 'Shoes & Footwear'
        WOMEN = 'women', "Women's Fashion"
        MEN = 'men', "Men's Fashion"
        KIDS = 'kids', 'Kids & Youth'
        ETHNIC = 'ethnic', 'Ethnic & Occasion'

    name = models.CharField(max_length=120, unique=True)
    slug = models.SlugField(max_length=140, unique=True, blank=True)
    department = models.CharField(
        max_length=30,
        choices=Department.choices,
        default=Department.WOMEN,
    )
    tagline = models.CharField(max_length=180, blank=True)
    description = models.TextField()
    image = models.ImageField(upload_to='categories/', blank=True, null=True)
    display_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['display_order', 'name']
        verbose_name_plural = 'Categories'

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.name) or 'category'
            slug = base_slug
            counter = 1
            while Category.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f'{base_slug}-{counter}'
                counter += 1
            self.slug = slug
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('categories:detail', kwargs={'slug': self.slug})

    def __str__(self) -> str:
        return self.name
