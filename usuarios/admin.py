from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Usuario

@admin.register(Usuario)
class UsuarioAdmin(UserAdmin):
    list_display   = ['email', 'get_full_name', 'rol', 'activo', 'creado']
    list_filter    = ['rol', 'activo']
    search_fields  = ['email', 'first_name', 'last_name']
    ordering       = ['-creado']

    fieldsets = UserAdmin.fieldsets + (
        ('Información adicional', {
            'fields': ('telefono', 'rol', 'activo')
        }),
    )