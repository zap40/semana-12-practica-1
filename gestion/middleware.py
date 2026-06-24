import time
from django.utils.deprecation import MiddlewareMixin
from django.contrib import messages

class ControlSesionOperativaMiddleware(MiddlewareMixin):
    def process_request(self, request):
        # Solo aplicamos el control si el usuario está autenticado
        if request.user.is_authenticated:
            ahora = time.time()
            # Recuperamos el registro de la última actividad en la sesión
            ultima_actividad = request.session.get('ultima_actividad')

            # Definimos un límite de inactividad operativa (Ejemplo: 5 minutos = 300 segundos)
            LIMITE_INACTIVIDAD = 300

            if ultima_actividad:
                inactividad = ahora - ultima_actividad
                # Si el usuario superó el tiempo límite, destruimos la sesión por seguridad
                if inactividad > LIMITE_INACTIVIDAD:
                    from django.contrib.auth import logout
                    logout(request)
                    messages.warning(request, "Su sesión ha sido cerrada automáticamente por inactividad.")
            
            # Actualizamos la estampa de tiempo con la actividad más reciente
            request.session['ultima_actividad'] = ahora