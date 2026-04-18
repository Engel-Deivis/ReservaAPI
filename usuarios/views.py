from rest_framework import status, generics, serializers
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.authtoken.models import Token
from drf_spectacular.utils import extend_schema, OpenApiExample, inline_serializer
from .serializers import RegistroSerializer, LoginSerializer, UsuarioSerializer
from .models import Usuario

@extend_schema(
    tags=['Auth'],
    summary='Registrar nuevo usuario',
    description='Crea una cuenta nueva. Roles disponibles: admin, negocio, cliente',
    request=RegistroSerializer,
    responses={201: inline_serializer(
        name='RegistroResponse',
        fields={
            'ok':      serializers.BooleanField(),
            'mensaje': serializers.CharField(),
            'token':   serializers.CharField(),
            'usuario': UsuarioSerializer(),
        }
    )},
    examples=[
        OpenApiExample('Ejemplo registro', value={
            'email': 'angel@novalink.dev',
            'username': 'angeldavid',
            'first_name': 'Ángel',
            'last_name': 'David',
            'telefono': '+1 (829) 555-0001',
            'rol': 'negocio',
            'password': 'solcraft2025',
            'password2': 'solcraft2025',
        })
    ]
)
@api_view(['POST'])
@permission_classes([AllowAny])
def registro(request):
    serializer = RegistroSerializer(data=request.data)
    if serializer.is_valid():
        user  = serializer.save()
        token, _ = Token.objects.get_or_create(user=user)
        return Response({
            'ok':      True,
            'mensaje': 'Usuario registrado exitosamente',
            'token':   token.key,
            'usuario': UsuarioSerializer(user).data,
        }, status=status.HTTP_201_CREATED)
    return Response({ 'ok': False, 'errores': serializer.errors }, status=status.HTTP_400_BAD_REQUEST)


@extend_schema(
    tags=['Auth'],
    summary='Iniciar sesión',
    description='Retorna un token de autenticación válido',
    request=LoginSerializer,
    responses={200: inline_serializer(
        name='LoginResponse',
        fields={
            'ok':      serializers.BooleanField(),
            'token':   serializers.CharField(),
            'usuario': UsuarioSerializer(),
        }
    )},
)
@api_view(['POST'])
@permission_classes([AllowAny])
def login(request):
    serializer = LoginSerializer(data=request.data)
    if serializer.is_valid():
        user  = serializer.validated_data['user']
        token, _ = Token.objects.get_or_create(user=user)
        return Response({
            'ok':      True,
            'token':   token.key,
            'usuario': UsuarioSerializer(user).data,
        })
    return Response({ 'ok': False, 'errores': serializer.errors }, status=status.HTTP_400_BAD_REQUEST)


@extend_schema(tags=['Auth'], summary='Cerrar sesión')
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def logout(request):
    request.user.auth_token.delete()
    return Response({ 'ok': True, 'mensaje': 'Sesión cerrada' })


@extend_schema(tags=['Auth'], summary='Perfil del usuario autenticado')
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def perfil(request):
    return Response({ 'ok': True, 'data': UsuarioSerializer(request.user).data })