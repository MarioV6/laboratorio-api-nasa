from rest_framework.decorators import api_view
from rest_framework.response import Response
from .services import obtener_datos_nasa, crear_registro_nasa, actualizar_registro_nasa

@api_view(['GET', 'POST', 'PUT'])
def mi_servicio_propio(request): 
    if request.method == 'GET':
        datos = obtener_datos_nasa()
        return Response({"status": "GET OK", "info": datos})
    elif request.method == 'POST':
        
        resultado = crear_registro_nasa(request.data)
        return Response(resultado, status=201)

    elif request.method == 'PUT':
        resultado = actualizar_registro_nasa(request.data)
        return Response(resultado)