from django.urls import path
from .views import api_products, api_orders

urlpatterns = [
    path('products/', api_products),
    path('orders/', api_orders),
]
