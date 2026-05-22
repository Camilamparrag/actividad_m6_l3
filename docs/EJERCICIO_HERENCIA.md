# Ejercicio práctico: Herencia de plantillas en Django

Crea una **nueva página** llamada "Acerca de" que herede de `base.html`.

---

## Requisitos

- Usar `{% extends "base.html" %}`
- Usar `{% block title %}` y `{% block content %}`
- Usar `{% url %}` para los enlaces (no rutas hardcodeadas)
- Usar `{% for %}` y `{% if %}` en la plantilla
- Agregar la nueva página al navbar de `base.html`

---

## Paso a paso

### 1. Crear la vista en `miapp/views.py`

Agrega esta función **antes** del `def index`:

```python
def acerca(request):
    integrantes = [
        {"nombre": "Ana", "rol": "Desarrolladora"},
        {"nombre": "Luis", "rol": "Diseñador"},
        {"nombre": "Sofía", "rol": "Tester"},
    ]
    return render(request, "miapp/acerca.html", {"integrantes": integrantes})
```

### 2. Crear la ruta en `miapp/urls.py`

Agrega esta línea **dentro de** `urlpatterns`:

```python
path("acerca/", views.acerca, name="acerca"),
```

### 3. Crear el template `miapp/templates/miapp/acerca.html`

```html
{% extends "base.html" %}

{% block title %}Acerca de - Mi Proyecto Django{% endblock %}

{% block content %}
<div class="row">
    <div class="col-lg-8 mx-auto">
        <div class="card shadow-sm">
            <div class="card-body p-4">
                <h2 class="card-title mb-4">Acerca de este proyecto</h2>
                <p class="lead">
                    Este es un proyecto educativo para aprender herencia de plantillas en Django.
                </p>
                <hr>
                <h4>Equipo</h4>
                <ul>
                {% for integrante in integrantes %}
                    <li>{{ integrante.nombre }} — {{ integrante.rol }}</li>
                {% endfor %}
                </ul>
            </div>
        </div>
    </div>
</div>
{% endblock %}
```

### 4. Agregar enlace en el navbar de `base.html`

En `miapp/templates/base.html`, dentro del `<ul class="navbar-nav">`, **después** del enlace a Formulario, agrega:

```html
                    <li class="nav-item">
                        <a class="nav-link" href="{% url 'acerca' %}">Acerca de</a>
                    </li>
```

### 5. Probar

```bash
source .venv/bin/activate
python manage.py runserver
```

Abre http://127.0.0.1:8000/acerca/

---

## Checklist de verificación

- [ ] ¿La página muestra el header, navbar y footer de `base.html`?
- [ ] ¿El título de la pestaña dice "Acerca de - Mi Proyecto Django"?
- [ ] ¿El navbar tiene un enlace "Acerca de" que funciona?
- [ ] ¿La lista de integrantes se renderiza con `{% for %}`?
- [ ] ¿El footer se ve igual que en las otras páginas?
- [ ] Si cambio el footer en `base.html`, ¿se actualiza en esta página también? (DRY)

---

## Bonus (si quieres más práctica)

1. Usa `{% if forloop.first %}` para poner la clase `fw-bold` al primer integrante.
2. Ordena los integrantes alfabéticamente en la vista con `sorted()` antes de pasarlos al template.
3. Agrega un `{% block extra_css %}` en `base.html` y úsalo en `acerca.html` para cambiar el color del título a verde.
