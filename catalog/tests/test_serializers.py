import pytest
from catalog.models import Category, Product
from catalog.serializers import ProductSerializer

@pytest.mark.django_db
def test_price_must_be_non_negative():
    category = Category.objects.create(name="Electronics")
    serializer = ProductSerializer(data={
        "name": "Phone",
        "description": "Test phone",
        "sku": "PHONE-001",
        "price": -10,
        "category": category.id
    })
    assert not serializer.is_valid()
    assert "price" in serializer.errors

@pytest.mark.django_db
def test_sku_must_be_unique():
    category = Category.objects.create(name="Electronics")
    Product.objects.create(
        name="Phone",
        description="Existing product",
        sku="PHONE-001",
        price=100,
        category=category
    )
    serializer = ProductSerializer(data={
        "name": "Another Phone",
        "description": "Test phone",
        "sku": "PHONE-001",
        "price": 120,
        "category": category.id
    })
    assert not serializer.is_valid()
    assert "sku" in serializer.errors

@pytest.mark.django_db
def test_valid_product_serializer():
    category = Category.objects.create(name="Electronics")
    serializer = ProductSerializer(data={
        "name": "Phone",
        "description": "Test phone",
        "sku": "PHONE-002",
        "price": 120,
        "category": category.id
    })
    assert serializer.is_valid(), serializer.errors