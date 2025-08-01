from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import SalesRecordViewSet, MarketAnalysisViewSet, ConsumerPreferenceViewSet

router = DefaultRouter()
router.register(r'sales-records', SalesRecordViewSet, basename='salesrecord')
router.register(r'market-analysis', MarketAnalysisViewSet, basename='marketanalysis')
router.register(r'consumer-preferences', ConsumerPreferenceViewSet, basename='consumerpreference')
urlpatterns = [
    path('', include(router.urls)),
]