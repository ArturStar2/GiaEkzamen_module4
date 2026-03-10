from django.contrib import admin
from django.urls import path
from pril import views

urlpatterns = [
    path('admin/', admin.site.urls),

    path('', views.login_view, name='login'),
    path('guest/', views.guest_products, name='guest_products'),
    path('admin_page/', views.admin_page, name='admin_page'),
    path('manager_page/', views.manager_page, name='manager_page'),
    path('client_page/', views.client_page, name='client_page'),

    path('product/add/', views.add_product, name='add_product'),
    path('product/edit/<str:pk>/', views.edit_product, name='edit_product'),
    path('product/delete/<str:pk>/', views.delete_product, name='delete_product'),

    path('orders/', views.orders_list, name='orders_list'),
    path('orders/add/', views.add_order, name='add_order'),
    path('orders/edit/<int:pk>/', views.edit_order, name='edit_order'),
    path('orders/delete/<int:pk>/', views.delete_order, name='delete_order'),
]