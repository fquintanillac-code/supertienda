from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse
from django.template.loader import render_to_string
from django.contrib import messages
from xhtml2pdf import pisa
from .models import Venta, Comentario
from inventario.models import Producto

def generar_pdf_xhtml2pdf(request, venta_id):
    venta = get_object_or_404(Venta, id=venta_id)
    context = {'venta': venta}
    html_string = render_to_string('ventas/factura_pdf.html', context)
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'inline; filename="factura_{venta.id}.pdf"'
    pisa_status = pisa.CreatePDF(html_string, dest=response)
    if pisa_status.err:
        return HttpResponse(f'Error al generar el PDF <pre>{html_string}</pre>', status=500)
    return response

# --- PÁGINAS PÚBLICAS (INCISO 11) ---

def inicio(request):
    productos_destacados = Producto.objects.filter(activo=True)[:4]
    ultimos_comentarios = Comentario.objects.all()[:3]
    return render(request, 'publico/inicio.html', {
        'productos_destacados': productos_destacados,
        'ultimos_comentarios': ultimos_comentarios,
    })

def catalogo_productos(request):
    productos = Producto.objects.filter(activo=True)
    return render(request, 'publico/catalogo.html', {'productos': productos})

def lista_comentarios(request):
    comentarios = Comentario.objects.all()
    return render(request, 'publico/comentarios.html', {'comentarios': comentarios})

def enviar_comentario(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre', '').strip()
        contenido = request.POST.get('contenido', '').strip()
        if contenido:
            Comentario.objects.create(
                nombre=nombre if nombre else None,
                contenido=contenido
            )
            messages.success(request, '¡Gracias! Tu comentario ha sido publicado.')
            return redirect('lista_comentarios')
        else:
            messages.error(request, 'Por favor escribe el contenido del comentario.')
    return render(request, 'publico/enviar_comentario.html')
