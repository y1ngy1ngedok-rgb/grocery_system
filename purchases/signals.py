from django.db.models import F
from django.db.models.signals import post_delete, post_save
from django.dispatch import receiver

from inventory.models import Product

from .models import PurchaseItem


@receiver(post_save, sender=PurchaseItem)
def increase_stock_on_purchase(sender, instance, created, **kwargs):
    """A newly recorded purchase line item adds stock for that product."""
    if created:
        Product.objects.filter(pk=instance.product_id).update(
            quantity_in_stock=F('quantity_in_stock') + instance.quantity
        )


@receiver(post_delete, sender=PurchaseItem)
def reverse_stock_on_purchase_delete(sender, instance, **kwargs):
    """Removing a purchase line item reverses the stock it had added."""
    Product.objects.filter(pk=instance.product_id).update(
        quantity_in_stock=F('quantity_in_stock') - instance.quantity
    )
