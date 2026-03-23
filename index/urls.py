from django.contrib import admin
from django.urls import path,include
from django.contrib.staticfiles.urls import staticfiles_urlpatterns
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('menu/', views.menu, name='menu'),
    path('menu/<str:pk>', views.menu_filter, name='menu_filter'),
    path('contact/', views.contact, name='contact'),
    path('cart/', views.cart, name='cart'),
    path('success/', views.success, name='success'),
    path('emptycart/', views.emptycart, name='emptycart'),
    path('add-cart/<str:pk>', views.addcart, name='addcart'),
    path('del-cart/<str:pk>', views.delcart, name='delcart'),
    path('del-cart_checkout/<str:pk>', views.delcart_checkout, name='delcart_checkout'),
    path('del-cart_home/<str:pk>', views.delcart_home, name='delcart_home'),
    path('del-cart_contact/<str:pk>', views.delcart_contact, name='delcart_contact'),
    path('checkout/', views.checkout, name='checkout'),
    path('checkout/plus/<str:pk>', views.pluscart, name='checkout_plus'),
    path('done_checkout', views.done_checkout, name='done_checkout'),
]

urlpatterns += staticfiles_urlpatterns()