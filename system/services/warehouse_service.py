from system.models.warehouse_model import Warehouse
from .generic_service import GenericService

class WarehouseService(GenericService[Warehouse]):
    model = Warehouse

    # Metodos especificos
    def getAllActive(self):
        return self.model.objects.filter(is_active=True)
    
    def getAllInactive(self):
        return self.model.objects.filter(is_active=False)
    
    def activateWarehouse(self, warehouse_id):
        warehouse = self.getById(warehouse_id)
        warehouse.is_active = True
        warehouse.save()
        return warehouse

    def deactivateWarehouse(self, warehouse_id):
        warehouse = self.getById(warehouse_id)
        warehouse.is_active = False
        warehouse.save()
        return warehouse