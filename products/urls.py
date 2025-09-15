# scanner_project/products/urls.py

from django.urls import path
from . import views

urlpatterns = [
    path('scan/<str:barcode_id>/', views.scan_product, name='scan_product'),
    path('', views.index, name='index'),
    path('invoice/', views.invoice, name='invoice'),
    path('search/<str:query>/', views.search_product, name='search_product'),
    path('checkout/', views.checkout, name='checkout'),

    # path('checkout/', views.checkout, name='checkout'),
]