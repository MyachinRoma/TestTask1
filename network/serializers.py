from rest_framework import serializers
from .models import NetworkNode, Product

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ["id", "name", "model", "release_date"]

class NetworkNodeSerializer(serializers.ModelSerializer):
    level = serializers.IntegerField(read_only=True)
    products = ProductSerializer(many=True, read_only=True)
    product_ids = serializers.PrimaryKeyRelatedField(
        queryset=Product.objects.all(),
        many=True, write_only=True, required=False, source="products"
    )

    class Meta:
        model = NetworkNode
        fields = [
            "id", "type", "name", "email", "country", "city", "street", "house_number",
            "products", "product_ids", "supplier", "debt_to_supplier", "created_at", "level"
        ]
        read_only_fields = ["created_at", "level"]

    def update(self, instance, validated_data):
        # Запрещаем обновление поля задолженности через API
        if "debt_to_supplier" in validated_data:
            validated_data.pop("debt_to_supplier")
        return super().update(instance, validated_data)
