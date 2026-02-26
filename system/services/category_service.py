from system.models.category_model import Category
from .generic_service import GenericService

class CategoryService(GenericService[Category]):
    model = Category

    # Metodos especificos
    def getAllActive(self):
        return self.model.objects.filter(is_active=True)
    
    def getAllInactive(self):
        return self.model.objects.filter(is_active=False)
    
    def activateCategory(self, category_id):
        category = self.getById(category_id)
        category.is_active = True
        category.save()
        return category

    def deactivateCategory(self, category_id):
        category = self.getById(category_id)
        category.is_active = False
        category.save()
        return category