from django.contrib import admin

from .models import Category, Product


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'sku', 'category', 'quantity_in_stock', 'reorder_level', 'selling_price', 'is_active')
    list_filter = ('category', 'is_active', 'unit')
    search_fields = ('name', 'sku')
