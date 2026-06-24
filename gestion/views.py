from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required # Importación obligatoria
from .forms import ProductoForm

@login_required # Restringe el acceso: si no ha iniciado sesión, es redirigido
def registrar_producto_view(request):
    if request.method == 'POST':
        form = ProductoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('registrar_producto')
    else:
        form = ProductoForm()
    
    return render(request, 'gestion/registro.html', {'form': form})