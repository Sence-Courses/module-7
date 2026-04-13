from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from ..models import Cliente, Cuenta
from ..forms import ClienteForm, CuentaForm, TransaccionForm

@login_required
def lista_clientes(request):
  clientes = Cliente.objects.all()
  return render(
    request, 'clientes/lista_clientes.html', {"clientes": clientes})

@login_required
def detalle_cliente(request, cliente_id):
  cliente = get_object_or_404(Cliente, id=cliente_id, ejecutivo=request.user)
  cuentas = cliente.cuenta_set.all()

  if request.method == "POST":
    form = CuentaForm(request.POST)

    if form.is_valid():
      cuenta = form.save(commit=False)
      cuenta.cliente = cliente
      cuenta.save()

      return redirect('detalle_cliente', cliente_id=cliente.id)
  else:
    form = CuentaForm()

  return render(request, 'clientes/detalle_cliente.html', {
    'cliente': cliente,
    'cuentas': cuentas,
    'form': form
  })

@login_required
def crear_cliente(request):
  if request.method == "POST":
    form = ClienteForm(request.POST)

    if form.is_valid():
      cliente = form.save(commit=False)
      cliente.ejecutivo = request.user
      cliente.save()

      return redirect('clientes')
  else:
    form = ClienteForm()

  return render(request, 'clientes/crear_cliente.html', { 'form': form })

@login_required
def detalle_cuenta(request, cuenta_id):
  cuenta = get_object_or_404(Cuenta, id=cuenta_id)
  transacciones = cuenta.transaccion_set.all()

  if request.method == "POST":
    form = TransaccionForm(request.POST)

    if form.is_valid():
      transaccion = form.save(commit=False)
      transaccion.cuenta = cuenta
      transaccion.save()

      return redirect('detalle_cuenta', cuenta_id=cuenta.id)
  else:
    form = TransaccionForm()

  return render(request, 'clientes/detalle_cuenta.html', {
    'cuenta': cuenta,
    'transacciones': transacciones,
    'form': form
  })

@login_required
def editar_cliente(request, cliente_id):
  cliente = get_object_or_404(Cliente, id=cliente_id, ejecutivo=request.user)

  if request.method == 'POST':
    form = ClienteForm(request.POST, instance=cliente)
    
    if form.is_valid():
      form.save()
        
      return redirect('clientes')
  else:
    form = ClienteForm(instance=cliente)
        
  return render(request, 'clientes/editar_cliente.html', {'form': form})

@login_required
def eliminar_cliente(request, cliente_id):
  cliente = get_object_or_404(Cliente, id=cliente_id, ejecutivo=request.user)

  if request.method == 'POST':
    cliente.delete()

    return redirect('clientes')
  
  return render(request, 'clientes/eliminar_cliente.html', {"cliente":cliente})