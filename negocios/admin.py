from django.contrib import admin
from .models import Negocio

@admin.register(Negocio)
class NegocioAdmin(admin.ModelAdmin):
    list_display   = ['nombre', 'tipo', 'provincia', 'verificado', 'activo', 'creado']
    list_filter    = ['tipo', 'provincia', 'verificado', 'activo']
    search_fields  = ['nombre', 'email', 'telefono']
    ordering       = ['-creado']
    list_editable  = ['verificado', 'activo']