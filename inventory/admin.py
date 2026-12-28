from django.contrib import admin

from .models import InventoryRecord


@admin.register(InventoryRecord)
class InventoryRecordAdmin(admin.ModelAdmin):
    list_display = ('variant', 'quantity_on_hand', 'reorder_level', 'warehouse_location', 'updated_at')
    search_fields = ('variant__sku_code', 'variant__product__name', 'warehouse_location')
