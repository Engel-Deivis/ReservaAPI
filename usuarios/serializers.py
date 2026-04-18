from rest_framework import serializers
from django.contrib.auth import authenticate
from .models import Usuario

class RegistroSerializer(serializers.ModelSerializer):
    password  = serializers.CharField(write_only=True, min_length=6)
    password2 = serializers.CharField(write_only=True)

    class Meta:
        model  = Usuario
        fields = ['email', 'username', 'first_name', 'last_name', 'telefono', 'rol', 'password', 'password2']

    def validate(self, data):
        if data['password'] != data['password2']:
            raise serializers.ValidationError('Las contraseñas no coinciden')
        return data

    def create(self, validated_data):
        validated_data.pop('password2')
        password = validated_data.pop('password')
        user     = Usuario(**validated_data)
        user.set_password(password)
        user.save()
        return user

class LoginSerializer(serializers.Serializer):
    email    = serializers.EmailField()
    password = serializers.CharField()

    def validate(self, data):
        user = authenticate(username=data['email'], password=data['password'])
        if not user:
            raise serializers.ValidationError('Credenciales incorrectas')
        if not user.activo:
            raise serializers.ValidationError('Cuenta desactivada')
        data['user'] = user
        return data

class UsuarioSerializer(serializers.ModelSerializer):
    class Meta:
        model  = Usuario
        fields = ['id', 'email', 'username', 'first_name', 'last_name', 'telefono', 'rol', 'creado']
        read_only_fields = ['id', 'creado']