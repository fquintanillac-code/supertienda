from django.db import models
from django.utils import timezone
from django.core.validators import MinValueValidator
from personas.models import Vendedor, Cliente
from inventario.models import Producto

class Venta(models.Model):
    fecha_hora = models.DateTimeField(default=timezone.now, verbose_name="Fecha y Hora")
    vendedor = models.ForeignKey(Vendedor, on_delete=models.PROTECT, verbose_name="Vendedor")
    cliente = models.ForeignKey(Cliente, on_delete=models.PROTECT, verbose_name="Cliente")

    @property
    def total(self):
        """Suma los subtotales de todos los detalles asociados a esta venta"""
        return sum(detalle.subtotal for detalle in self.detalles.all())

    def __str__(self):
        return f"Venta #{self.id} - {self.fecha_hora.strftime('%Y-%m-%d %H:%M')}"


class DetalleVenta(models.Model):
    venta = models.ForeignKey(Venta, related_name='detalles', on_delete=models.PROTECT, verbose_name="Venta")
    producto = models.ForeignKey(Producto, on_delete=models.PROTECT, verbose_name="Producto")
    cantidad = models.PositiveIntegerField(default=1, validators=[MinValueValidator(1)], verbose_name="Cantidad")
    precio_unitario = models.DecimalField(max_digits=10, decimal_places=2, default=0.00, verbose_name="Precio actual")

    @property
    def subtotal(self):
        return self.cantidad * self.precio_unitario

    def save(self, *args, **kwargs):
        if not self.precio_unitario and self.producto:
            self.precio_unitario = self.producto.precio_venta
        super().save(*args, **kwargs)

    class Meta:
        verbose_name = "Detalle de venta"
        verbose_name_plural = "Detalles de ventas"

    def __str__(self):
        return f"{self.producto.nombre} x {self.cantidad}"


class Comentario(models.Model):
    fecha = models.DateTimeField(default=timezone.now, verbose_name="Fecha")
    nombre = models.CharField(max_length=100, blank=True, null=True, verbose_name="Nombre (Opcional)")
    contenido = models.TextField(verbose_name="Contenido")

    class Meta:
        verbose_name = "Comentario"
        verbose_name_plural = "Comentarios"
        ordering = ['-fecha']

    def __str__(self):
        autor = self.nombre if self.nombre else "Anónimo"
        return f"Comentario de {autor} ({self.fecha.strftime('%d/%m/%Y')})"
