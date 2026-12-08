from django.urls import path
from . import views

urlpatterns = [
    path('ventas/<int:venta_id>/pdf-html/', views.generar_pdf_xhtml2pdf, name='generar_pdf_xhtml2pdf'),
]
