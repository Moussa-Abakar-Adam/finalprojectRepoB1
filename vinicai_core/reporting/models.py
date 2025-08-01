from django.db import models
from django.contrib.auth import get_user_model
from analytics.models import TrainedModel

User = get_user_model()

class ReportTemplate(models.Model):
    REPORT_TYPES = [
        ('production', 'Production Report'),
        ('inventory', 'Inventory Report'),
        ('sales', 'Sales Report'),
        ('financial', 'Financial Report'),
        ('custom', 'Custom Report'),
    ]
    
    name = models.CharField(max_length=255)
    report_type = models.CharField(max_length=50, choices=REPORT_TYPES)
    template_file = models.FileField(upload_to='report_templates/', null=True, blank=True)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    parameters = models.JSONField(default=dict, blank=True)  # For storing report parameters

    def __str__(self):
        return f"{self.name} ({self.get_report_type_display()})"

class GeneratedReport(models.Model):
    name = models.CharField(max_length=255)
    report_template = models.ForeignKey(ReportTemplate, on_delete=models.SET_NULL, null=True, blank=True)
    report_type = models.CharField(max_length=50, choices=ReportTemplate.REPORT_TYPES)
    file = models.FileField(upload_to='generated_reports/')
    generated_at = models.DateTimeField(auto_now_add=True)
    generated_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    parameters = models.JSONField(default=dict, blank=True)
    schedule = models.ForeignKey('ReportSchedule', on_delete=models.SET_NULL, null=True, blank=True)

    class Meta:
        ordering = ['-generated_at']

    def __str__(self):
        return f"{self.name} ({self.generated_at})"

class ReportSchedule(models.Model):
    FREQUENCY_CHOICES = [
        ('daily', 'Daily'),
        ('weekly', 'Weekly'),
        ('monthly', 'Monthly'),
        ('quarterly', 'Quarterly'),
    ]
    
    name = models.CharField(max_length=255)
    report_template = models.ForeignKey(ReportTemplate, on_delete=models.CASCADE)
    frequency = models.CharField(max_length=20, choices=FREQUENCY_CHOICES)
    next_run = models.DateTimeField()
    recipients = models.TextField(help_text="Comma-separated list of email addresses")
    created_at = models.DateTimeField(auto_now_add=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    is_active = models.BooleanField(default=True)
    last_run = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"{self.name} ({self.frequency})"

class Dashboard(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    config = models.JSONField()  # Stores dashboard configuration
    created_at = models.DateTimeField(auto_now_add=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    is_public = models.BooleanField(default=False)

    def __str__(self):
        return self.name