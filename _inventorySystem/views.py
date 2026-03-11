from django.views.generic import TemplateView
from django.shortcuts import redirect
from django.urls import reverse
from system.services import WarehouseService

class HomeWebView(TemplateView):
    template_name = "home.html"
    service = WarehouseService()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['warehouses'] = self.service.getAllActive()
        return context

def login(request):
    warehouse_id = request.GET.get("warehouse-select")
    if not warehouse_id:
        return redirect("home")
    warehouse = HomeWebView.service.getById(warehouse_id)
    if not warehouse or not warehouse.is_active:
        return redirect("home")
    request.session["warehouse-select"] = warehouse_id
    return redirect(reverse("system:stock-movement"))

def logout(request):
    request.session.flush()
    return redirect("home")