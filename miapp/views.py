from django.shortcuts import render
from .forms import ContactoForm


def index(request):
    return render(request, "miapp/index.html")


def acerca(request):
    integrantes = [
        {"nombre": "Ana", "rol": "Desarrolladora"},
        {"nombre": "Luis", "rol": "Diseñador"},
        {"nombre": "Sofía", "rol": "Tester"},
    ]
    return render(request, "miapp/acerca.html", {"integrantes": integrantes})


def formulario(request):
    submitted = False
    if request.method == "POST":
        form = ContactoForm(request.POST)
        if form.is_valid():
            submitted = True
            context = {
                "form": ContactoForm(),
                "submitted": submitted,
                "nombre": form.cleaned_data["nombre"],
                "email": form.cleaned_data["email"],
                "mensaje": form.cleaned_data["mensaje"],
            }
            return render(request, "miapp/formulario.html", context)
    else:
        form = ContactoForm()
    return render(request, "miapp/formulario.html", {"form": form, "submitted": submitted})


def productos(request):
    productos_lista = [
        {"nombre": "PC", "categoria": "Tecnologia"},
        {"nombre": "PC1", "categoria": "Tecnologia"},
        {"nombre": "PC2", "categoria": "Tecnologia"},
    ]
    return render(request, "miapp/productos.html", {"productos": productos_lista})