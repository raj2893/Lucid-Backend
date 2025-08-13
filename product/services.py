from .models import Product
from .serializers import ProductSerializer
from rest_framework import status
from rest_framework.response import Response

def fetch_product_by_id(pk):
    try:
        product = Product.objects.get(pk=pk)
        serializer = ProductSerializer(product)
        return Response(serializer.data, status=status.HTTP_200_OK)
    except Product.DoesNotExist:
        return Response({'error': 'Product not found'}, status=status.HTTP_404_NOT_FOUND)

def fetch_all_products(category=None, type=None):
    products = Product.objects.all()

    if category and category.lower() != "all":
        products = products.filter(category=category)

    if type and type.lower() != "all":
        products = products.filter(type=type)

    serializer = ProductSerializer(products, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)

def fetch_products_by_category(category):
    products = Product.objects.filter(category=category)
    if not products.exists():
        return Response({'error': 'No products found for this category'}, status=status.HTTP_404_NOT_FOUND)
    serializer = ProductSerializer(products, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)
