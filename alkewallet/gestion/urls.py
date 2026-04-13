from django.urls import path
from django.contrib.auth import views as auth_views
from .forms import LoginForm
from .cliente.views import (
  lista_clientes, detalle_cliente, crear_cliente, 
  detalle_cuenta, editar_cliente, eliminar_cliente)

urlpatterns = [
  path('accounts/login/', auth_views.LoginView.as_view(
        authentication_form=LoginForm), name='login'),
  path('accounts/logout/', auth_views.LogoutView.as_view(), name='logout'),
  path('clientes/', lista_clientes, name='clientes'),
  path('detalle_cliente/<int:cliente_id>/', detalle_cliente, name='detalle_cliente'),
  path('crear_cliente/', crear_cliente, name='crear_cliente'),
  path('detalle_cuenta/<int:cuenta_id>/', detalle_cuenta, name='detalle_cuenta'),
  path('editar_cliente/<int:cliente_id>/', editar_cliente, name='editar_cliente'),
  path('eliminar_cliente/<int:cliente_id>/', eliminar_cliente, name='eliminar_cliente'),
]