from django.contrib import admin
from .models import ComplianceRequirement, ComplianceRecord, ComplianceReport
@admin.register(ComplianceRequirement)
class ComplianceRequirementAdmin(admin.ModelAdmin):
    list_display = ('name', 'region', 'category')
    list_filter = ('region', 'category')
    search_fields = ('name', 'description')
@admin.register(ComplianceRecord)
class ComplianceRecordAdmin(admin.ModelAdmin):
    list_display = ('requirement', 'status', 'checked_at')
    list_filter = ('status', 'requirement__region')
    search_fields = ('requirement__name', 'notes')
@admin.register(ComplianceReport)
class ComplianceReportAdmin(admin.ModelAdmin):
    list_display = ('title', 'period_start', 'period_end', 'passed_count', 'failed_count')
    list_filter = ('period_start', 'period_end')