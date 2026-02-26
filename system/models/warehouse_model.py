from django.db import models

class Warehouse(models.Model):
    name = models.CharField(max_length=250)
    is_main = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)