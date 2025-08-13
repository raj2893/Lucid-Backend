from django.urls import path
from . import views

urlpatterns = [
    path('products/<int:pk>/', views.get_product_by_id),
    path('products', views.get_all_products),

]
