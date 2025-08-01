from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    MaterialTypeViewSet,
    InventoryRecordViewSet,
    WineProductViewSet,
    StockAlertViewSet
)

router = DefaultRouter()
router.register(r'material-types', MaterialTypeViewSet, basename='materialtype')
router.register(r'inventory-records', InventoryRecordViewSet, basename='inventoryrecord')
router.register(r'wine-products', WineProductViewSet, basename='wineproduct')
router.register(r'stock-alerts', StockAlertViewSet, basename='stockalert')

urlpatterns = [
    path('', include(router.urls)),
]