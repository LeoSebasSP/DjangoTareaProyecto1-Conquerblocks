from django.shortcuts import render

def supplier_view(request):
    return render(request, 'supplier.html')