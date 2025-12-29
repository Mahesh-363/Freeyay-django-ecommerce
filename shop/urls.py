from django.urls import path,include
from . import views

urlpatterns = [
    path('login/', views.login_view, name='login'),
    #path('success/', views.success_view, name='success'),
    path('logout/', views.logout_view, name='logout'),
    path('products/', views.product_list, name='products'),
    path('add-to-cart/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('cart/', views.view_cart, name='view_cart'),
    path('remove/<int:product_id>/', views.remove_from_cart, name='remove_from_cart'),
    path('update/<int:product_id>/<str:action>/', views.update_quantity, name='update_quantity'),
    path('checkout/', views.checkout, name='checkout'),
    path('order-success/', views.order_success, name='order_success'),
    path('orders/', views.order_history, name='orders'),
    path('api/', include('shop.api_urls')),


]


