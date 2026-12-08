from django.db import models
from django.core.validators import RegexValidator

validador_dpi = RegexValidator(
    regex=r'^\d{13}$',
    message="El DPI debe contener exactamente 13 dígitos numéricos."
)

class Cliente(models.Model):
    dpi = models.CharField(max_length=13, unique=True, validators=[validador_dpi], verbose_name="DPI")
    nombres = models.CharField(max_length=100, verbose_name="Nombres")
    apellidos = models.CharField(max_length=100, verbose_name="Apellidos")
    telefonos = models.CharField(max_length=20, verbose_name="Teléfonos")
    email = models.EmailField(unique=True, verbose_name="Email")
    direccion = models.TextField(verbose_name="Dirección")
    activo = models.BooleanField(default=True, verbose_name="Activo")

    def __str__(self):
        return f"{self.nombres} {self.apellidos} (DPI: {self.dpi})"


class Vendedor(models.Model):
    dpi = models.CharField(max_length=13, unique=True, validators=[validador_dpi], verbose_name="DPI")
    nombres = models.CharField(max_length=100, verbose_name="Nombres")
    apellidos = models.CharField(max_length=100, verbose_name="Apellidos")
    telefonos = models.CharField(max_length=20, verbose_name="Teléfonos")
    email = models.EmailField(unique=True, verbose_name="Email")
    direccion = models.TextField(verbose_name="Dirección")
    activo = models.BooleanField(default=True, verbose_name="Activo")

    class Meta:
        verbose_name = "Vendedor"
        verbose_name_plural = "Vendedores"

    def __str__(self):
        return f"{self.nombres} {self.apellidos} (DPI: {self.dpi})"
