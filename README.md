# Actividad Módulo 6 — Lección 3

Proyecto Django 6.0 que demuestra el uso de **plantillas con herencia** (`base.html`), aplicación del principio **DRY**, patrón de diseño **MTV** y **formulario con validación backend**.

---

## Guía de levantamiento del proyecto

### 1. Clonar o acceder al proyecto

```bash
cd /workspaces/actividad_m6_l3
```

### 2. Activar el entorno virtual

```bash
source .venv/bin/activate
```

### 3. (Opcional) Recrear el entorno virtual desde cero

Si el entorno virtual no existe o quieres recrearlo:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install django==6.0.5
```

### 4. Verificar instalación

```bash
python --version          # Debe mostrar Python 3.12+
django-admin --version    # Debe mostrar 6.0.5
```

### 5. Ejecutar migraciones

```bash
python manage.py migrate
```

Crea la base de datos SQLite3 (`db.sqlite3`) con las tablas del sistema.

### 6. Iniciar el servidor de desarrollo

```bash
python manage.py runserver
```

### 7. Abrir en el navegador

- **Página de inicio:** http://127.0.0.1:8000/
- **Formulario de contacto:** http://127.0.0.1:8000/formulario/

---

## Estructura del proyecto

```
actividad_m6_l3/
├── .venv/                          # Entorno virtual (no incluido en git)
├── TUTORIAL_PLANTILLAS.md          # Tutorial detallado de plantillas Django
├── README.md                       # Este archivo
├── manage.py                       # CLI de Django
├── django_project/
│   ├── __init__.py
│   ├── settings.py                 # Configuración del proyecto
│   ├── urls.py                     # URLs raíz (incluye miapp.urls)
│   ├── asgi.py
│   └── wsgi.py
└── miapp/                          # Aplicación principal
    ├── __init__.py
    ├── admin.py
    ├── apps.py
    ├── forms.py                    # ContactoForm con validación backend
    ├── models.py
    ├── tests.py
    ├── urls.py                     # Rutas de la app
    ├── views.py                    # Vistas (index, formulario)
    └── templates/
        ├── base.html               # Plantilla base (header, navbar, footer)
        └── miapp/
            ├── index.html          # Página de inicio
            └── formulario.html     # Formulario de contacto
```

---

## Funcionalidades implementadas

### Plantilla base (`base.html`)
- **Header:** Título y descripción del proyecto.
- **Navbar:** Menú de navegación con Bootstrap.
- **Footer:** Copyright dinámico con `{% now "Y" %}`.
- **Bloques:** `{% block title %}`, `{% block content %}`.

### Herencia de plantillas (DRY)
- `index.html` y `formulario.html` extienden `base.html` con `{% extends %}`.
- Solo definen el contenido específico de cada página.

### Formulario con validación backend
- **Campos:** nombre, email, mensaje.
- **Validaciones en `forms.py`:**
  - Nombre: mínimo 3 caracteres, sin números.
  - Email: formato válido.
  - Mensaje: mínimo 10 caracteres.
- Los errores se muestran junto a cada campo.

### Patrón MTV
- **Model:** definido en `models.py` (listo para extender).
- **Template:** archivos HTML en `templates/`.
- **View:** lógica en `views.py` que procesa formularios y renderiza plantillas.

---

## Tutorial de plantillas

Para una explicación detallada de conceptos, abre el archivo:

```
TUTORIAL_PLANTILLAS.md
```

Cubre:
- ¿Qué son las plantillas en Django?
- Principio DRY y herencia de plantillas
- El archivo `base.html` (header, navbar, footer)
- Bloques (`{% block %}`)
- Herencia con `{% extends %}`
- Inclusión con `{% include %}`
- Variables y contexto
- Tags de plantilla útiles (`{% for %}`, `{% if %}`, `{% url %}`, `{% csrf_token %}`)
- El footer como componente reutilizable
- Relación con el patrón MTV
