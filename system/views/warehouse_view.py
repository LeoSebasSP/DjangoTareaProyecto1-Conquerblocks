from django.views.generic import TemplateView
# from rest_framework.views import APIView
from system.services import WarehouseService

# class WareAPIView(APIView):
#     service = CategoryService()

class WarehouseWebView(TemplateView):
    template_name = "warehouse.html"
    service = WarehouseService()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['warehouses'] = self.service.getAllActive()
        return context