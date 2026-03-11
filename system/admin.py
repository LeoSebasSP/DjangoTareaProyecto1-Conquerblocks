from django.contrib import admin
from django.utils.html import format_html # Importante para la seguridad

from system.models import Category, Product, StockMovement, Supplier, Warehouse, ProductWarehouses, StockMovementDetail

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name','is_active',)

@admin.register(Supplier)
class SupplierAdmin(admin.ModelAdmin):
    list_display = ('name','is_active',)

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'supplier', 'is_active')
    list_filter = ('category', 'supplier')

@admin.register(Warehouse)
class WarehouseAdmin(admin.ModelAdmin):
    list_display = ('name', 'is_main', 'is_active')

@admin.register(ProductWarehouses)
class ProductWarehousesAdmin(admin.ModelAdmin):
    list_display = ('product', 'warehouse', 'stock')
    list_filter = ('warehouse',)

@admin.register(StockMovement)
class StockMovementAdmin(admin.ModelAdmin):
    list_display = ('movement_type', 'origin_warehouse', 'destination_warehouse', 'timestamp', 'is_active')
    list_filter = ('movement_type', 'origin_warehouse', 'destination_warehouse')

@admin.register(StockMovementDetail)
class StockMovementDetailAdmin(admin.ModelAdmin):
    list_display = ('stock_movement', 'product', 'quantity')
    list_filter = ('stock_movement', 'product')