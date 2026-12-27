from django.shortcuts import render
from productos.models import Product

def inicio(request):
    destacados = Product.objects.order_by('-calificacion')[:5]
    print(destacados)
    return render(request, 'core/inicio.html', {'destacados': destacados})