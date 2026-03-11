from multiprocessing import context

from django.views.generic import TemplateView
from rest_framework.views import APIView
from system.services import StockMovementService

class StockMovementAPIView(APIView):
    service = StockMovementService()

class StockMovementWebView(TemplateView):
    template_name = "stock-movement.html"
    service = StockMovementService()
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['stock_movements'] = self.service.getAllActive()
        return context