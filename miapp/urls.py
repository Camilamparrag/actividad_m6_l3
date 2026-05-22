from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("formulario/", views.formulario, name="formulario"),
    path("acerca/", views.acerca, name="acerca"),
    path("productos/", views.productos, name="productos"),
]
