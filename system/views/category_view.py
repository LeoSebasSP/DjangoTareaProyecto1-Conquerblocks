from django.views.generic import TemplateView
from rest_framework.views import APIView
from system.services import CategoryService

class CategoryAPIView(APIView):
    service = CategoryService()

class CategoryWebView(TemplateView):
    template_name = "category.html"
    service = CategoryService()

    # Este es el nombre del método "mágico" en Django
    def get_context_data(self, **kwargs):
        # 1. Obtenemos el contexto base de la clase padre (muy importante)
        context = super().get_context_data(**kwargs)
        
        # 2. Inyectamos tus datos (el equivalente al Model de Spring)
        # Aquí llamas a tu servicio
        context['categories'] = self.service.getAllActive()
        
        return context
