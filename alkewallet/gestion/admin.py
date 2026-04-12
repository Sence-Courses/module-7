from django.contrib import admin
from .models import Cliente, Cuenta, Transaccion, TipoCuenta, TipoTransaccion

admin.site.register(Cliente)
admin.site.register(TipoCuenta)
admin.site.register(Cuenta)
admin.site.register(TipoTransaccion)
admin.site.register(Transaccion)
