from django.shortcuts import render

def warehouse_view(request):
    return render(request, 'warehouse.html')