from django.urls import path,include
from .views import *

app_name = 'shop'

urlpatterns = [
    path('add_product/', add_product, name='add_product'),
    path('product_list/', product_list, name='product_list'),
]