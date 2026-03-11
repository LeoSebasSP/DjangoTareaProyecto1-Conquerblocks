from django.urls import path

from .views.category_view import CategoryWebView
from .views.product_view import ProductWebView
from .views.supplier_view import supplier_view
from .views.stockMovement_view import StockMovementWebView
from .views.warehouse_view import WarehouseWebView

app_name = 'system'

urlpatterns = [
    path('category/', CategoryWebView.as_view(), name='category'),
    path('product/', ProductWebView.as_view(), name='product'),
    path('stock-movement/', StockMovementWebView.as_view(), name='stock-movement'),
    path('supplier/', supplier_view, name='supplier'),
    path('warehouse/', WarehouseWebView.as_view(), name='warehouse'),
]
