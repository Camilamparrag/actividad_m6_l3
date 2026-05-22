# Guía completa de Tags y Filtros de plantillas Django

## 1. Tags de estructura

### `{% extends %}`
Herencia: declara que esta plantilla extiende de otra.
```html
{% extends "base.html" %}
```
⚠️ **Debe ser la primera línea del archivo.**

### `{% block %}`
Define un área que las plantillas hijas pueden sobrescribir.
```html
{% block nombre %}contenido por defecto{% endblock %}
```
```html
{% block title %}Mi Sitio{% endblock title %}
```

### `{% include %}`
Inserta el contenido de otra plantilla.
```html
{% include "navbar.html" %}
{% include "footer.html" with year=2026 %}
```

---

## 2. Tags de variables

### `{{ variable }}`
Muestra el valor de una variable.
```html
{{ nombre }}
{{ usuario.email }}
{{ lista.0 }}
```

### `{% verbatim %}`
Escapa el renderizado de tags Django (útil para documentación).
```html
{% verbatim %}
    {{ esto_no_se_evalua }}  {# se muestra literal #}
{% endverbatim %}
```

---

## 3. Tags de iteración

### `{% for %}`
```html
{% for item in lista %}
    <p>{{ item }}</p>
{% empty %}
    <p>No hay elementos.</p>
{% endfor %}
```

**Variables disponibles dentro del bucle:**

| Variable | Descripción |
|---|---|
| `forloop.counter` | Número de iteración (empieza en 1) |
| `forloop.counter0` | Número de iteración (empieza en 0) |
| `forloop.first` | `True` si es la primera iteración |
| `forloop.last` | `True` si es la última iteración |
| `forloop.revcounter` | Iteraciones restantes (empieza en total) |

```html
{% for item in items %}
    {% if forloop.first %}<ul>{% endif %}
    <li class="{% if forloop.last %}fw-bold{% endif %}">{{ item }}</li>
    {% if forloop.last %}</ul>{% endif %}
{% endfor %}
```

### `{% regroup %}`
Agrupa una lista por un atributo.
```html
{% regroup ciudades by pais as ciudades_por_pais %}
{% for grupo in ciudades_por_pais %}
    <h3>{{ grupo.grouper }}</h3>
    <ul>
    {% for ciudad in grupo.list %}
        <li>{{ ciudad.nombre }}</li>
    {% endfor %}
    </ul>
{% endfor %}
```

---

## 4. Tags de condicionales

### `{% if %}`, `{% elif %}`, `{% else %}`
```html
{% if usuario.is_authenticated %}
    <p>Bienvenido, {{ usuario.username }}</p>
{% elif usuario.is_anonymous %}
    <p>Invitado</p>
{% else %}
    <p>Error</p>
{% endif %}
```

**Operadores:** `==`, `!=`, `<`, `>`, `<=`, `>=`, `in`, `not in`, `and`, `or`, `not`

```html
{% if edad >= 18 and pais == "CL" %}
    <p>Puedes votar en Chile.</p>
{% endif %}
```

### `{% ifchanged %}`
Muestra contenido solo si cambió entre iteraciones.
```html
{% for item in items %}
    {% ifchanged item.categoria %}
        <h2>{{ item.categoria }}</h2>
    {% endifchanged %}
    <p>{{ item.nombre }}</p>
{% endfor %}
```

---

## 5. Tags de URLs

### `{% url %}`
Genera una URL a partir del nombre de la ruta (nunca hardcodees URLs).
```html
<a href="{% url 'formulario' %}">Ir al formulario</a>
<a href="{% url 'detalle' id=item.pk %}">Ver detalle</a>
```

### `{% static %}`
Genera URL para archivos estáticos (CSS, JS, imágenes).
```html
{% load static %}
<link rel="stylesheet" href="{% static 'css/estilos.css' %}">
<img src="{% static 'img/logo.png' %}" alt="Logo">
```

### `{% csrf_token %}`
Token de protección CSRF — obligatorio en formularios POST.
```html
<form method="post">
    {% csrf_token %}
    ...
</form>
```

---

## 6. Tags de fechas

### `{% now %}`
Muestra la fecha/hora actual.
```html
{% now "Y" %}               {# 2026 #}
{% now "d/m/Y H:i" %}       {# 22/05/2026 15:30 #}
{% now "F j, Y" %}          {# May 22, 2026 #}
```

