from rest_framework import viewsets
from .models import Supplier, Shipment, DistributionRoute, RouteOptimization
from .serializers import SupplierSerializer, ShipmentSerializer, DistributionRouteSerializer, RouteOptimizationSerializer
from users.permissions import RoleBasedPermission
class SupplierViewSet(viewsets.ModelViewSet):
    queryset = Supplier.objects.all()
    serializer_class = SupplierSerializer
    permission_classes = [RoleBasedPermission]
    required_roles = ['admin', 'inventory']
class ShipmentViewSet(viewsets.ModelViewSet):
    queryset = Shipment.objects.all()
    serializer_class = ShipmentSerializer
    permission_classes = [RoleBasedPermission]
    required_roles = ['admin', 'inventory']
class DistributionRouteViewSet(viewsets.ModelViewSet):
    queryset = DistributionRoute.objects.all()
    serializer_class = DistributionRouteSerializer
    permission_classes = [RoleBasedPermission]
    required_roles = ['admin', 'inventory']
class RouteOptimizationViewSet(viewsets.ModelViewSet):
    queryset = RouteOptimization.objects.all()
    serializer_class = RouteOptimizationSerializer
    permission_classes = [RoleBasedPermission]
    required_roles = ['admin', 'inventory']