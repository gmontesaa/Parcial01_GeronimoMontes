from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('registrar/', views.register_flight, name='register_flight'),
    path('listar/', views.list_flights, name='list_flights'),
    path('estadisticas/', views.stats_flights, name='stats_flights'),
]
