import pandas as pd
import joblib
from rest_framework import viewsets, status, mixins
from rest_framework.response import Response
from rest_framework.decorators import action
from rest_framework.parsers import MultiPartParser, FormParser
from .models import TrainedModel, DataSource
from .serializers import TrainedModelSerializer, DataSourceSerializer
from .utils import (
    train_sales_forecast_model,
    train_inventory_prediction_model,
    predict_sales,
    predict_inventory_needs
)

class DataSourceViewSet(viewsets.ModelViewSet):
    queryset = DataSource.objects.all()
    serializer_class = DataSourceSerializer
    parser_classes = [MultiPartParser, FormParser]
    
    @action(detail=True, methods=['post'], url_path='process-csv')
    def process_csv(self, request, pk=None):
        data_source = self.get_object()
        
        if data_source.source_type != 'csv' or not data_source.file:
            return Response(
                {"error": "Only CSV files can be processed"},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            # Read and process CSV
            df = pd.read_csv(data_source.file.path)
            row_count = len(df)
            
            # Process based on data source name
            if 'sales' in data_source.name.lower():
                # Process sales data
                # This would typically save to the database
                # For now, we'll just count rows
                data_source.row_count = row_count
                data_source.is_processed = True
                data_source.save()
                return Response({
                    "status": "processed",
                    "rows": row_count,
                    "message": "Sales data processed successfully"
                })
                
            elif 'inventory' in data_source.name.lower():
                # Process inventory data
                data_source.row_count = row_count
                data_source.is_processed = True
                data_source.save()
                return Response({
                    "status": "processed",
                    "rows": row_count,
                    "message": "Inventory data processed successfully"
                })
                
            else:
                return Response({
                    "status": "skipped",
                    "rows": row_count,
                    "message": "Data processed but not imported (unknown type)"
                })
                
        except Exception as e:
            return Response(
                {"error": str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

class TrainedModelViewSet(viewsets.ModelViewSet):
    queryset = TrainedModel.objects.all()
    serializer_class = TrainedModelSerializer
    
    @action(detail=False, methods=['post'], url_path='train-sales-model')
    def train_sales_model(self, request):
        # Get historical data (in real app, this would come from the database)
        # For now, we'll use a sample file path
        data_path = request.data.get('data_path', 'data/sales_history.csv')
        
        try:
            accuracy = train_sales_forecast_model(data_path)
            model = TrainedModel.objects.create(
                name="Sales Forecast Model",
                model_type="sales",
                version="1.0",
                accuracy=accuracy,
                file_path="analytics/models/sales_forecast_model.joblib",
                trained_by=request.user,
                is_active=True,
                description="Random Forest model for sales forecasting"
            )
            return Response({
                "status": "success",
                "model_id": model.id,
                "accuracy": accuracy
            })
        except Exception as e:
            return Response(
                {"error": str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
    
    @action(detail=False, methods=['post'], url_path='train-inventory-model')
    def train_inventory_model(self, request):
        data_path = request.data.get('data_path', 'data/inventory_history.csv')
        
        try:
            accuracy = train_inventory_prediction_model(data_path)
            model = TrainedModel.objects.create(
                name="Inventory Prediction Model",
                model_type="inventory",
                version="1.0",
                accuracy=accuracy,
                file_path="analytics/models/inventory_prediction_model.joblib",
                trained_by=request.user,
                is_active=True,
                description="Gradient Boosting model for inventory prediction"
            )
            return Response({
                "status": "success",
                "model_id": model.id,
                "accuracy": accuracy
            })
        except Exception as e:
            return Response(
                {"error": str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
    
    @action(detail=True, methods=['post'], url_path='predict-sales')
    def predict_sales(self, request, pk=None):
        model = self.get_object()
        if model.model_type != 'sales':
            return Response(
                {"error": "This is not a sales forecast model"},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            # Get prediction parameters from request
            product_id = request.data.get('product_id')
            periods = int(request.data.get('periods', 6))
            
            # Get predictions
            predictions = predict_sales(product_id, periods)
            return Response({
                "model": model.name,
                "version": model.version,
                "predictions": predictions
            })
        except Exception as e:
            return Response(
                {"error": str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
    
    @action(detail=True, methods=['post'], url_path='predict-inventory')
    def predict_inventory(self, request, pk=None):
        model = self.get_object()
        if model.model_type != 'inventory':
            return Response(
                {"error": "This is not an inventory prediction model"},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            material_id = request.data.get('material_id')
            forecast_period = int(request.data.get('forecast_period', 30))
            
            prediction = predict_inventory_needs(material_id, forecast_period)
            return Response({
                "model": model.name,
                "version": model.version,
                "prediction": prediction
            })
        except Exception as e:
            return Response(
                {"error": str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )