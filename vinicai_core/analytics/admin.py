from django.contrib import admin
from .models import TrainedModel, DataSource

@admin.register(TrainedModel)
class TrainedModelAdmin(admin.ModelAdmin):
    list_display = ('name', 'model_type', 'version', 'trained_at', 'is_active')
    list_filter = ('model_type', 'is_active')
    search_fields = ('name', 'description')
    date_hierarchy = 'trained_at'

@admin.register(DataSource)
class DataSourceAdmin(admin.ModelAdmin):
    list_display = ('name', 'source_type', 'uploaded_at', 'is_processed', 'row_count')
    list_filter = ('source_type', 'is_processed')
    search_fields = ('name', 'description')
    date_hierarchy = 'uploaded_at'