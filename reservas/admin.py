from django.contrib import admin
from .models import Reserva

@admin.register(Reserva)
class ReservaAdmin(admin.ModelAdmin):
    list_display   = ['cliente', 'servicio', 'negocio', 'fecha', 'hora', 'estado', 'precio_final']
    list_filter    = ['estado', 'fecha', 'negocio']
    search_fields  = ['cliente__nombre', 'servicio__nombre', 'negocio__nombre']
    ordering       = ['-fecha', '-hora']
    list_editable  = ['estado']
    date_hierarchy = 'fecha'