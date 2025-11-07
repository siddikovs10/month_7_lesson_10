from django.contrib import admin
from .models import Product
from unfold.admin import ModelAdmin

@admin.register(Product)
class ProductAdmin(ModelAdmin):
    list_display = ('id', 'name', 'price', 'description')
    search_fields = ('name', 'description')
    list_display_links = ('id', 'name')
    list_filter = ('price', )
