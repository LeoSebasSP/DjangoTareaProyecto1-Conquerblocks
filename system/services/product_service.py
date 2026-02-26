from .generic_service import GenericService
from system.models.product_model import Product

class ProductService(GenericService[Product]):
    model = Product

    # Metodos especificos
    def getAllActive(self):
        return self.model.objects.filter(is_active=True)
    
    def getAllInactive(self):
        return self.model.objects.filter(is_active=False)
    
    def activateProduct(self, product_id):
        product = self.getById(product_id)
        product.is_active = True
        product.save()
        return product

    def deactivateProduct(self, product_id):
        product = self.getById(product_id)
        product.is_active = False
        product.save()
        return product