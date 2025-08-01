from rest_framework import viewsets, status
from rest_framework.response import Response
from .models import Vineyard, Harvest, FermentationBatch, FermentationReading
from .serializers import (
    VineyardSerializer, 
    HarvestSerializer, 
    FermentationBatchSerializer,
    FermentationReadingSerializer
)
from users.permissions import RoleBasedPermission
from .utils import detect_fermentation_anomaly
from rest_framework.permissions import IsAuthenticated  # Add this import

class VineyardViewSet(viewsets.ModelViewSet):
    queryset = Vineyard.objects.all()
    serializer_class = VineyardSerializer
    permission_classes = [IsAuthenticated, RoleBasedPermission]
    required_roles = ['admin', 'production'] 

class VineyardViewSet(viewsets.ModelViewSet):
    queryset = Vineyard.objects.all()
    serializer_class = VineyardSerializer
    filterset_fields = ['grape_variety', 'location']
    search_fields = ['name', 'manager__username']

class HarvestViewSet(viewsets.ModelViewSet):
    queryset = Harvest.objects.all()
    serializer_class = HarvestSerializer
    filterset_fields = ['vineyard', 'harvest_date', 'quality_rating']
    search_fields = ['vineyard__name', 'notes']

    def get_queryset(self):
        queryset = super().get_queryset()
        year = self.request.query_params.get('year')
        if year:
            queryset = queryset.filter(harvest_date__year=year)
        return queryset

class FermentationBatchViewSet(viewsets.ModelViewSet):
    queryset = FermentationBatch.objects.all()
    serializer_class = FermentationBatchSerializer
    filterset_fields = ['harvest', 'status']
    search_fields = ['batch_number', 'harvest__vineyard__name']

class FermentationReadingViewSet(viewsets.ModelViewSet):
    serializer_class = FermentationReadingSerializer
    
    def get_queryset(self):
        batch_id = self.kwargs.get('batch_pk')
        return FermentationReading.objects.filter(batch_id=batch_id)
    
    def create(self, request, *args, **kwargs):
        batch_id = kwargs.get('batch_pk')
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        # Add batch to reading
        serializer.validated_data['batch_id'] = batch_id
        
        # Detect anomalies
        reading = serializer.save()
        anomaly = detect_fermentation_anomaly(reading.temperature, reading.ph)
        
        if anomaly:
            batch = reading.batch
            batch.status = 'problem'
            batch.save()
            return Response({
                'reading': serializer.data,
                'anomaly_detected': True,
                'message': anomaly
            }, status=status.HTTP_201_CREATED)
        
        return Response(serializer.data, status=status.HTTP_201_CREATED)