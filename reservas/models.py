from django.db import models
from negocios.models import Negocio
from servicios.models import Servicio
from clientes.models import Cliente

class Reserva(models.Model):
    ESTADOS = [
        ('pendiente',   'Pendiente'),
        ('confirmada',  'Confirmada'),
        ('completada',  'Completada'),
        ('cancelada',   'Cancelada'),
        ('no_asistio',  'No asistió'),
    ]

    negocio     = models.ForeignKey(Negocio,  on_delete=models.CASCADE, related_name='reservas')
    servicio    = models.ForeignKey(Servicio, on_delete=models.CASCADE, related_name='reservas')
    cliente     = models.ForeignKey(Cliente,  on_delete=models.CASCADE, related_name='reservas')
    fecha       = models.DateField()
    hora        = models.TimeField()
    estado      = models.CharField(max_length=20, choices=ESTADOS, default='pendiente')
    notas       = models.TextField(blank=True)
    precio_final= models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    creado      = models.DateTimeField(auto_now_add=True)
    actualizado = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name        = 'Reserva'
        verbose_name_plural = 'Reservas'
        ordering            = ['-fecha', '-hora']
        unique_together     = ['negocio', 'fecha', 'hora']

    def __str__(self):
        return f'{self.cliente.nombre} → {self.servicio.nombre} ({self.fecha} {self.hora})'

    def save(self, *args, **kwargs):
        if not self.precio_final:
            self.precio_final = self.servicio.precio
        super().save(*args, **kwargs)