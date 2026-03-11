from django.db import models

from .category_model import Category
from .supplier_model import Supplier
from thumbnails.fields import ImageField
from django_ckeditor_5.fields import CKEditor5Field

class Product(models.Model):
    name = models.CharField(max_length=100)
    description = CKEditor5Field('Descripcion', config_name='extends', null=True, blank=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    supplier = models.ForeignKey(Supplier, on_delete=models.CASCADE)
    is_active = models.BooleanField(default=True)
    technical_sheet = models.FileField(upload_to='technical_sheets/', null=True, blank=True)
    image = ImageField(upload_to='product_images/', null=True, blank=True) # Para esto se necesita instalar Pillow: pip install Pillow

    def __str__(self):
        return self.name