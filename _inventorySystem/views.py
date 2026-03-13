from django.views.generic import TemplateView
from django.shortcuts import redirect
from django.urls import reverse
from system.services import WarehouseService
from .warehouseSelection_form import WarehouseSelectionForm

class HomeWebView(TemplateView):
    template_name = "home.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['warehouseSelection_form'] = WarehouseSelectionForm()
        return context

def warehouse_selection(request):
    if request.POST:
        formulario = WarehouseSelectionForm(request.POST)
        if formulario.is_valid():
            warehouse_id = formulario.cleaned_data.get("warehouse_select")
            request.session["warehouse-select"] = warehouse_id
            return redirect(reverse("system:stock-movement"))
    return redirect("home")

def delete_varsession(request):
    request.session.flush()
    return redirect("home")