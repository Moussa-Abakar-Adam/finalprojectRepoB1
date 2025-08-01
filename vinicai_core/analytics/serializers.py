from rest_framework import serializers
from .models import TrainedModel, DataSource
from django.contrib.auth import get_user_model

User = get_user_model()

class DataSourceSerializer(serializers.ModelSerializer):
    uploaded_by = serializers.SlugRelatedField(
        slug_field='username', 
        queryset=User.objects.all(),
        required=False
    )
    source_type_display = serializers.CharField(source='get_source_type_display', read_only=True)
    
    class Meta:
        model = DataSource
        fields = '__all__'
        read_only_fields = ['uploaded_at', 'is_processed', 'row_count']

class TrainedModelSerializer(serializers.ModelSerializer):
    trained_by = serializers.SlugRelatedField(
        slug_field='username', 
        queryset=User.objects.all(),
        required=False
    )
    model_type_display = serializers.CharField(source='get_model_type_display', read_only=True)
    
    class Meta:
        model = TrainedModel
        fields = '__all__'
        read_only_fields = ['trained_at', 'accuracy']