**Formato como variable:**
```html
{% now "Y" as año_actual %}
<p>&copy; {{ año_actual }} Mi Empresa</p>
```

---

## 7. Tags de carga

### `{% load %}`
Carga bibliotecas de tags personalizadas o de aplicaciones.
```html
{% load static %}
{% load humanize %}
{% load mis_tags_personalizados %}
```

---

## 8. Tags de comentarios

### `{% comment %}`
Comentario de varias líneas (no se renderiza en HTML).
```html
{% comment %}
    Esto es un comentario
    de varias líneas
    que no aparece en el HTML final
{% endcomment %}
```

### `{# #}`
Comentario de una sola línea.
```html
{# esto es un comentario #}
```

---

## 9. Tags de herencia

### `{{ block.super }}`
Incluye el contenido del bloque padre dentro de la plantilla hija.
```html
{% block content %}
    {{ block.super }}        {# primero muestra lo del padre #}
    <p>Contenido adicional de la hija.</p>
{% endblock %}
```

---

## 10. Tags de operaciones

### `{% with %}`
Asigna una variable para usar dentro de un bloque.
```html
{% with total=items|length %}
    <p>Hay {{ total }} elementos.</p>
{% endwith %}
```

### `{% lorem %}`
Genera texto Lorem Ipsum (para pruebas).
```html
{% lorem %}                         {# 1 párrafo #}
{% lorem 3 p %}                     {# 3 párrafos #}
{% lorem 2 w random %}              {# 2 palabras aleatorias #}
```

---

## 11. Tags de traducción

### `{% trans %}`
Marca texto para traducción.
```html
{% load i18n %}
<h1>{% trans "Bienvenido" %}</h1>
```

### `{% blocktranslate %}`
Para bloques de texto traducible.
```html
{% blocktranslate %}
    Este es un texto largo
    que será traducido.
{% endblocktranslate %}
```

---

## 12. Filtros esenciales

### String
```html
{{ nombre|upper }}          {# MAYÚSCULAS #}
{{ nombre|lower }}          {# minúsculas #}
{{ nombre|title }}          {# Primera Letra En Mayúscula #}
{{ nombre|capfirst }}       {# Primera letra en mayúscula #}
{{ texto|truncatewords:10 }}{# Truncar a 10 palabras #}
{{ texto|truncatechars:50 }} {# Truncar a 50 caracteres #}
{{ texto|linebreaks }}      {# Convierte \n en <br> #}
{{ texto|safe }}            {# No escapa HTML (¡cuidado!) #}
{{ slug|slugify }}          {# convertir-a-slug #}
{{ texto|default:"N/A" }}   {# Valor por defecto si está vacío #}
```

### Números
```html
{{ numero|floatformat:2 }}  {# 3.1416 → 3.14 #}
{{ numero|filesizeformat }} {# 1024 → 1.0 KB #}
{{ numero|pluralize }}      {# 1 comentario, 2 comentarios #}
```

### Fechas
```html
{{ fecha|date:"d/m/Y" }}    {# 22/05/2026 #}
{{ fecha|time:"H:i" }}      {# 15:30 #}
{{ fecha|timesince }}       {# 2 hours, 3 minutes ago #}
```

### Listas
```html
{{ items|join:", " }}       {# a, b, c #}
{{ items|first }}           {# primer elemento #}
{{ items|last }}            {# último elemento #}
{{ items|length }}          {# cantidad de elementos #}
{{ items|slice:":2" }}      {# primeros 2 elementos #}
{{ items|dictsort:"nombre" }} {# ordenar por clave #}
```

### Condicionales
```html
{{ valor|yesno:"sí,no,tal vez" }}
{{ items|length_is:"3" }}
```

---

## Resumen rápido

| Tag | Para qué sirve |
|---|---|
| `{% extends %}` | Heredar de plantilla base |
| `{% block %}` | Área sobrescribible |
| `{% include %}` | Insertar fragmento |
| `{% for %}` | Iterar listas |
| `{% if %}` | Condicionales |
| `{% url %}` | Generar URL por nombre |
| `{% csrf_token %}` | Protección CSRF |
| `{% static %}` | Archivos estáticos |
| `{% now %}` | Fecha actual |
| `{% load %}` | Cargar librería de tags |
| `{% comment %}` | Comentario multi-línea |
| `{% with %}` | Variable temporal |
| `{% verbatim %}` | Escapar tags Django |
| `{{ block.super }}` | Contenido del bloque padre |
