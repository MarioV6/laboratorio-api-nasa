import requests
import environ
import os
from pathlib import Path

env = environ.Env()
BASE_DIR = Path(__file__).resolve().parent.parent
environ.Env.read_env(os.path.join(BASE_DIR, '.env'))

def obtener_datos_nasa():
    api_key = env('NASA_API_KEY') 
    url = f"https://api.nasa.gov/planetary/apod?api_key={api_key}"
    try:
        response = requests.get(url, timeout=10)
        return response.json() if response.status_code == 200 else {"error": f"Status {response.status_code}"}
    except Exception as e:
        return {"error": str(e)}


def crear_registro_nasa(datos):
   
    return {"mensaje": "Datos recibidos por mi servicio", "datos_guardados": datos}


def actualizar_registro_nasa(datos):
    
    return {"mensaje": "Registro actualizado en mi API", "info_nueva": datos}