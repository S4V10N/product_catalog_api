from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ProductViewSet, CategoryViewSet, ProductVariantViewSet

router = DefaultRouter()
router.register(r'products', ProductViewSet, basename='product')
router.register(r'categories', CategoryViewSet, basename='category')

variant_list = ProductVariantViewSet.as_view({
    'get': 'list',
    'post': 'create'
})

variant_detail = ProductVariantViewSet.as_view({
    'get': 'retrieve',
    'put': 'update',
    'patch': 'partial_update',
    'delete': 'destroy'
})

urlpatterns = [
    path('', include(router.urls)),
    path('products/<int:product_pk>/variants/', variant_list, name='product-variant-list'),
    path('products/<int:product_pk>/variants/<int:pk>/', variant_detail, name='product-variant-detail'),
]