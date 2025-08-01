from rest_framework import serializers
from .models import MaterialType, InventoryRecord, WineProduct, StockAlert
from production.serializers import FermentationBatchSerializer

class MaterialTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = MaterialType
        fields = '__all__'
        read_only_fields = ['created_at', 'updated_at']

class InventoryRecordSerializer(serializers.ModelSerializer):
    material_name = serializers.CharField(source='material.name', read_only=True)
    batch_number = serializers.CharField(source='batch.batch_number', read_only=True)
    
    class Meta:
        model = InventoryRecord
        fields = '__all__'
        read_only_fields = ['recorded_at']

class WineProductSerializer(serializers.ModelSerializer):
    batch_details = FermentationBatchSerializer(source='batch', read_only=True)
    wine_type_display = serializers.CharField(source='get_wine_type_display', read_only=True)
    
    class Meta:
        model = WineProduct
        fields = '__all__'
        read_only_fields = ['created_at', 'updated_at']

class StockAlertSerializer(serializers.ModelSerializer):
    material_name = serializers.CharField(source='material.name', read_only=True, allow_null=True)
    wine_product_name = serializers.CharField(source='wine_product.name', read_only=True, allow_null=True)
    severity_display = serializers.CharField(source='get_severity_display', read_only=True)
    
    class Meta:
        model = StockAlert
        fields = '__all__'
        read_only_fields = ['created_at']