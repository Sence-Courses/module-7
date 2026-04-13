from django import forms
from django.contrib.auth.forms import AuthenticationForm
from .models import Cliente, TipoCuenta, Cuenta, TipoTransaccion, Transaccion

class LoginForm(AuthenticationForm):
  def __init__(self, *args, **kwargs):
    super().__init__(*args, **kwargs)
    self.fields['username'].widget.attrs.update({
      'class': 'form-control'
    })
    self.fields['password'].widget.attrs.update({
      'class': 'form-control'
    })

class ClienteForm(forms.ModelForm):
  class Meta:
    model = Cliente
    fields = ['nombre', 'edad', 'email', 'telefono']
    widgets = {
      'nombre': forms.TextInput(attrs={'class': 'form-control'}),
      'edad': forms.NumberInput(attrs={'min': '12', 'max': '120'}),
      'email': forms.EmailInput(attrs={'class': 'form-control',
            'placeholder': 'ej. abc@email.com',}),
      'telefono': forms.TextInput(attrs={'class': 'form-control',
                'type': 'tel', 'placeholder': '+56xxxxxxxxx',}),
    }

class CuentaForm(forms.ModelForm):
  class Meta:
    model = Cuenta
    fields = ['numero', 'tipo', 'saldo']
    widgets = {
      'numero': forms.NumberInput(attrs={'class': 'form-control'}),
      'tipo': forms.Select(attrs={'class': 'form-control'}),
      'saldo': forms.NumberInput(attrs={'class': 'form-control',
        'min': 0, 'max': 1000000000}),
    }

class TransaccionForm(forms.ModelForm):
  class Meta:
    model = Transaccion
    fields = ['monto', 'tipo']
    widgets = {
      'monto': forms.NumberInput(attrs={'class': 'form-control',
        'min': 0, 'max': 1000000000}),
      'tipo': forms.Select(attrs={'class': 'form-control'}),
    }