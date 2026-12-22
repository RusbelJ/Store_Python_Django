from django.shortcuts import render
from django.http import HttpResponse

from .models import Product, Category

# Create your views here.


def index(request):

    productos = Product.objects.select_related("category").all()

    contexto = {
        'products' : productos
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