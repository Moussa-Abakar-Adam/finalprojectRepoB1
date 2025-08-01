from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class Vineyard(models.Model):
    name = models.CharField(max_length=255, unique=True)
    location = models.CharField(max_length=255)
    size_hectares = models.FloatField()
    grape_variety = models.CharField(max_length=100)
    manager = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

class Harvest(models.Model):
    vineyard = models.ForeignKey(Vineyard, on_delete=models.CASCADE, related_name='harvests')
    harvest_date = models.DateField()
    quantity_kg = models.FloatField()
    sugar_content = models.FloatField(verbose_name="Sugar Content (°Brix)")
    acidity = models.FloatField(verbose_name="Acidity (g/L Tartaric acid)")
    quality_rating = models.IntegerField(choices=[(i, str(i)) for i in range(1, 11)], null=True, blank=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-harvest_date']
        unique_together = ['vineyard', 'harvest_date']

class FermentationBatch(models.Model):
    STATUS_CHOICES = [
        ('active', 'Active'),
        ('completed', 'Completed'),
        ('problem', 'Problem Detected')
    ]
    
    harvest = models.ForeignKey(Harvest, on_delete=models.CASCADE, related_name='batches')
    batch_number = models.CharField(max_length=50, unique=True)
    start_date = models.DateTimeField()
    end_date = models.DateTimeField(null=True, blank=True)
    target_temperature = models.FloatField()
    target_ph = models.FloatField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-start_date']

class FermentationReading(models.Model):
    batch = models.ForeignKey(FermentationBatch, on_delete=models.CASCADE, related_name='readings')
    temperature = models.FloatField()
    ph = models.FloatField()
    sugar_level = models.FloatField(null=True, blank=True)
    reading_time = models.DateTimeField(auto_now_add=True)
    notes = models.TextField(blank=True)

    class Meta:
        ordering = ['-reading_time']
        get_latest_by = 'reading_time'