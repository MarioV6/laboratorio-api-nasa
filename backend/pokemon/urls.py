from django.urls import path
from . import views 

urlpatterns = [
   
    path('test-nasa/', views.mi_servicio_propio, name='test_nasa'),
]