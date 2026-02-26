from system.models.stockMovement_model import StockMovement
from .generic_service import GenericService

class StockMovementService(GenericService[StockMovement]):
    model = StockMovement

    # Metodos especificos
    def getAllActive(self):
        return self.model.objects.filter(is_active=True)
    
    def getAllInactive(self):
        return self.model.objects.filter(is_active=False)
    
    def activateStockMovement(self, stockMovement_id):
        stockMovement = self.getById(stockMovement_id)
        stockMovement.is_active = True
        stockMovement.save()
        return stockMovement

    def deactivateStockMovement(self, stockMovement_id):
        stockMovement = self.getById(stockMovement_id)
        stockMovement.is_active = False
        stockMovement.save()
        return stockMovement