from django.urls import path
from .views import List_products,product_detail
from .views import ProductForm
from .views import create_products


urlpatterns = [
    path("products/", List_products,name="product_list"),
    path("products/<int:id>/", product_detail,name="product_detail"),
    path("products/upload/", create_products, name="create_product"),

]