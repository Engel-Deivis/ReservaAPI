from rest_framework import viewsets, permissions, filters, status
from rest_framework.decorators import action
from rest_framework.response import Response
from drf_spectacular.utils import extend_schema, OpenApiParameter
from drf_spectacular.types import OpenApiTypes
from django.utils import timezone
from .models import Reserva
from .serializers import ReservaSerializer
import datetime

@extend_schema(tags=['Reservas'])
class ReservaViewSet(viewsets.ModelViewSet):
    queryset         = Reserva.objects.all()
    serializer_class = ReservaSerializer
    filter_backends  = [filters.SearchFilter, filters.OrderingFilter]
    search_fields    = ['cliente__nombre', 'servicio__nombre', 'estado']
    ordering_fields  = ['fecha', 'hora', 'creado']

    def get_permissions(self):
        if self.action == 'disponibilidad':
            return [permissions.AllowAny()]
        return [permissions.IsAuthenticated()]

    def get_queryset(self):
        qs = Reserva.objects.all()

        negocio = self.request.query_params.get('negocio')
        fecha   = self.request.query_params.get('fecha')
        estado  = self.request.query_params.get('estado')

        if negocio: qs = qs.filter(negocio=negocio)
        if fecha:   qs = qs.filter(fecha=fecha)
        if estado:  qs = qs.filter(estado=estado)

        return qs

    @extend_schema(
        summary='Verificar disponibilidad',
        description='Retorna los horarios disponibles para un negocio en una fecha específica',
        parameters=[
            OpenApiParameter('negocio_id', OpenApiTypes.INT,  description='ID del negocio'),
            OpenApiParameter('fecha',      OpenApiTypes.DATE, description='Fecha (YYYY-MM-DD)'),
        ]
    )
    @action(detail=False, methods=['get'])
    def disponibilidad(self, request):
        negocio_id = request.query_params.get('negocio_id')
        fecha      = request.query_params.get('fecha')

        if not negocio_id or not fecha:
            return Response(
                { 'ok': False, 'error': 'negocio_id y fecha son requeridos' },
                status=status.HTTP_400_BAD_REQUEST
            )

        reservadas = Reserva.objects.filter(
            negocio_id = negocio_id,
            fecha      = fecha,
        ).exclude(estado='cancelada').values_list('hora', flat=True)

        # Horarios disponibles 8am - 6pm cada 30 min
        todos   = []
        inicio  = datetime.time(8, 0)
        fin     = datetime.time(18, 0)
        actual  = inicio

        while actual <= fin:
            todos.append({
                'hora':        actual.strftime('%H:%M'),
                'disponible':  actual not in reservadas,
            })
            dt = datetime.datetime.combine(datetime.date.today(), actual)
            dt += datetime.timedelta(minutes=30)
            actual = dt.time()

        return Response({
            'ok':          True,
            'negocio_id':  negocio_id,
            'fecha':       fecha,
            'horarios':    todos,
            'disponibles': sum(1 for h in todos if h['disponible']),
        })

    @extend_schema(summary='Cancelar reserva')
    @action(detail=True, methods=['post'])
    def cancelar(self, request, pk=None):
        reserva = self.get_object()
        if reserva.estado == 'cancelada':
            return Response({ 'ok': False, 'error': 'Ya está cancelada' }, status=400)
        reserva.estado = 'cancelada'
        reserva.save()
        return Response({ 'ok': True, 'mensaje': 'Reserva cancelada exitosamente' })

    @extend_schema(summary='Confirmar reserva')
    @action(detail=True, methods=['post'])
    def confirmar(self, request, pk=None):
        reserva = self.get_object()
        reserva.estado = 'confirmada'
        reserva.save()
        return Response({ 'ok': True, 'mensaje': 'Reserva confirmada' })