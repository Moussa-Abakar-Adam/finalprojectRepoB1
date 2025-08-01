import os
import pandas as pd
from django.conf import settings
from django.http import FileResponse, HttpResponse
from django.template.loader import render_to_string
from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action
from rest_framework.parsers import MultiPartParser, FormParser
from .models import ReportTemplate, GeneratedReport, ReportSchedule, Dashboard
from .serializers import (
    ReportTemplateSerializer,
    GeneratedReportSerializer,
    ReportScheduleSerializer,
    DashboardSerializer
)
from production.models import Vineyard, Harvest, FermentationBatch
from inventory.models import MaterialType, InventoryRecord, WineProduct
from io import BytesIO
from xhtml2pdf import pisa
import openpyxl
from datetime import datetime, timedelta
from django.utils import timezone
from django.core.mail import EmailMessage
from django.core import serializers as django_serializers

class ReportTemplateViewSet(viewsets.ModelViewSet):
    queryset = ReportTemplate.objects.all()
    serializer_class = ReportTemplateSerializer
    parser_classes = [MultiPartParser, FormParser]
    
    @action(detail=True, methods=['post'], url_path='generate')
    def generate_report(self, request, pk=None):
        report_template = self.get_object()
        params = request.data.get('parameters', {})
        
        # Generate report based on type
        report_file = None
        
        if report_template.report_type == 'production':
            report_file = self.generate_production_report(report_template, params)
        elif report_template.report_type == 'inventory':
            report_file = self.generate_inventory_report(report_template, params)
        elif report_template.report_type == 'sales':
            report_file = self.generate_sales_report(report_template, params)
        elif report_template.report_type == 'financial':
            report_file = self.generate_financial_report(report_template, params)
        
        if not report_file:
            return Response(
                {"error": "Report generation failed"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
        
        # Create GeneratedReport instance
        report = GeneratedReport.objects.create(
            name=f"{report_template.name} - {datetime.now().strftime('%Y-%m-%d')}",
            report_template=report_template,
            report_type=report_template.report_type,
            file=report_file,
            generated_by=request.user,
            parameters=params
        )
        
        return Response(GeneratedReportSerializer(report, context={'request': request}).data)
    
    def generate_production_report(self, template, params):
        # Fetch production data
        start_date = params.get('start_date')
        end_date = params.get('end_date')
        
        vineyards = Vineyard.objects.all()
        harvests = Harvest.objects.filter(
            harvest_date__gte=start_date,
            harvest_date__lte=end_date
        ) if start_date and end_date else Harvest.objects.all()
        
        batches = FermentationBatch.objects.filter(
            start_date__gte=start_date,
            start_date__lte=end_date
        ) if start_date and end_date else FermentationBatch.objects.all()
        
        # Render HTML template
        context = {
            'template': template,
            'params': params,
            'vineyards': vineyards,
            'harvests': harvests,
            'batches': batches,
            'generated_at': timezone.now()
        }
        
        html_string = render_to_string('reports/production_report.html', context)
        
        # Generate PDF
        pdf_file = BytesIO()
        pisa.CreatePDF(BytesIO(html_string.encode('utf-8')), pdf_file)
        report_dir = os.path.join(settings.MEDIA_ROOT, 'generated_reports')
        os.makedirs(report_dir, exist_ok=True)
        filename = f"production_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
        filepath = os.path.join(report_dir, filename)

        with open(filepath, 'wb') as f:
            f.write(pdf_file.getvalue())
        return f"generated_reports/{filename}"
       
    def generate_inventory_report(self, template, params):
        # Fetch inventory data
        materials = MaterialType.objects.all()
        inventory_records = InventoryRecord.objects.all()
        wine_products = WineProduct.objects.all()
        
        # Create Excel report
        wb = openpyxl.Workbook()
        
        # Materials sheet
        ws_materials = wb.active
        ws_materials.title = "Materials"
        ws_materials.append(['ID', 'Name', 'Category', 'Unit', 'Description'])
        for material in materials:
            ws_materials.append([
                material.id,
                material.name,
                material.get_category_display(),
                material.unit,
                material.description
            ])
        
        # Inventory Records sheet
        ws_records = wb.create_sheet("Inventory Records")
        ws_records.append(['Material', 'Quantity', 'Recorded At', 'Batch', 'Notes'])
        for record in inventory_records:
            ws_records.append([
                record.material.name,
                record.quantity,
                record.recorded_at.strftime('%Y-%m-%d %H:%M'),
                record.batch.batch_number if record.batch else '',
                record.notes
            ])
        
        # Wine Products sheet
        ws_wine = wb.create_sheet("Wine Products")
        ws_wine.append(['Name', 'Type', 'Vintage', 'Batch', 'Bottle Count', 'Last Stocked'])
        for product in wine_products:
            ws_wine.append([
                product.name,
                product.get_wine_type_display(),
                product.vintage,
                product.batch.batch_number,
                product.quantity_bottles,
                product.last_stocked.strftime('%Y-%m-%d') if product.last_stocked else ''
            ])
        
        # Save file
        report_dir = os.path.join(settings.MEDIA_ROOT, 'generated_reports')
        os.makedirs(report_dir, exist_ok=True)
        filename = f"inventory_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
        filepath = os.path.join(report_dir, filename)
        wb.save(filepath)
        
        return f"generated_reports/{filename}"
    
    # Placeholders for other report types
    def generate_sales_report(self, template, params):
        # Similar implementation for sales report
        pass
    
    def generate_financial_report(self, template, params):
        # Similar implementation for financial report
        pass

class GeneratedReportViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = GeneratedReport.objects.all()
    serializer_class = GeneratedReportSerializer
    
    @action(detail=True, methods=['get'])
    def download(self, request, pk=None):
        report = self.get_object()
        file_path = report.file.path
        return FileResponse(open(file_path, 'rb'), as_attachment=True)

class ReportScheduleViewSet(viewsets.ModelViewSet):
    queryset = ReportSchedule.objects.all()
    serializer_class = ReportScheduleSerializer
    
    @action(detail=True, methods=['post'], url_path='run-now')
    def run_now(self, request, pk=None):
        schedule = self.get_object()
        # Trigger report generation immediately
        # This would typically call the report generation logic
        return Response({"status": "Report generation triggered"})
    
    @action(detail=False, methods=['get'], url_path='pending-schedules')
    def pending_schedules(self, request):
        now = timezone.now()
        pending = ReportSchedule.objects.filter(
            next_run__lte=now,
            is_active=True
        )
        serializer = self.get_serializer(pending, many=True)
        return Response(serializer.data)

class DashboardViewSet(viewsets.ModelViewSet):
    queryset = Dashboard.objects.all()
    serializer_class = DashboardSerializer
    
    @action(detail=True, methods=['get'], url_path='data')
    def dashboard_data(self, request, pk=None):
        dashboard = self.get_object()
        
        # Based on dashboard config, fetch data
        data = {}
        
        if 'production_stats' in dashboard.config.get('widgets', []):
            data['production_stats'] = {
                'total_vineyards': Vineyard.objects.count(),
                'total_harvests': Harvest.objects.count(),
                'active_batches': FermentationBatch.objects.filter(status='active').count(),
                'completed_batches': FermentationBatch.objects.filter(status='completed').count(),
            }
        
        if 'inventory_alerts' in dashboard.config.get('widgets', []):
            data['inventory_alerts'] = {
                'critical_alerts': StockAlert.objects.filter(severity='critical', resolved=False).count(),
                'low_alerts': StockAlert.objects.filter(severity='low', resolved=False).count(),
            }
        
        if 'sales_forecast' in dashboard.config.get('widgets', []):
            # This would come from analytics module
            data['sales_forecast'] = [
                {'month': 'Jan', 'forecast': 150},
                {'month': 'Feb', 'forecast': 180},
                {'month': 'Mar', 'forecast': 210},
            ]
        
        return Response(data)