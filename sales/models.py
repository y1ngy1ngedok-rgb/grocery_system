from django.conf import settings
from django.db import models

from inventory.models import Product


class Sale(models.Model):
    """A sales transaction. Saving items decreases inventory automatically."""

    customer_name = models.CharField(max_length=150, blank=True, help_text='Optional, for walk-in customers leave blank.')
    sold_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name='sales')
    sale_date = models.DateTimeField(auto_now_add=True)
    notes = models.TextField(blank=True)

    class Meta:
        ordering = ['-sale_date']

    def __str__(self):
        return f'Sale #{self.pk} - {self.sale_date:%Y-%m-%d %H:%M}'

    @property
    def total_amount(self):
        return sum((item.line_total for item in self.items.all()), start=0)


class SaleItem(models.Model):
    sale = models.ForeignKey(Sale, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.PROTECT, related_name='sale_items')
    quantity = models.DecimalField(max_digits=10, decimal_places=2)
    unit_price = models.DecimalField(max_digits=10, decimal_places=2, help_text='Price charged per unit for this sale.')

    class Meta:
        unique_together = ('sale', 'product')

    def __str__(self):
        return f'{self.quantity} x {self.product.name}'

    @property
    def line_total(self):
        return self.quantity * self.unit_price
