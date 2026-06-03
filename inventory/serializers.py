from rest_framework import serializers
from .models import Category, Product, Warehouse, Order

class CategorySerializer(serializers.ModelSerializer):
    product_count = serializers.SerializerMethodField()

    class Meta:
        model = Category
        fields = ["id", "name", "description", "product_count", "created_at"]

    def get_product_count(self, obj):
        return obj.products.count()


class ProductSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source="category.name", read_only=True)
    is_low_stock = serializers.BooleanField(read_only=True)

    class Meta:
        model = Product
        fields = [
            "id", "name", "sku", "category", "category_name",
            "price", "quantity", "min_quantity",
            "is_low_stock", "is_active", "created_at", "updated_at"
        ]


class WarehouseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Warehouse
        fields = ["id", "name", "location", "created_at"]


class OrderSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source="product.name", read_only=True)
    warehouse_name = serializers.CharField(source="warehouse.name", read_only=True)

    class Meta:
        model = Order
        fields = [
            "id", "order_number", "product", "product_name",
            "warehouse", "warehouse_name",
            "quantity", "total_price", "status", "created_at", "updated_at"
        ]

    def validate_quantity(self, value):
        if value <= 0:
            raise serializers.ValidationError("Miqdor 0 dan katta bo'lishi kerak")
        return value

    def validate(self, data):
        product = data.get("product")
        quantity = data.get("quantity")
        if product and quantity and product.quantity < quantity:
            raise serializers.ValidationError("Omborda yetarli mahsulot yo'q")
        return data