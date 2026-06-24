from django.contrib import admin
from .models import Producto

@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    # Campos que se mostrarán ordenados en columnas en la tabla principal
    list_display = ('nombre', 'precio', 'descripcion_corta', 'alerta_precio_alto')
    
    # Panel lateral derecho para filtrar registros operacionales
    list_filter = ('precio',)
    
    # Barra de búsqueda integrada por campos específicos
    search_fields = ('nombre', 'descripcion')
    
    # Restricción de seguridad: Campos protegidos contra escritura directa
    # readonly_fields no se guardan en DB tras la edición directa en el formulario
    readonly_fields = ('precio',)

    # ---- 1. CAMPO CALCULADO PERSONALIZADO (@admin.display) ----
    @admin.display(description='¿Es de Alto Costo?')
    def alerta_precio_alto(self, obj):
        """Devuelve un indicador visual si el producto supera un umbral."""
        if obj.precio and obj.precio > 500:
            return "⚠️ Alto Valor"
        return "✅ Estándar"

    @admin.display(description='Descripción Resumida')
    def descripcion_corta(self, obj):
        """Muestra los primeros 30 caracteres para no romper la UI del Admin."""
        if obj.descripcion:
            return obj.descripcion[:30] + "..." if len(obj.descripcion) > 30 else obj.descripcion
        return "-"

    # ---- 2. ACCIÓN MASIVA PERSONALIZADA (Bulk Action) ----
    actions = ['aplicar_descuento_masivo']

    # Cambia el texto descriptivo usando doble "%%" para escapar el símbolo de porcentaje:
    @admin.action(description='Aplicar 10%% de descuento a los productos seleccionados')
    def aplicar_descuento_masivo(self, request, queryset):
        """Acción operativa masiva para actualizar registros en lote de forma optimizada."""
        for producto in queryset:
            producto.precio = float(producto.precio) * 0.90
            producto.save()
        self.message_user(request, "Se ha aplicado un 10% de descuento de forma masiva.")

    # ---- 3. OPTIMIZACIÓN DE QUERIES (select_related) ----
    def get_queryset(self, request):
        """Sobreescribimos para optimizar las consultas a la base de datos."""
        qs = super().get_queryset(request)
        # Nota técnica: select_related() realiza un SQL JOIN para optimizar relaciones.
        # En este caso básico no tenemos llaves foráneas (ForeignKey), pero se deja la estructura
        # lista según la restricción técnica de la guía de laboratorio.
        return qs.select_related()