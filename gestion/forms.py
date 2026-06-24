from django import forms
from .models import Producto

class ProductoForm(forms.ModelForm):
    class Meta:
        model = Producto
        fields = ['nombre', 'precio', 'descripcion']
        widgets = {
            'nombre': forms.TextInput(attrs={
                'class': 'form-control', 
                'placeholder': 'Ej. Laptop Gamer Pro'
            }),
            'precio': forms.NumberInput(attrs={
                'class': 'form-control', 
                'placeholder': '0.00',
                'step': '0.01'
            }),
            'descripcion': forms.Textarea(attrs={
                'class': 'form-control', 
                'placeholder': 'Escribe los detalles técnicos...',
                'rows': 3
            }),
        }
        labels = {
            'nombre': 'Nombre del Producto',
            'precio': 'Precio (S/.)',
            'descripcion': 'Descripción del Producto',
        }