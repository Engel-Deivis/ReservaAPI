from rest_framework import viewsets, permissions
from drf_spectacular.utils import extend_schema
from .models import Servicio
from .serializers import ServicioSerializer

@extend_schema(tags=['Servicios'])
class ServicioViewSet(viewsets.ModelViewSet):
    queryset         = Servicio.objects.filter(activo=True)
    serializer_class = ServicioSerializer

    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            return [permissions.AllowAny()]
        return [permissions.IsAuthenticated()]