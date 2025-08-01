from rest_framework import viewsets, status, filters
from rest_framework.response import Response
from rest_framework.decorators import action
from .models import MaterialType, InventoryRecord, WineProduct, StockAlert
from .serializers import (
    MaterialTypeSerializer,
    InventoryRecordSerializer,
    WineProductSerializer,
    StockAlertSerializer
)
from .utils import calculate_current_stock, generate_stock_alerts

class MaterialTypeViewSet(viewsets.ModelViewSet):
    queryset = MaterialType.objects.all()
    serializer_class = MaterialTypeSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'category', 'description']
    ordering_fields = ['name', 'category', 'created_at']

class InventoryRecordViewSet(viewsets.ModelViewSet):
    serializer_class = InventoryRecordSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['material__name', 'batch__batch_number', 'notes']
    ordering_fields = ['recorded_at', 'quantity']
    
    def get_queryset(self):
        material_id = self.request.query_params.get('material_id')
        queryset = InventoryRecord.objects.all()
        
        if material_id:
            queryset = queryset.filter(material_id=material_id)
            
        return queryset
    
    @action(detail=False, methods=['get'], url_path='current-stock')
    def current_stock(self, request):
        material_id = request.query_params.get('material_id')
        if not material_id:
            return Response(
                {"error": "material_id parameter is required"},
                status=status.HTTP_400_BAD_REQUEST
            )
            
        stock = calculate_current_stock(material_id)
        return Response({"material_id": material_id, "current_stock": stock})

class WineProductViewSet(viewsets.ModelViewSet):
    queryset = WineProduct.objects.all()
    serializer_class = WineProductSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'wine_type', 'batch__batch_number']
    ordering_fields = ['name', 'vintage', 'quantity_bottles', 'last_stocked']
    
    @action(detail=True, methods=['post'], url_path='adjust-stock')
    def adjust_stock(self, request, pk=None):
        wine_product = self.get_object()
        adjustment = request.data.get('adjustment')
        
        if not adjustment:
            return Response(
                {"error": "Adjustment value is required"},
                status=status.HTTP_400_BAD_REQUEST
            )
            
        try:
            adjustment = int(adjustment)
        except ValueError:
            return Response(
                {"error": "Adjustment must be an integer"},
                status=status.HTTP_400_BAD_REQUEST
            )
            
        wine_product.quantity_bottles += adjustment
        wine_product.save()
        
        # Generate alerts if needed
        generate_stock_alerts()
        
        return Response({
            "id": wine_product.id,
            "name": wine_product.name,
            "new_quantity": wine_product.quantity_bottles
        })

class StockAlertViewSet(viewsets.ModelViewSet):
    serializer_class = StockAlertSerializer
    
    def get_queryset(self):
        resolved = self.request.query_params.get('resolved')
        queryset = StockAlert.objects.all()
        
        if resolved == 'true':
            queryset = queryset.filter(resolved=True)
        elif resolved == 'false':
            queryset = queryset.filter(resolved=False)
            
        return queryset
    
    @action(detail=True, methods=['post'])
    def resolve(self, request, pk=None):
        alert = self.get_object()
        alert.resolved = True
        alert.save()
        return Response({"status": "alert resolved"})