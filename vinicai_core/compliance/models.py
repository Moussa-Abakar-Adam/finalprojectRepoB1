# compliance/models.py
from django.db import models
from django.contrib.auth import get_user_model
from production.models import FermentationBatch
from inventory.models import WineProduct

User = get_user_model()

class ComplianceRequirement(models.Model):
    REGION_CHOICES = [
        ('eu', 'European Union'),
        ('us', 'United States'),
        ('ca', 'Canada'),
        ('au', 'Australia'),
        ('other', 'Other'),
    ]
    
    name = models.CharField(max_length=255)
    description = models.TextField()
    region = models.CharField(max_length=20, choices=REGION_CHOICES)
    category = models.CharField(max_length=100)
    reference_url = models.URLField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

class ComplianceRecord(models.Model):
    STATUS_CHOICES = [
        ('pass', 'Pass'),
        ('fail', 'Fail'),
        ('pending', 'Pending'),
        ('na', 'Not Applicable'),
    ]
    
    requirement = models.ForeignKey(ComplianceRequirement, on_delete=models.CASCADE)
    batch = models.ForeignKey(FermentationBatch, on_delete=models.CASCADE, null=True, blank=True)
    product = models.ForeignKey(WineProduct, on_delete=models.CASCADE, null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    checked_at = models.DateTimeField(auto_now_add=True)
    checked_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    notes = models.TextField(blank=True)
    evidence = models.FileField(upload_to='compliance_evidence/', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        if self.batch:
            return f"{self.requirement.name} for Batch {self.batch.batch_number}"
        elif self.product:
            return f"{self.requirement.name} for {self.product.name}"
        return self.requirement.name

class ComplianceReport(models.Model):
    title = models.CharField(max_length=255)
    generated_at = models.DateTimeField(auto_now_add=True)
    generated_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    file = models.FileField(upload_to='compliance_reports/')
    period_start = models.DateField()
    period_end = models.DateField()
    passed_count = models.IntegerField(default=0)
    failed_count = models.IntegerField(default=0)
    pending_count = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.title} ({self.period_start} to {self.period_end})"