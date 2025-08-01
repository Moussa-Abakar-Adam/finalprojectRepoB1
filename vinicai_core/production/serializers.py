from rest_framework import serializers
from .models import Vineyard, Harvest, FermentationBatch, FermentationReading

class VineyardSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vineyard
        fields = '__all__'
        read_only_fields = ['created_at', 'updated_at']

class HarvestSerializer(serializers.ModelSerializer):
    vineyard_name = serializers.CharField(source='vineyard.name', read_only=True)
    
    class Meta:
        model = Harvest
        fields = '__all__'
        read_only_fields = ['created_at']

class FermentationBatchSerializer(serializers.ModelSerializer):
    harvest_details = HarvestSerializer(source='harvest', read_only=True)
    current_status = serializers.CharField(source='get_status_display', read_only=True)
    
    class Meta:
        model = FermentationBatch
        fields = '__all__'
        read_only_fields = ['created_at', 'updated_at']

class FermentationReadingSerializer(serializers.ModelSerializer):
    class Meta:
        model = FermentationReading
        fields = '__all__'
        read_only_fields = ['reading_time']