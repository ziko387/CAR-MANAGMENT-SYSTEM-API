from django.urls import path,include
from rest_framework.routers import DefaultRouter
from .views import CarItemView

router = DefaultRouter()
router.register('car-items', CarItemView, basename='car-items')

urlpatterns = [
    path('', include(router.urls)),  
]