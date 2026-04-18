from django.db import models
from usuarios.models import Usuario

class Negocio(models.Model):
    TIPOS = [
        ('salon',      'Salón de belleza'),
        ('barberia',   'Barbería'),
        ('clinica',    'Clínica / Consultorio'),
        ('restaurante','Restaurante'),
        ('spa',        'Spa'),
        ('otro',       'Otro'),
    ]

    propietario  = models.ForeignKey(Usuario, on_delete=models.CASCADE, related_name='negocios')
    nombre       = models.CharField(max_length=200)
    tipo         = models.CharField(max_length=20, choices=TIPOS)
    descripcion  = models.TextField(blank=True)
    direccion    = models.CharField(max_length=300)
    provincia    = models.CharField(max_length=100)
    telefono     = models.CharField(max_length=20)
    email        = models.EmailField(blank=True)
    whatsapp     = models.CharField(max_length=20, blank=True)
    logo         = models.ImageField(upload_to='logos/', blank=True, null=True)
    activo       = models.BooleanField(default=True)
    verificado   = models.BooleanField(default=False)
    creado       = models.DateTimeField(auto_now_add=True)
    actualizado  = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name        = 'Negocio'
        verbose_name_plural = 'Negocios'
        ordering            = ['-creado']

    def __str__(self):
        return f'{self.nombre} ({self.get_tipo_display()})'