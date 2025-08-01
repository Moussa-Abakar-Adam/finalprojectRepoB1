from django.contrib import admin
from .models import SalesRecord, MarketAnalysis, ConsumerPreference
@admin.register(SalesRecord)
class SalesRecordAdmin(admin.ModelAdmin):
    list_display = ('product', 'date', 'units_sold', 'revenue', 'region')
    list_filter = ('date', 'region', 'sales_channel')
    search_fields = ('product__name',)
@admin.register(MarketAnalysis)
class MarketAnalysisAdmin(admin.ModelAdmin):
    list_display = ('title', 'source', 'sentiment_score', 'created_at')
    list_filter = ('source',)
    search_fields = ('title', 'content')
@admin.register(ConsumerPreference)
class ConsumerPreferenceAdmin(admin.ModelAdmin):
    list_display = ('preference_type', 'preference_value', 'preference_score')
    list_filter = ('preference_type',)
    search_fields = ('preference_value',)