from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import TrainedModelViewSet, DataSourceViewSet

router = DefaultRouter()
router.register(r'models', TrainedModelViewSet, basename='trainedmodel')
router.register(r'data-sources', DataSourceViewSet, basename='datasource')

urlpatterns = [
    path('', include(router.urls)),
]