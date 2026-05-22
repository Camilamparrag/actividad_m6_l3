# Tutorial de Plantillas en Django

## Índice

1. [¿Qué son las plantillas en Django?](#1-qué-son-las-plantillas-en-django)
2. [Principio DRY y herencia de plantillas](#2-principio-dry-y-herencia-de-plantillas)
3. [El archivo `base.html`](#3-el-archivo-basehtml)
4. [Bloques (`{% block %}`)](#4-bloques--block-)
5. [Herencia con `{% extends %}`](#5-herencia-con--extends-)
6. [Inclusión con `{% include %}`](#6-inclusión-con--include-)
7. [Variables y contexto](#7-variables-y-contexto)
8. [Tags de plantilla útiles](#8-tags-de-plantilla-útiles)
9. [El footer como componente reutilizable](#9-el-footer-como-componente-reutilizable)
10. [Relación con el patrón MTV](#10-relación-con-el-patrón-mtv)
11. [Resumen](#11-resumen)

---

## 1. ¿Qué son las plantillas en Django?

Las **plantillas** (templates) son archivos HTML que contienen **etiquetas especiales** de Django para insertar datos dinámicos. Son la capa de presentación dentro del patrón **MTV (Model-Template-View)**.

```html
<!-- Ejemplo de plantilla simple -->
<h1>Hola, {{ nombre }}!</h1>
```

Las plantillas permiten separar la lógica de presentación de la lógica de negocio, facilitando el mantenimiento y la colaboración.

---

## 2. Principio DRY y herencia de plantillas

**DRY** significa **Don't Repeat Yourself** (No te repitas). En el contexto de plantillas web, esto significa que no debemos duplicar código HTML común (header, navbar, footer) en cada página.

La **herencia de plantillas** es la herramienta que Django proporciona para aplicar DRY:

- Creamos una **plantilla base** (`base.html`) con la estructura común.
- Las **plantillas hijas** extienden la base y solo definen el contenido específico.

**Sin herencia:**
```
pagina1.html (header, nav, content1, footer)
pagina2.html (header, nav, content2, footer)   ← repetido!
pagina3.html (header, nav, content3, footer)   ← repetido!
```

**Con herencia:**
```
base.html (header, nav, footer)
  ├── pagina1.html (solo content1)
  ├── pagina2.html (solo content2)
  └── pagina3.html (solo content3)
```

---

## 3. El archivo `base.html`

Es la **plantilla raíz** que contiene los elementos comunes a todas las páginas del sitio:

- **Header**: logotipo, título del sitio.
- **Navbar**: menú de navegación.
- **Footer**: información de copyright, enlaces.
- **Meta tags**: charset, viewport.
- **Carga de CSS/JS**: Bootstrap, estilos personalizados.
- **Bloques (`{% block %}`)**: espacios que las plantillas hijas pueden llenar.

Ejemplo de estructura de `base.html`:

```html
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>{% block title %}Mi Sitio{% endblock %}</title>
    <link href="css/bootstrap.min.css" rel="stylesheet">
</head>
<body>
    <header>
        <!-- Logo y título del sitio -->
    </header>

    <nav>
        <!-- Menú de navegación -->
    </nav>

    <main>
        {% block content %}
        <!-- Contenido específico de cada página -->
        {% endblock %}
    </main>

    <footer>
        <!-- Copyright, enlaces, información legal -->
    </footer>

    <script src="js/bootstrap.bundle.min.js"></script>
</body>
</html>
```

---

## 4. Bloques (`{% block %}`)

Los **bloques** son áreas marcadas en la plantilla base que las plantillas hijas pueden **sobrescribir**.

```html
{% block nombre_del_bloque %}
    Contenido por defecto (opcional)
{% endblock %}
```

**Características:**
- El contenido por defecto se muestra si la hija no lo redefine.
- Las hijas usan `{{ block.super }}` para incluir el contenido del bloque padre.
- Se pueden definir tantos bloques como se necesiten.

**Bloques comunes recomendados:**
| Bloque | Propósito |
|---|---|
| `{% block title %}` | Título de la pestaña del navegador |
| `{% block content %}` | Contenido principal de la página |
| `{% block extra_css %}` | CSS adicional por página |
| `{% block extra_js %}` | JavaScript adicional por página |
| `{% block sidebar %}` | Barra lateral (opcional) |

---

## 5. Herencia con `{% extends %}`

La etiqueta `{% extends %}` debe ser la **primera línea** de una plantilla hija. Indica qué plantilla base va a extender.

```html
{% extends "base.html" %}

{% block title %}Página de Inicio{% endblock %}

{% block content %}
    <h1>Bienvenido</h1>
    <p>Contenido específico de esta página.</p>
{% endblock %}
```

**Reglas importantes:**
- `{% extends %}` debe ir al inicio del archivo.
- Solo se puede heredar de **una** plantilla base.
- Los bloques en la hija reemplazan a los de la base.
- Si la hija no define un bloque, se usa el contenido por defecto de la base.

---

## 6. Inclusión con `{% include %}`

Para componentes muy específicos que no justifican herencia, usamos `{% include %}`:

```html
{% include "navbar.html" %}
{% include "footer.html" %}
```

**Diferencia entre `extends` e `include`:**

| `{% extends %}` | `{% include %}` |
|---|---|
| Herencia: la hija es una variante de la base | Composición: inserta un fragmento |
| Una sola base por plantilla | Múltiples includes por plantilla |
| Define la estructura completa | Aporta un componente parcial |

**En este proyecto usamos `extends` (herencia) en lugar de `include` para header, navbar y footer, lo que es más eficiente y semántico cuando la estructura es fija.**

---

## 7. Variables y contexto

Las vistas envían datos a las plantillas mediante un **diccionario de contexto**:

```python
# views.py
def index(request):
    contexto = {
        "nombre": "Ana",
        "edad": 25,
        "ciudades": ["Madrid", "Barcelona", "Valencia"]
    }
    return render(request, "miapp/index.html", contexto)
```

En la plantilla se accede con dobles llaves:

```html
<p>Nombre: {{ nombre }}</p>
<p>Edad: {{ edad }}</p>

<ul>
{% for ciudad in ciudades %}
    <li>{{ ciudad }}</li>
{% endfor %}
</ul>
```

**Filtros:** modifican la salida de una variable:
```html
{{ nombre|upper }}           <!-- MAYÚSCULAS -->
{{ mensaje|truncatewords:10 }}  <!-- Truncar a 10 palabras -->
{{ fecha|date:"d/m/Y" }}     <!-- Formatear fecha -->
```

---

## 8. Tags de plantilla útiles

### `{% for %}` — Iteración
```html
{% for item in lista %}
    <p>{{ item }}</p>
{% empty %}
    <p>No hay elementos.</p>
{% endfor %}
```

### `{% if %}` — Condicionales
```html
{% if usuario.is_authenticated %}
    <p>Bienvenido, {{ usuario.username }}</p>
{% else %}
    <p>Por favor, inicia sesión.</p>
{% endif %}
```

### `{% url %}` — Generación de URLs (recomendado sobre URLs hardcodeadas)
```html
<a href="{% url 'formulario' %}">Ir al formulario</a>
```

### `{% csrf_token %}` — Protección CSRF en formularios
```html
<form method="post">
    {% csrf_token %}
    ...
</form>
```

### `{% now %}` — Fecha/hora actual
```html
<p>&copy; {% now "Y" %} Mi Empresa</p>
```

### `{% verbatim %}` — Escapar tags de Django
```html
{% verbatim %}
    <p>Esto es código literal: {{ no_se_evalua }}</p>
{% endverbatim %}
```

---

## 9. El footer como componente reutilizable

El **footer** es un elemento ideal para aplicar DRY:

```html
<!-- En base.html -->
<footer class="bg-dark text-white text-center py-4 mt-5">
    <div class="container">
        <p class="mb-1">&copy; {% now "Y" %} Mi Proyecto Django.</p>
        <p class="mb-0 small">
            Django {{ django_version }} &middot; 
            Patrón MTV &middot; DRY &middot; Herencia de plantillas
        </p>
    </div>
</footer>
```

**Beneficios:**
- Cambias el footer **una vez** en `base.html` y se actualiza en **todas las páginas**.
- Mantienes consistencia visual en todo el sitio.
- Separas la responsabilidad del footer en un solo lugar.

---

## 10. Relación con el patrón MTV

Django sigue el patrón **MTV (Model-Template-View)**, una variación del clásico MVC:

| Componente | Rol | Archivo |
|---|---|---|
| **Model** | Datos y lógica de negocio (BD) | `models.py` |
| **Template** | Presentación (HTML + etiquetas Django) | `templates/*.html` |
| **View** | Lógica de control (conecta Model y Template) | `views.py` |

**Flujo de trabajo:**

```
Usuario → URL (urls.py) → View (views.py) → Model (models.py) → BD
                                                  ↓
                   Usuario ← Template (templates/*.html) ← View
```

1. El usuario solicita una URL.
2. `urls.py` dirige la petición a la `View` adecuada.
3. La `View` procesa la solicitud (consulta Model, procesa formularios).
4. La `View` pasa datos a la `Template` mediante un contexto.
5. La `Template` renderiza HTML y lo envía al usuario.

**Ejemplo concreto en este proyecto:**

```python
# urls.py
path("formulario/", views.formulario, name="formulario")

# views.py
def formulario(request):
    form = ContactoForm()
    return render(request, "miapp/formulario.html", {"form": form})

# templates/miapp/formulario.html
{% extends "base.html" %}
{% block content %}
    <form method="post">
        {% csrf_token %}
        {{ form.as_p }}
        <button type="submit">Enviar</button>
    </form>
{% endblock %}
```

---

## 11. Resumen

| Concepto | Descripción |
|---|---|
| **Plantilla** | Archivo HTML con etiquetas Django para datos dinámicos |
| **DRY** | No repetir código: la herencia evita duplicar header, nav, footer |
| **`base.html`** | Plantilla raíz con estructura común y bloques |
| **`{% block %}`** | Área que las hijas pueden sobrescribir |
| **`{% extends %}`** | Declara herencia desde una plantilla base |
| **`{% include %}`** | Inserta un fragmento de plantilla |
| **Contexto** | Diccionario que la view pasa a la template |
| **MTV** | Model-Template-View: separación de capas en Django |

**Conclusión:** La herencia de plantillas es la forma correcta de aplicar DRY en Django. Crea una `base.html` con header, navbar y footer, define bloques estratégicos, y haz que cada página extienda la base con solo su contenido específico.
