from django.contrib import admin
from django.urls import path, include
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView, SpectacularRedocView

urlpatterns = [
    path('admin/',          admin.site.urls),

    # API endpoints
    path('api/auth/',       include('usuarios.urls')),
    path('api/negocios/',   include('negocios.urls')),
    path('api/servicios/',  include('servicios.urls')),
    path('api/clientes/',   include('clientes.urls')),
    path('api/reservas/',   include('reservas.urls')),

    # Swagger docs
    path('api/schema/',     SpectacularAPIView.as_view(),        name='schema'),
    path('api/docs/',       SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
    path('api/redoc/',      SpectacularRedocView.as_view(url_name='schema'),   name='redoc'),
]

# Admin personalizado
admin.site.site_header  = 'ReservaAPI — Panel Admin'
admin.site.site_title   = 'ReservaAPI'
admin.site.index_title  = 'Gestión de reservas · Ángel David'