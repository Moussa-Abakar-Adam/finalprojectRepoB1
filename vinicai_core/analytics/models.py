from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class TrainedModel(models.Model):
    MODEL_TYPES = [
        ('sales', 'Sales Forecast'),
        ('inventory', 'Inventory Prediction'),
        ('anomaly', 'Anomaly Detection'),
    ]
    
    name = models.CharField(max_length=255)
    model_type = models.CharField(max_length=50, choices=MODEL_TYPES)
    version = models.CharField(max_length=50)
    accuracy = models.FloatField(null=True, blank=True)
    file_path = models.CharField(max_length=255)
    trained_at = models.DateTimeField(auto_now_add=True)
    trained_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    is_active = models.BooleanField(default=False)
    description = models.TextField(blank=True)

    class Meta:
        unique_together = ['name', 'version']
        ordering = ['-trained_at']

    def __str__(self):
        return f"{self.name} v{self.version}"

class DataSource(models.Model):
    SOURCE_TYPES = [
        ('csv', 'CSV File'),
        ('api', 'API Integration'),
        ('manual', 'Manual Entry'),
    ]
    
    name = models.CharField(max_length=255)
    source_type = models.CharField(max_length=50, choices=SOURCE_TYPES)
    file = models.FileField(upload_to='data_sources/', null=True, blank=True)
    description = models.TextField(blank=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)
    uploaded_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    is_processed = models.BooleanField(default=False)
    row_count = models.IntegerField(null=True, blank=True)

    class Meta:
        ordering = ['-uploaded_at']

    def __str__(self):
        return f"{self.name} ({self.get_source_type_display()})"