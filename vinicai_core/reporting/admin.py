from django.contrib import admin
from .models import ReportTemplate, GeneratedReport, ReportSchedule, Dashboard

@admin.register(ReportTemplate)
class ReportTemplateAdmin(admin.ModelAdmin):
    list_display = ('name', 'report_type', 'created_at')
    list_filter = ('report_type', 'created_at')
    search_fields = ('name', 'description')

@admin.register(GeneratedReport)
class GeneratedReportAdmin(admin.ModelAdmin):
    list_display = ('name', 'report_type', 'generated_at', 'generated_by')
    list_filter = ('report_type', 'generated_at')
    search_fields = ('name',)
    date_hierarchy = 'generated_at'

@admin.register(ReportSchedule)
class ReportScheduleAdmin(admin.ModelAdmin):
    list_display = ('name', 'frequency', 'next_run', 'is_active')
    list_filter = ('frequency', 'is_active')
    search_fields = ('name', 'recipients')
    date_hierarchy = 'next_run'

@admin.register(Dashboard)
class DashboardAdmin(admin.ModelAdmin):
    list_display = ('name', 'is_public', 'created_at')
    list_filter = ('is_public',)
    search_fields = ('name', 'description')