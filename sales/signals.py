from django.db.models import F
from django.db.models.signals import post_delete, post_save
from django.dispatch import receiver

from inventory.models import Product

from .models import SaleItem


@receiver(post_save, sender=SaleItem)
def decrease_stock_on_sale(sender, instance, created, **kwargs):
    """A newly recorded sale line item deducts stock for that product."""
    if created:
        Product.objects.filter(pk=instance.product_id).update(
            quantity_in_stock=F('quantity_in_stock') - instance.quantity
        )


@receiver(post_delete, sender=SaleItem)
def restore_stock_on_sale_delete(sender, instance, **kwargs):
    """Removing a sale line item (e.g. a refund/void) restores the stock."""
    Product.objects.filter(pk=instance.product_id).update(
        quantity_in_stock=F('quantity_in_stock') + instance.quantity
    )
