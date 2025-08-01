from rest_framework import viewsets
from .models import ComplianceRequirement, ComplianceRecord, ComplianceReport
from .serializers import ComplianceRequirementSerializer, ComplianceRecordSerializer, ComplianceReportSerializer
from users.permissions import RoleBasedPermission
class ComplianceRequirementViewSet(viewsets.ModelViewSet):
    queryset = ComplianceRequirement.objects.all()
    serializer_class = ComplianceRequirementSerializer
    permission_classes = [RoleBasedPermission]
    required_roles = ['admin', 'production']
class ComplianceRecordViewSet(viewsets.ModelViewSet):
    queryset = ComplianceRecord.objects.all()
    serializer_class = ComplianceRecordSerializer
    permission_classes = [RoleBasedPermission]
    required_roles = ['admin', 'production']
class ComplianceReportViewSet(viewsets.ModelViewSet):
    queryset = ComplianceReport.objects.all()
    serializer_class = ComplianceReportSerializer
    permission_classes = [RoleBasedPermission]
    required_roles = ['admin', 'production']