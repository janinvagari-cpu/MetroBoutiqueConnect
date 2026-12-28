from django import template

from core.storefront_data import get_category_image_url, get_product_image_url

register = template.Library()


@register.simple_tag
def category_img(category):
    """Return uploaded media image or curated static fashion image for a Category."""
    return get_category_image_url(category)


@register.simple_tag
def product_img(product):
    """Return uploaded media image or fallback fashion image for a Product."""
    return get_product_image_url(product)
