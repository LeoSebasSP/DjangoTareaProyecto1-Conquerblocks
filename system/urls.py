from django.urls import path

from .views.category_view import category_view
from .views.product_view import product_view
from .views.supplier_view import supplier_view
from .views.stockMovement_view import stockMovement_view
from .views.warehouse_view import warehouse_view

app_name = 'system'

urlpatterns = [
    path('category/', category_view, name='category'),
    path('product/', product_view, name='product'),
    path('stock-movement/', stockMovement_view, name='stock-movement'),
    path('supplier/', supplier_view, name='supplier'),
    path('warehouse/', warehouse_view, name='warehouse'),
]
