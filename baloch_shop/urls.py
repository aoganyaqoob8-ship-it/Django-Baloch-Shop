from django.urls import path
from . import views

urlpatterns = [
    path('', views.baloch_shop, name='baloch_shop'),
    path('product/<int:id>/', views.product_details, name='product_details'),
]