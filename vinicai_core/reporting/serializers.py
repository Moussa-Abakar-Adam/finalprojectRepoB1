from rest_framework import serializers
from .models import ReportTemplate, GeneratedReport, ReportSchedule, Dashboard
from django.contrib.auth import get_user_model

User = get_user_model()

class ReportTemplateSerializer(serializers.ModelSerializer):
    created_by = serializers.SlugRelatedField(
        slug_field='username', 
        queryset=User.objects.all(),
        required=False
    )
    report_type_display = serializers.CharField(source='get_report_type_display', read_only=True)
    
    class Meta:
        model = ReportTemplate
        fields = '__all__'
        read_only_fields = ['created_at']

class GeneratedReportSerializer(serializers.ModelSerializer):
    generated_by = serializers.SlugRelatedField(
        slug_field='username', 
        queryset=User.objects.all(),
        required=False
    )
    report_type_display = serializers.CharField(source='get_report_type_display', read_only=True)
    file_url = serializers.SerializerMethodField()
    
    class Meta:
        model = GeneratedReport
        fields = '__all__'
        read_only_fields = ['generated_at', 'file']
    
    def get_file_url(self, obj):
        if obj.file:
            return self.context['request'].build_absolute_uri(obj.file.url)
        return None

class ReportScheduleSerializer(serializers.ModelSerializer):
    created_by = serializers.SlugRelatedField(
        slug_field='username', 
        queryset=User.objects.all(),
        required=False
    )
    frequency_display = serializers.CharField(source='get_frequency_display', read_only=True)
    
    class Meta:
        model = ReportSchedule
        fields = '__all__'
        read_only_fields = ['created_at', 'last_run']

class DashboardSerializer(serializers.ModelSerializer):
    created_by = serializers.SlugRelatedField(
        slug_field='username', 
        queryset=User.objects.all(),
        required=False
    )
    
    class Meta:
        model = Dashboard
        fields = '__all__'
        read_only_fields = ['created_at']