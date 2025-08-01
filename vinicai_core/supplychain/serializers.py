from rest_framework import serializers
from .models import Supplier, Shipment, DistributionRoute, RouteOptimization
class SupplierSerializer(serializers.ModelSerializer):
    class Meta:
        model = Supplier
        fields = '__all__'
class ShipmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Shipment
        fields = '__all__'
class DistributionRouteSerializer(serializers.ModelSerializer):
    class Meta:
        model = DistributionRoute
        fields = '__all__'
class RouteOptimizationSerializer(serializers.ModelSerializer):
    class Meta:
        model = RouteOptimization
        fields = '__all__'