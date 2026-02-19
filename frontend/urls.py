from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),  # ← CAMBIAR AQUÍ
    path('contacto/', views.contacto, name='contacto'),
]
