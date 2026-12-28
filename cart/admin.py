from django.contrib import admin

from .models import CartItem


@admin.register(CartItem)
class CartItemAdmin(admin.ModelAdmin):
    list_display = ('variant', 'user', 'session_key', 'quantity', 'added_at')
    search_fields = ('variant__sku_code', 'user__username')
