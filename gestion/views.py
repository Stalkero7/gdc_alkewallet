from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView
from .models import Cliente

class ClienteListView(ListView):
    """Lists all registered clients."""
    model = Cliente
    template_name = 'gestion/cliente_list.html'
    context_object_name = 'clientes'

class ClienteCreateView(CreateView):
    """Form to register a new client."""
    model = Cliente
    fields = ['nombre', 'email', 'telefono']
    template_name = 'gestion/cliente_form.html'
    success_url = reverse_lazy('cliente_list')