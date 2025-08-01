from django.contrib import admin
from .models import MaterialType, InventoryRecord, WineProduct, StockAlert

@admin.register(MaterialType)
class MaterialTypeAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'unit')
    list_filter = ('category',)
    search_fields = ('name', 'description')

@admin.register(InventoryRecord)
class InventoryRecordAdmin(admin.ModelAdmin):
    list_display = ('material', 'quantity', 'recorded_at', 'batch', 'is_adjustment')
    list_filter = ('is_adjustment', 'recorded_at')
    search_fields = ('material__name', 'batch__batch_number', 'notes')
    date_hierarchy = 'recorded_at'

@admin.register(WineProduct)
class WineProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'wine_type', 'vintage', 'quantity_bottles', 'last_stocked')
    list_filter = ('wine_type', 'vintage')
    search_fields = ('name', 'batch__batch_number')
    date_hierarchy = 'last_stocked'

@admin.register(StockAlert)
class StockAlertAdmin(admin.ModelAdmin):
    list_display = ('message', 'severity', 'created_at', 'resolved')
    list_filter = ('severity', 'resolved')
    search_fields = ('message', 'material__name', 'wine_product__name')
    date_hierarchy = 'created_at'
    actions = ['mark_resolved']

    def mark_resolved(self, request, queryset):
        queryset.update(resolved=True)
    mark_resolved.short_description = "Mark selected alerts as resolved"