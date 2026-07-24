from django.conf import settings
from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)

    class Meta:
        verbose_name_plural = 'Categories'
        ordering = ['name']

    def __str__(self):
        return self.name


class Product(models.Model):
    class Unit(models.TextChoices):
        PIECE = 'PIECE', 'Piece'
        KG = 'KG', 'Kilogram'
        GRAM = 'GRAM', 'Gram'
        LITER = 'LITER', 'Liter'
        PACK = 'PACK', 'Pack'
        BOX = 'BOX', 'Box'

    name = models.CharField(max_length=150)
    sku = models.CharField('SKU / Barcode', max_length=64, unique=True)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True, related_name='products')
    unit = models.CharField(max_length=10, choices=Unit.choices, default=Unit.PIECE)
    cost_price = models.DecimalField(max_digits=10, decimal_places=2, help_text='Price paid per unit when purchasing.')
    selling_price = models.DecimalField(max_digits=10, decimal_places=2, help_text='Price charged per unit when selling.')
    quantity_in_stock = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    reorder_level = models.DecimalField(
        max_digits=10, decimal_places=2, default=10,
        help_text='Stock at or below this level triggers a low-stock alert.',
    )
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return f'{self.name} ({self.sku})'

    @property
    def is_low_stock(self):
        return self.quantity_in_stock <= self.reorder_level

    @property
    def stock_value(self):
        return self.quantity_in_stock * self.cost_price
