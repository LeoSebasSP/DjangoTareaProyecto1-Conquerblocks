from django.db import models

from .warehouse_model import Warehouse

class StockMovement(models.Model):
    MOVEMENT_TYPES = [
        ('PUR', 'Purchase'),   # Proveedor -> Almacén
        ('SAL', 'Sale'),   # Almacén -> Ventas
        ('TRA', 'Transfer'),    # Almacén A -> Almacén B
    ]

    origin_warehouse = models.ForeignKey(Warehouse, on_delete=models.CASCADE, related_name='outgoing_movements', null=True, blank=True)
    destination_warehouse = models.ForeignKey(Warehouse, on_delete=models.CASCADE, related_name='incoming_movements', null=True, blank=True)
    movement_type = models.CharField(max_length=3, choices=MOVEMENT_TYPES)
    timestamp = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.get_movement_type_display()} - {self.destination_warehouse.name if self.destination_warehouse else 'No destination'} ({self.timestamp.strftime('%Y-%m-%d %H:%M:%S')})"