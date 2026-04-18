from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import NegocioViewSet

router = DefaultRouter()
router.register('', NegocioViewSet, basename='negocio')

urlpatterns = [
    path('', include(router.urls)),
]