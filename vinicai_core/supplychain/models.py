from django.db import models
from django.contrib.auth import get_user_model
from production.models import Harvest
from inventory.models import WineProduct

User = get_user_model()

class Supplier(models.Model):
    name = models.CharField(max_length=255)
    contact_person = models.CharField(max_length=255)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    materials_provided = models.TextField()
    reliability_rating = models.FloatField(default=0.0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

class Shipment(models.Model):
    STATUS_CHOICES = [
        ('scheduled', 'Scheduled'),
        ('in_transit', 'In Transit'),
        ('delivered', 'Delivered'),
        ('delayed', 'Delayed'),
    ]
    
    supplier = models.ForeignKey(Supplier, on_delete=models.CASCADE, related_name='shipments', null=True, blank=True)
    shipment_type = models.CharField(max_length=50, choices=[('inbound', 'Inbound'), ('outbound', 'Outbound')])
    contents = models.TextField()
    scheduled_departure = models.DateTimeField()
    scheduled_arrival = models.DateTimeField()
    actual_departure = models.DateTimeField(null=True, blank=True)
    actual_arrival = models.DateTimeField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='scheduled')
    tracking_number = models.CharField(max_length=100, blank=True)
    notes = models.TextField(blank=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.get_shipment_type_display()} Shipment ({self.id})"

class DistributionRoute(models.Model):
    name = models.CharField(max_length=255)
    origin = models.CharField(max_length=255)
    destination = models.CharField(max_length=255)
    distance_km = models.FloatField()
    estimated_duration = models.DurationField()
    cost_per_shipment = models.DecimalField(max_digits=10, decimal_places=2)
    preferred = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

class RouteOptimization(models.Model):
    route = models.ForeignKey(DistributionRoute, on_delete=models.CASCADE)
    optimization_date = models.DateTimeField(auto_now_add=True)
    savings_percentage = models.FloatField()
    details = models.JSONField()  # Stores optimization details

    def __str__(self):
        return f"Optimization for {self.route.name} on {self.optimization_date}"