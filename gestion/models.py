from django.db import models

class Cliente(models.Model):
    """
    Represents a user of the Alke Wallet.
    """
    nombre = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    telefono = models.CharField(max_length=20, blank=True, null=True)

    def __str__(self):
        return self.nombre

class Cuenta(models.Model):
    """
    Represents a digital account belonging to a client.
    One client can have multiple accounts (One-to-Many).
    """
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE, related_name='cuentas')
    numero_cuenta = models.CharField(max_length=20, unique=True)
    saldo = models.DecimalField(max_digits=12, decimal_places=2, default=0.00)

    def __str__(self):
        return f"Account {self.numero_cuenta} - {self.cliente.nombre}"

class Transaccion(models.Model):
    """
    Represents a financial movement between accounts or a deposit/withdrawal.
    """
    cuenta = models.ForeignKey(Cuenta, on_delete=models.CASCADE, related_name='transacciones')
    monto = models.DecimalField(max_digits=12, decimal_places=2)
    tipo = models.CharField(max_length=10, choices=[('DEP', 'Deposit'), ('WIT', 'Withdrawal')])
    fecha = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.tipo} of {self.monto} on {self.fecha.strftime('%Y-%m-%d')}"