from rest_framework import viewsets, permissions, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from drf_spectacular.utils import extend_schema
from .models import Negocio
from .serializers import NegocioSerializer

@extend_schema(tags=['Negocios'])
class NegocioViewSet(viewsets.ModelViewSet):
    queryset         = Negocio.objects.filter(activo=True)
    serializer_class = NegocioSerializer
    filter_backends  = [filters.SearchFilter, filters.OrderingFilter]
    search_fields    = ['nombre', 'tipo', 'provincia', 'descripcion']
    ordering_fields  = ['nombre', 'creado']

    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            return [permissions.AllowAny()]
        return [permissions.IsAuthenticated()]

    def perform_create(self, serializer):
        serializer.save(propietario=self.request.user)

    @extend_schema(summary='Mis negocios')
    @action(detail=False, methods=['get'], permission_classes=[permissions.IsAuthenticated])
    def mis_negocios(self, request):
        negocios = Negocio.objects.filter(propietario=request.user)
        return Response(NegocioSerializer(negocios, many=True).data)