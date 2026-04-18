from rest_framework import serializers
from .models import Negocio

class NegocioSerializer(serializers.ModelSerializer):
    propietario_nombre = serializers.CharField(source='propietario.get_full_name', read_only=True)
    tipo_display       = serializers.CharField(source='get_tipo_display', read_only=True)

    class Meta:
        model  = Negocio
        fields = '__all__'
        read_only_fields = ['id', 'propietario', 'creado', 'actualizado']