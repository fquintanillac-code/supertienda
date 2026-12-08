from django.contrib import admin
from .models import Producto

@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ('codigo', 'nombre', 'marca', 'presentacion', 'costo_compra', 'precio_venta')
    search_fields = ('codigo', 'nombre', 'marca')
    list_filter = ('marca', 'presentacion')
    list_editable = ('precio_venta', 'costo_compra')