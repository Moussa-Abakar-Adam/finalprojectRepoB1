from django.db import models
from production.models import FermentationBatch

class MaterialType(models.Model):
    CATEGORY_CHOICES = [
        ('raw', 'Raw Material'),
        ('packaging', 'Packaging'),
        ('chemical', 'Chemical Additives'),
        ('other', 'Other Supplies'),
    ]
    
    name = models.CharField(max_length=100, unique=True)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    unit = models.CharField(max_length=20)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} ({self.unit})"

class InventoryRecord(models.Model):
    material = models.ForeignKey(MaterialType, on_delete=models.CASCADE, related_name='records')
    quantity = models.FloatField()
    recorded_at = models.DateTimeField(auto_now_add=True)
    batch = models.ForeignKey(
        FermentationBatch, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True,
        related_name='inventory_usage'
    )
    notes = models.TextField(blank=True)
    is_adjustment = models.BooleanField(default=False, help_text="Manual adjustment entry")

    class Meta:
        ordering = ['-recorded_at']
        indexes = [
            models.Index(fields=['recorded_at']),
            models.Index(fields=['material']),
        ]

class WineProduct(models.Model):
    WINE_TYPE_CHOICES = [
        ('red', 'Red Wine'),
        ('white', 'White Wine'),
        ('rose', 'Rosé Wine'),
        ('sparkling', 'Sparkling Wine'),
        ('dessert', 'Dessert Wine'),
    ]
    
    name = models.CharField(max_length=255)
    wine_type = models.CharField(max_length=20, choices=WINE_TYPE_CHOICES)
    vintage = models.IntegerField()
    batch = models.ForeignKey(FermentationBatch, on_delete=models.CASCADE, related_name='wine_products')
    quantity_bottles = models.IntegerField()
    bottle_size_ml = models.IntegerField(default=750)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    last_stocked = models.DateTimeField(null=True, blank=True)

    class Meta:
        unique_together = ['name', 'vintage', 'batch']
        ordering = ['name', '-vintage']

    def __str__(self):
        return f"{self.name} {self.vintage} ({self.quantity_bottles} bottles)"

class StockAlert(models.Model):
    SEVERITY_CHOICES = [
        ('low', 'Low Stock'),
        ('critical', 'Critical Stock'),
        ('expiring', 'Expiring Soon'),
    ]
    
    material = models.ForeignKey(MaterialType, on_delete=models.CASCADE, null=True, blank=True)
    wine_product = models.ForeignKey(WineProduct, on_delete=models.CASCADE, null=True, blank=True)
    message = models.TextField()
    severity = models.CharField(max_length=20, choices=SEVERITY_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)
    resolved = models.BooleanField(default=False)
    resolved_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ['-created_at']