from django.contrib import admin
from .models import Supplier, Shipment, DistributionRoute, RouteOptimization
@admin.register(Supplier)
class SupplierAdmin(admin.ModelAdmin):
    list_display = ('name', 'contact_person', 'email', 'reliability_rating')
    search_fields = ('name', 'contact_person', 'email')
@admin.register(Shipment)
class ShipmentAdmin(admin.ModelAdmin):
    list_display = ('shipment_type', 'status', 'scheduled_arrival', 'actual_arrival')
    list_filter = ('shipment_type', 'status')
    search_fields = ('tracking_number', 'contents')
@admin.register(DistributionRoute)
class DistributionRouteAdmin(admin.ModelAdmin):
    list_display = ('name', 'origin', 'destination', 'distance_km', 'preferred')
    search_fields = ('name', 'origin', 'destination')
@admin.register(RouteOptimization)
class RouteOptimizationAdmin(admin.ModelAdmin):
    list_display = ('route', 'optimization_date', 'savings_percentage')
    list_filter = ('optimization_date',)