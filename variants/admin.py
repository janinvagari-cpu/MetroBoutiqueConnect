from django.contrib import admin

from .models import ProductVariant


@admin.register(ProductVariant)
class ProductVariantAdmin(admin.ModelAdmin):
    list_display = ('sku_code', 'product', 'size', 'color_name', 'price_adjustment', 'is_active')
    list_filter = ('size', 'is_active')
    search_fields = ('sku_code', 'product__name', 'color_name')
