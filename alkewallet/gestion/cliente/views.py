from django.shortcuts import render, redirect, get_object_or_404
from ..models import Cliente

def lista_clientes(request):
  clientes = Cliente.objects.all()
  return render(
    request, 'clientes/lista_clientes.html', {"clientes": clientes})

def detalle_cliente(request):
  pass