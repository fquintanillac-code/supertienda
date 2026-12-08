from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from operaciones import views as op_views

urlpatterns = [
    path('', op_views.inicio, name='inicio'),
    path('catalogo/', op_views.catalogo_productos, name='catalogo_productos'),
    path('comentarios/', op_views.lista_comentarios, name='lista_comentarios'),
    path('comentarios/nuevo/', op_views.enviar_comentario, name='enviar_comentario'),
    path('admin/', admin.site.urls),
    path('operaciones/', include('operaciones.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
