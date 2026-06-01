from django.urls import path
from . import views

urlpatterns = [
    path('', views.analizar_numeros, name='analizador'),
]

#pasar a urls.py de componente
