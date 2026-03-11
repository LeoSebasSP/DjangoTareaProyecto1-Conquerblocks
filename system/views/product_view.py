from django.views.generic import TemplateView
from rest_framework.views import APIView
from system.services import ProductService

class ProductAPIView(APIView):
    service = ProductService()

class ProductWebView(TemplateView):
    template_name = "product.html"
    service = ProductService()
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['products'] = self.service.getAllActive()
        return context