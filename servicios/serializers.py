from rest_framework import serializers
from .models import Servicio

class ServicioSerializer(serializers.ModelSerializer):
    negocio_nombre = serializers.CharField(source='negocio.nombre', read_only=True)
    duracion_texto = serializers.SerializerMethodField()

    class Meta:
        model  = Servicio
        fields = '__all__'
        read_only_fields = ['id', 'creado']

    def get_duracion_texto(self, obj):
        h = obj.duracion // 60
        m = obj.duracion % 60
        if h and m: return f'{h}h {m}min'
        if h:       return f'{h}h'
        return f'{m}min'