from django.urls import path
from .views import index, categoria1, categoria2, categoria3, categoria4, categoria5, login, register, modPerfil, recuperarContrasena

urlpatterns = [
    path('', index, name='index'),
    path('categoria1/', categoria1, name='categoria1'),
    path('categoria2/', categoria2, name='categoria2'),
    path('categoria3/', categoria3, name='categoria3'),
    path('categoria4/', categoria4, name='categoria4'),
    path('categoria5/', categoria5, name='categoria5'),
    path('login/', login, name='login'),  # Placeholder for login view
    path('registro/', register, name='registro'),  # Placeholder for register view
    path('modPerfil/', modPerfil, name='modPerfil'),  # Placeholder for modPerfil view
    path('recuperarContrasena/', recuperarContrasena, name='recuperarContrasena'),  # Placeholder for recuperarContrasena view
]
