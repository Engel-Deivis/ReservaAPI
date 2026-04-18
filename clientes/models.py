from django.db import models

class Cliente(models.Model):
    nombre   = models.CharField(max_length=200)
    email    = models.EmailField(unique=True)
    telefono = models.CharField(max_length=20)
    notas    = models.TextField(blank=True)
    creado   = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name        = 'Cliente'
        verbose_name_plural = 'Clientes'
        ordering            = ['nombre']

    def __str__(self):
        return f'{self.nombre} ({self.email})'