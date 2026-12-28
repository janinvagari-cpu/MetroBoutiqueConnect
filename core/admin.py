from django.contrib import admin

from .models import StoreInquiry


@admin.register(StoreInquiry)
class StoreInquiryAdmin(admin.ModelAdmin):
    list_display = ('subject', 'name', 'email', 'inquiry_type', 'created_at')
    list_filter = ('inquiry_type', 'created_at')
    search_fields = ('subject', 'name', 'email', 'message')
