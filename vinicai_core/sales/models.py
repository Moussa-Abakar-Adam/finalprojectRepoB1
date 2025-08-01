# sales/models.py
from django.db import models
from django.contrib.auth import get_user_model
from inventory.models import WineProduct

User = get_user_model()

class SalesRecord(models.Model):
    REGION_CHOICES = [
        ('na', 'North America'),
        ('eu', 'Europe'),
        ('as', 'Asia'),
        ('sa', 'South America'),
        ('oc', 'Oceania'),
        ('af', 'Africa'),
    ]
    
    CHANNEL_CHOICES = [
        ('retail', 'Retail'),
        ('online', 'Online'),
        ('wholesale', 'Wholesale'),
        ('direct', 'Direct to Consumer'),
    ]
    
    product = models.ForeignKey(WineProduct, on_delete=models.CASCADE, related_name='sales')
    date = models.DateField()
    units_sold = models.IntegerField()
    revenue = models.DecimalField(max_digits=10, decimal_places=2)
    region = models.CharField(max_length=20, choices=REGION_CHOICES)
    sales_channel = models.CharField(max_length=20, choices=CHANNEL_CHOICES)
    recorded_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    recorded_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.product.name} - {self.date}"

class MarketAnalysis(models.Model):
    SOURCE_CHOICES = [
        ('internal', 'Internal Data'),
        ('social', 'Social Media'),
        ('market', 'Market Research'),
        ('competitor', 'Competitor Analysis'),
    ]
    
    title = models.CharField(max_length=255)
    content = models.TextField()
    source = models.CharField(max_length=20, choices=SOURCE_CHOICES)
    sentiment_score = models.FloatField(help_text="Sentiment score from -1 (negative) to 1 (positive)")
    keywords = models.JSONField(default=list, help_text="List of key terms identified")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    analyzed_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)

    def __str__(self):
        return self.title

class ConsumerPreference(models.Model):
    preference_type = models.CharField(max_length=100, choices=[
        ('varietal', 'Wine Varietal'),
        ('price', 'Price Point'),
        ('region', 'Geographic Region'),
        ('style', 'Wine Style'),
    ])
    preference_value = models.CharField(max_length=255)
    preference_score = models.FloatField(help_text="Strength of preference from 0 to 1")
    source = models.ForeignKey(MarketAnalysis, on_delete=models.CASCADE, related_name='preferences')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.preference_type}: {self.preference_value} ({self.preference_score})"