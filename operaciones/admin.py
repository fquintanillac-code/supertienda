from django.contrib import admin
from django.http import HttpResponse
from django.template.loader import render_to_string
from django.urls import reverse
from django.utils.html import format_html
from xhtml2pdf import pisa
from .models import Venta, DetalleVenta, Comentario

@admin.action(description="Generar informe PDF de las ventas seleccionadas")
def exportar_ventas_pdf(modeladmin, request, queryset):
    total_general = sum(v.total for v in queryset)
    html_string = render_to_string('ventas/reporte_ventas_pdf.html', {
        'ventas': queryset,
        'total_general': total_general
    })
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'inline; filename="reporte_ventas_seleccionadas.pdf"'
    pisa_status = pisa.CreatePDF(html_string, dest=response)
    if pisa_status.err:
        return HttpResponse('Error al generar el PDF del reporte', status=500)
    return response

class DetalleVentaInline(admin.TabularInline):
    model = DetalleVenta
    extra = 1
    readonly_fields = ('precio_unitario', 'subtotal')

@admin.register(Venta)
class VentaAdmin(admin.ModelAdmin):
    list_display = ('id', 'fecha_hora', 'vendedor', 'cliente', 'mostrar_total', 'boton_pdf')
    list_filter = ('fecha_hora', 'vendedor')
    search_fields = ('cliente__nombres', 'cliente__apellidos', 'cliente__dpi', 'vendedor__nombres', 'vendedor__apellidos')
    inlines = [DetalleVentaInline]
    readonly_fields = ('mostrar_total_form', 'boton_pdf')
    autocomplete_fields = ('vendedor', 'cliente')
    actions = [exportar_ventas_pdf]

    @admin.display(description="Total General")
    def mostrar_total(self, obj):
        return f"Q {obj.total:.2f}"

    @admin.display(description="Total General de la Venta")
    def mostrar_total_form(self, obj):
        if obj.pk is None:
            return "Q 0.00 (Guarde la venta primero para calcular los detalles)"
        return f"Q {obj.total:.2f}"

    @admin.display(description="Acciones PDF")
    def boton_pdf(self, obj):
        if obj.pk:
            url = reverse('generar_pdf_xhtml2pdf', args=[obj.id])
            return format_html(
                '<a class="button" href="{}" target="_blank" style="background-color: #417690; color: white; padding: 6px 12px; border-radius: 4px; text-decoration: none; font-weight: bold;">Factura</a>',
                url
            )
        return ""

@admin.register(DetalleVenta)
class DetalleVentaAdmin(admin.ModelAdmin):
    list_display = ('venta', 'producto', 'cantidad', 'precio_unitario', 'subtotal')
    list_filter = ('producto',)
    search_fields = ('producto__nombre', 'venta__id')

@admin.register(Comentario)
class ComentarioAdmin(admin.ModelAdmin):
    list_display = ('id', 'fecha', 'nombre', 'contenido')
    list_filter = ('fecha',)
    search_fields = ('nombre', 'contenido')

