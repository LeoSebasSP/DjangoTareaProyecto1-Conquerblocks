from django.shortcuts import render

def stockMovement_view(request):
    return render(request, 'stock-movement.html')