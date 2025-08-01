# supplychain/urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import SupplierViewSet, ShipmentViewSet, DistributionRouteViewSet

router = DefaultRouter()
router.register(r'suppliers', SupplierViewSet, basename='supplier')
router.register(r'shipments', ShipmentViewSet, basename='shipment')
router.register(r'routes', DistributionRouteViewSet, basename='route')

urlpatterns = [
    path('', include(router.urls)),
]