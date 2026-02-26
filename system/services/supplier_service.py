from system.models.supplier_model import Supplier
from .generic_service import GenericService

class SupplierService(GenericService[Supplier]):
    model = Supplier

    # Metodos especificos
    def getAllActive(self):
        return self.model.objects.filter(is_active=True)
    
    def getAllInactive(self):
        return self.model.objects.filter(is_active=False)
    
    def activateSupplier(self, supplier_id):
        supplier = self.getById(supplier_id)
        supplier.is_active = True
        supplier.save()
        return supplier

    def deactivateSupplier(self, supplier_id):
        supplier = self.getById(supplier_id)
        supplier.is_active = False
        supplier.save()
        return supplier