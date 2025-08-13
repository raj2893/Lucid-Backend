from rest_framework.decorators import api_view
from .services import fetch_product_by_id, fetch_all_products, fetch_products_by_category

@api_view(['GET'])
def get_product_by_id(request, pk):
    return fetch_product_by_id(pk)

@api_view(['GET'])
def get_all_products(request):
    category = request.GET.get('category')
    type_param = request.GET.get('type')
    return fetch_all_products(category, type_param)
