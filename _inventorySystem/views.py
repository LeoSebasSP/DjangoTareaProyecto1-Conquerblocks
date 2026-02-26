from django.shortcuts import render

# Vistas generales
def home(request):
    return render(request, 'home.html')