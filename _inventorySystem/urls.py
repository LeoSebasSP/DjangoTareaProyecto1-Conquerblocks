"""
URL configuration for _inventorySystem project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from debug_toolbar.toolbar import debug_toolbar_urls

from .views import HomeWebView, warehouse_selection, delete_varsession

from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('', HomeWebView.as_view(), name='home'),
    path('warehouse-selection', warehouse_selection, name='warehouse-selection'),
    path('delete-varsession', delete_varsession, name='delete-varsession'),
    path('', include('system.urls', namespace='system')),
    path('admin/', admin.site.urls),
    path("ckeditor5/", include('django_ckeditor_5.urls')),
] + debug_toolbar_urls() + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
