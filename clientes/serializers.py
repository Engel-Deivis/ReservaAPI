from rest_framework import serializers
from .models import Cliente

class ClienteSerializer(serializers.ModelSerializer):
    total_reservas = serializers.SerializerMethodField()

    class Meta:
        model  = Cliente
        fields = '__all__'
        read_only_fields = ['id', 'creado']

    def get_total_reservas(self, obj):
        return obj.reservas.count()