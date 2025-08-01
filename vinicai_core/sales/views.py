from rest_framework import viewsets
from .models import SalesRecord, MarketAnalysis, ConsumerPreference
from .serializers import SalesRecordSerializer, MarketAnalysisSerializer, ConsumerPreferenceSerializer
from users.permissions import RoleBasedPermission
class SalesRecordViewSet(viewsets.ModelViewSet):
    queryset = SalesRecord.objects.all()
    serializer_class = SalesRecordSerializer
    permission_classes = [RoleBasedPermission]
    required_roles = ['admin', 'analytics']
class MarketAnalysisViewSet(viewsets.ModelViewSet):
    queryset = MarketAnalysis.objects.all()
    serializer_class = MarketAnalysisSerializer
    permission_classes = [RoleBasedPermission]
    required_roles = ['admin', 'analytics']
class ConsumerPreferenceViewSet(viewsets.ModelViewSet):
    queryset = ConsumerPreference.objects.all()
    serializer_class = ConsumerPreferenceSerializer
    permission_classes = [RoleBasedPermission]
    required_roles = ['admin', 'analytics']