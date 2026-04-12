from django.urls import path
from django.contrib.auth import views as auth_views
from .forms import LoginForm
from .cliente.views import lista_clientes, detalle_cliente

urlpatterns = [
  path('accounts/login/', auth_views.LoginView.as_view(
        authentication_form=LoginForm), name='login'),
  path('accounts/logout/', auth_views.LogoutView.as_view(), name='logout'),
  path('clientes/', lista_clientes, name='clientes'),
  path('detalle_cliente/', detalle_cliente, name='cliente'),
]