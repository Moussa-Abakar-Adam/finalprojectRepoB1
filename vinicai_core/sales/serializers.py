from rest_framework import serializers
from .models import SalesRecord, MarketAnalysis, ConsumerPreference
class SalesRecordSerializer(serializers.ModelSerializer):
    class Meta:
        model = SalesRecord
        fields = '__all__'
class MarketAnalysisSerializer(serializers.ModelSerializer):
    class Meta:
        model = MarketAnalysis
        fields = '__all__'
class ConsumerPreferenceSerializer(serializers.ModelSerializer):
    class Meta:
        model = ConsumerPreference
        fields = '__all__'