# PROYECTO INTEGRAL: ALKE WALLET (MÓDULO 7)
# Desarrollado por: Raul Alejandro Azocar Molina

# ---------------------------------------------------------
# 1. CONFIGURACIÓN GLOBAL (websolutions_platform/settings.py)
# ---------------------------------------------------------
import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
SECRET_KEY = 'django-insecure-tu-clave-aqui'
DEBUG = True
ALLOWED_HOSTS = []

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'gestion',
]

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True

STATIC_URL = 'static/'
STATICFILES_DIRS = [os.path.join(BASE_DIR, 'static')]
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'


# ---------------------------------------------------------
# 2. MODELOS DE DATOS (gestion/models.py)
# ---------------------------------------------------------
from django.db import models

class Cliente(models.Model):
    nombre = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    telefono = models.CharField(max_length=20, blank=True, null=True)

    def __str__(self):
        return self.nombre

class Cuenta(models.Model):
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE, related_name='cuentas')
    numero_cuenta = models.CharField(max_length=20, unique=True)
    saldo = models.DecimalField(max_digits=12, decimal_places=2, default=0.00)

    def __str__(self):
        return f"{self.numero_cuenta} - {self.cliente.nombre}"


# ---------------------------------------------------------
# 3. VISTAS Y LÓGICA (gestion/views.py)
# ---------------------------------------------------------
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView
from .models import Cliente

class ClienteListView(ListView):
    model = Cliente
    template_name = 'gestion/cliente_list.html'
    context_object_name = 'clientes'

class ClienteCreateView(CreateView):
    model = Cliente
    fields = ['nombre', 'email', 'telefono']
    template_name = 'gestion/cliente_form.html'
    success_url = reverse_lazy('cliente_list')


# ---------------------------------------------------------
# 4. PLANTILLA DE LISTADO (gestion/templates/gestion/cliente_list.html)
# ---------------------------------------------------------
{% load static %}
<!DOCTYPE html>
<html>
<head>
    <title>Alke Wallet - Clientes</title>
    <link rel="stylesheet" href="{% static 'style.css' %}">
</head>
<body>
    <h1>Billetera Digital - Clientes</h1>
    <a href="{% url 'cliente_create' %}">Registrar Nuevo</a>
    <table>
        <tr><th>Nombre</th><th>Email</th></tr>
        {% for c in clientes %}
        <tr><td>{{ c.nombre }}</td><td>{{ c.email }}</td></tr>
        {% endfor %}
    </table>
</body>
</html>


# ---------------------------------------------------------
# 5. DOCUMENTACIÓN FINAL (README.md)
# ---------------------------------------------------------
# Alke Wallet - GDC_AlkeWallet

## Descripción
Aplicación fintech para la gestión de activos financieros desarrollada con Django 6.x en Windows 11.

## Guía de Instalación
1. Crear entorno: `python -m venv venv`
2. Activar: `.\venv\Scripts\activate`
3. Instalar: `pip install django`
4. Migrar: `python manage.py makemigrations` y `python manage.py migrate`
5. Ejecutar: `python manage.py runserver`

## Verificación Técnica (Shell)
```python
from gestion.models import Cliente
# Prueba de ORM
Cliente.objects.create(nombre="Raul", email="raul@example.com")
# Prueba SQL Raw
raw_data = Cliente.objects.raw("SELECT * FROM gestion_cliente")