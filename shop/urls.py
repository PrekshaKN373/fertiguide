from django.urls import path
from . import views

app_name = 'shop'

urlpatterns = [
    path('', views.shop_home, name='shop_home'),
    path('<str:category>/', views.category_products, name='category_products'),

    path('add-to-cart/', views.add_to_cart, name='add_to_cart'),
    path('cart/', views.cart_view, name='cart'),
    path('cart/update/', views.update_cart, name='update_cart'),
    path('checkout/', views.checkout, name='checkout'),

    # Buy and Payment Flow
    path('buy/<int:product_id>/', views.buy_now, name='buy_now'),
    path('make-payment/<int:order_id>/', views.make_payment, name='make_payment'),
    path('success/<int:order_id>/', views.success, name='success'),
]
