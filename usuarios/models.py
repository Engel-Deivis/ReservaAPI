from django.contrib.auth.models import AbstractUser
from django.db import models

class Usuario(AbstractUser):
    ROLES = [
        ('admin',    'Administrador'),
        ('negocio',  'Dueño de negocio'),
        ('cliente',  'Cliente'),
    ]

    email    = models.EmailField(unique=True)
    telefono = models.CharField(max_length=20, blank=True)
    rol      = models.CharField(max_length=20, choices=ROLES, default='negocio')
    avatar   = models.ImageField(upload_to='avatars/', blank=True, null=True)
    activo   = models.BooleanField(default=True)
    creado   = models.DateTimeField(auto_now_add=True)

    USERNAME_FIELD  = 'email'
    REQUIRED_FIELDS = ['username']

    class Meta:
        verbose_name        = 'Usuario'
        verbose_name_plural = 'Usuarios'

    def __str__(self):
        return f'{self.get_full_name()} ({self.email})'