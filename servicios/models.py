from django.db import models
from negocios.models import Negocio

class Servicio(models.Model):
    negocio     = models.ForeignKey(Negocio, on_delete=models.CASCADE, related_name='servicios')
    nombre      = models.CharField(max_length=200)
    descripcion = models.TextField(blank=True)
    duracion    = models.PositiveIntegerField(help_text='Duración en minutos')
    precio      = models.DecimalField(max_digits=10, decimal_places=2)
    activo      = models.BooleanField(default=True)
    creado      = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name        = 'Servicio'
        verbose_name_plural = 'Servicios'
        ordering            = ['nombre']

    def __str__(self):
        return f'{self.nombre} — {self.negocio.nombre} (RD${self.precio})'