import unicodedata
from difflib import SequenceMatcher
from django.shortcuts import render

from .models import Product, Category

# Create your views here.


def index(request):
    busqueda = request.GET.get('q', '').strip()                  
    productos = Product.objects.select_related("category").all()

    if busqueda:                                                 
        productos = [p for p in productos if se_parece(busqueda, p.name)]

    contexto = {
        'products': productos,
        'busqueda': busqueda,                                    
    }

    return render(request, 'productos/index.html', contexto)

def detail(request, product_id):
    producto = Product.objects.get(pk=product_id)

    contexto = {
        'product' : producto
    }


    return render(request, 'productos/detail.html', contexto)

def get_products_by_category(request, category_id):
    category = Category.objects.prefetch_related('productos').get(id=category_id)
    products = category.productos.all()

    contexto= {
        'category': category,
        'products': products,
    }

    return render(request, 'productos/category.html', contexto)

def normalizar(texto):
    texto = unicodedata.normalize('NFKD', texto.lower())
    return ''.join(c for c in texto if not unicodedata.combining(c))

def se_parece(busqueda, nombre):
    palabras = normalizar(nombre).split()
    
    return all(
        any(b in p or SequenceMatcher(None, b, p).ratio() >= 0.75 for p in palabras)
        for b in normalizar(busqueda).split()
        )