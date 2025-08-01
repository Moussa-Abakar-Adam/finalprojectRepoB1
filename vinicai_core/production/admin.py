from django.contrib import admin
from .models import Vineyard, Harvest, FermentationBatch, FermentationReading

@admin.register(Vineyard)
class VineyardAdmin(admin.ModelAdmin):
    list_display = ('name', 'location', 'size_hectares', 'grape_variety', 'manager')
    list_filter = ('grape_variety', 'location')
    search_fields = ('name', 'manager__username')

@admin.register(Harvest)
class HarvestAdmin(admin.ModelAdmin):
    list_display = ('vineyard', 'harvest_date', 'quantity_kg', 'quality_rating')
    list_filter = ('harvest_date', 'quality_rating')
    search_fields = ('vineyard__name', 'notes')
    date_hierarchy = 'harvest_date'

@admin.register(FermentationBatch)
class FermentationBatchAdmin(admin.ModelAdmin):
    list_display = ('batch_number', 'harvest', 'status', 'start_date')
    list_filter = ('status', 'start_date')
    search_fields = ('batch_number', 'harvest__vineyard__name')
    readonly_fields = ('created_at', 'updated_at')

@admin.register(FermentationReading)
class FermentationReadingAdmin(admin.ModelAdmin):
    list_display = ('batch', 'temperature', 'ph', 'reading_time')
    list_filter = ('batch__status',)
    search_fields = ('batch__batch_number',)
    readonly_fields = ('reading_time',)