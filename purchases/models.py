from django.conf import settings
from django.db import models

from inventory.models import Product


class Purchase(models.Model):
    """A stock purchase from a supplier. Saving items increases inventory."""

    supplier_name = models.CharField(max_length=150, blank=True)
    purchased_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name='purchases')
    purchase_date = models.DateTimeField(auto_now_add=True)
    notes = models.TextField(blank=True)

    class Meta:
        ordering = ['-purchase_date']

    def __str__(self):
        return f'Purchase #{self.pk} - {self.supplier_name or "Unknown supplier"}'

    @property
    def total_cost(self):
        return sum((item.line_total for item in self.items.all()), start=0)


class PurchaseItem(models.Model):
    purchase = models.ForeignKey(Purchase, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.PROTECT, related_name='purchase_items')
    quantity = models.DecimalField(max_digits=10, decimal_places=2)
    unit_cost = models.DecimalField(max_digits=10, decimal_places=2, help_text='Cost per unit for this purchase.')

    class Meta:
        unique_together = ('purchase', 'product')

    def __str__(self):
        return f'{self.quantity} x {self.product.name}'

    @property
    def line_total(self):
        return self.quantity * self.unit_cost
