from django.contrib import admin
from django.urls import path, include, re_path
from django.conf import settings
from django.views.static import serve
from operaciones import views as op_views

urlpatterns = [
    path('', op_views.inicio, name='inicio'),
    path('catalogo/', op_views.catalogo_productos, name='catalogo_productos'),
    path('comentarios/', op_views.lista_comentarios, name='lista_comentarios'),
    path('comentarios/nuevo/', op_views.enviar_comentario, name='enviar_comentario'),
    path('admin/', admin.site.urls),
    path('operaciones/', include('operaciones.urls')),
    re_path(r'^media/(?P<path>.*)$', serve, {'document_root': settings.MEDIA_ROOT}),
]
