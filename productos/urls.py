from django.urls import path
from . import views

urlpatterns = [
    path('', views.index),
    path('productos/<int:product_id>/detail', views.detail, name='detail'),
    path('productos/category/<int:category_id>', views.get_products_by_category, name='category'),

]
