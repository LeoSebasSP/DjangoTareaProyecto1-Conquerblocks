from django.db import models

from .stockMovement_model import StockMovement
from .product_model import Product

class StockMovementDetail(models.Model):
    stock_movement = models.ForeignKey(StockMovement, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.IntegerField()

    class Meta:
        unique_together = ('stock_movement', 'product')