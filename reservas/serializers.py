from rest_framework import serializers
from .models import Reserva

class ReservaSerializer(serializers.ModelSerializer):
    cliente_nombre  = serializers.CharField(source='cliente.nombre',   read_only=True)
    servicio_nombre = serializers.CharField(source='servicio.nombre',  read_only=True)
    negocio_nombre  = serializers.CharField(source='negocio.nombre',   read_only=True)
    estado_display  = serializers.CharField(source='get_estado_display', read_only=True)

    class Meta:
        model  = Reserva
        fields = '__all__'
        read_only_fields = ['id', 'creado', 'actualizado', 'precio_final']

    def validate(self, data):
        # Verificar disponibilidad
        existe = Reserva.objects.filter(
            negocio = data.get('negocio'),
            fecha   = data.get('fecha'),
            hora    = data.get('hora'),
        ).exclude(estado='cancelada')

        if self.instance:
            existe = existe.exclude(pk=self.instance.pk)

        if existe.exists():
            raise serializers.ValidationError(
                'Ya existe una reserva para ese negocio en esa fecha y hora'
            )
        return data