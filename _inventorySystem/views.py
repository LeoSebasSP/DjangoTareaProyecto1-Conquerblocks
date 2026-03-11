from django.views.generic import TemplateView
from system.services import WarehouseService

class HomeWebView(TemplateView):
    template_name = "home.html"
    service = WarehouseService()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['warehouses'] = self.service.getAllActive()
        return context