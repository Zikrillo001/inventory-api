from rest_framework import viewsets, filters
from django_filters.rest_framework import DjangoFilterBackend
from .models import Category, Product, Warehouse, Order
from .serializers import CategorySerializer, ProductSerializer, WarehouseSerializer, OrderSerializer

class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.select_related("category").filter(is_active=True)
    serializer_class = ProductSerializer
    filterset_fields = ["category", "is_active"]
    search_fields = ["name", "sku"]
    ordering_fields = ["price", "quantity", "created_at"]

    def get_queryset(self):
        queryset = super().get_queryset()
        low_stock = self.request.query_params.get("low_stock")
        if low_stock == "true":
            from django.db.models import F
            queryset = queryset.filter(quantity__lte=F("min_quantity"))
        return queryset


class WarehouseViewSet(viewsets.ModelViewSet):
    queryset = Warehouse.objects.all()
    serializer_class = WarehouseSerializer


class OrderViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.select_related("product", "warehouse").all()
    serializer_class = OrderSerializer
    filterset_fields = ["status", "warehouse"]
    ordering_fields = ["created_at", "total_price"]