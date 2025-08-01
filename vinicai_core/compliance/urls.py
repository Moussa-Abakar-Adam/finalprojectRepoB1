from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ComplianceRequirementViewSet, ComplianceRecordViewSet, ComplianceReportViewSet
router = DefaultRouter()
router.register(r'requirements', ComplianceRequirementViewSet, basename='compliancerequirement')
router.register(r'records', ComplianceRecordViewSet, basename='compliancerecord')
router.register(r'reports', ComplianceReportViewSet, basename='compliancereport')
urlpatterns = [
    path('', include(router.urls)),
]


