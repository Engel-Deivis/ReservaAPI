from django.contrib import admin
from .models import Servicio

@admin.register(Servicio)
class ServicioAdmin(admin.ModelAdmin):
    list_display  = ['nombre', 'negocio', 'duracion', 'precio', 'activo']
    list_filter   = ['activo', 'negocio']
    search_fields = ['nombre', 'negocio__nombre']
    list_editable = ['activo', 'precio']