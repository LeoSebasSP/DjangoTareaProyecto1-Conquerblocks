from django.shortcuts import redirect
from django.urls import resolve
from .services import WarehouseService
from django.contrib import messages

class RequireSessionVarMiddleware:
    warehouse_service = WarehouseService()

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # Resolvemos la URL actual
        resolver_match = resolve(request.path_info)
        
        # Verificamos si la URL pertenece al namespace 'system'
        # (O el nombre que hayas puesto en tu urls.py)
        if resolver_match.namespace == 'system':
            # Si intenta entrar a 'system' sin haber seleccionado almacén
            if "warehouse-select" not in request.session:
                # Redireccionar a la página de selección de almacén o home, con un mensaje de error
                messages.error(request, "Por favor, seleccione un almacén.")
                return redirect("/") 
            
            warehouse = self.warehouse_service.getById(request.session["warehouse-select"])
            if not warehouse or not warehouse.is_active:
                request.session.flush() # Limpiamos la sesión por seguridad
                messages.error(request, "El almacén seleccionado no es válido o está inactivo. Por favor, seleccione otro almacén.")
                return redirect("/") # O la URL de tu home/selección
            
            # Si existe el almacén y es activo, agregamos el almacén al request para que esté disponible en las vistas
            request.selected_warehouse = warehouse

            # Validar que en las url diferente al "/stock-movement" con el name "stock-movement", si el selected_warehouse tiene el is_main en False, redirigir al "/stock-movement" con name "stock-movement"
            if resolver_match.url_name != 'stock-movement' and not warehouse.is_main:
                messages.warning(request, "No cuenta con el acceso correspondiente para ingresar a otros modulos.")
                return redirect("system:stock-movement")

        return self.get_response(request)
