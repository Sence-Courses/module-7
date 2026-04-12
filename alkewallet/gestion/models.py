from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from django.contrib.auth.models import User
from django.utils import timezone

class Cliente(models.Model):
  nombre = models.CharField(max_length=80)
  edad = models.IntegerField(
    validators=[MinValueValidator(12), MaxValueValidator(120)]  )
  email = models.EmailField(unique=True)
  telefono = models.CharField(max_length=13, blank=True, null=True)
  ejecutivo = models.ForeignKey(User, on_delete=models.SET_NULL, null=True,)

  def __str__(self):
    return self.nombre

class TipoCuenta(models.Model):
  codigo = models.CharField(max_length=2, primary_key=True)
  nombre = models.CharField(max_length=50, unique=True)
  
  def __str__(self):
    return f'{self.codigo} - {self.nombre}'

class Cuenta(models.Model):
  numero = models.CharField(unique=True, max_length=20)
  tipo = models.ForeignKey(
    TipoCuenta, on_delete=models.CASCADE, default=None
  )
  saldo = models.DecimalField(max_digits=10, decimal_places=2, default=0)
  cliente = models.ForeignKey(
    Cliente, on_delete=models.CASCADE
  )

  def __str__(self):
    return self.numero

class TipoTransaccion(models.Model):
  codigo = models.CharField(max_length=2, primary_key=True)
  nombre = models.CharField(max_length=50, unique=True)
  
  def __str__(self):
    return f'{self.codigo} - {self.nombre}'

class Transaccion(models.Model):
  monto = models.DecimalField(max_digits=10, decimal_places=2)
  tipo = models.ForeignKey(
    TipoTransaccion, on_delete=models.CASCADE
  )
  fecha = models.DateTimeField(default=timezone.now)
  cuenta = models.ForeignKey(
    Cuenta, on_delete=models.CASCADE
  )