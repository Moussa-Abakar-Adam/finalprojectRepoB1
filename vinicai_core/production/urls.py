from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    VineyardViewSet,
    HarvestViewSet,
    FermentationBatchViewSet,
    FermentationReadingViewSet
)

router = DefaultRouter()
router.register(r'vineyards', VineyardViewSet)
router.register(r'harvests', HarvestViewSet)
router.register(r'batches', FermentationBatchViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('batches/<int:batch_pk>/readings/', 
         FermentationReadingViewSet.as_view({
             'get': 'list', 
             'post': 'create'
         }), 
         name='batch-readings'),
]