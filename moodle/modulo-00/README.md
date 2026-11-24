# Módulo 0 · Kit para Moodle

Este directorio contiene los documentos fuente para cargar el **Módulo 0 · Introducción estratégica a las organizaciones dirigidas por datos** en el curso de Moodle:

- Curso: `https://www.facesulavirtual.org/efaces/course/view.php?id=312`
- Sección: `https://www.facesulavirtual.org/efaces/course/section.php?id=2718`

## Contenido

| Archivo | Uso recomendado en Moodle |
| :--- | :--- |
| `guia-modulo-00.md` | Página **Orientación del Módulo 0** |
| `sesion-1.md` | Página o archivo de apoyo de la **Sesión 1** |
| `sesion-2.md` | Página o archivo de apoyo de la **Sesión 2** |
| `actividad-00.md` | Descripción de la **Tarea** y guía de entrega |
| `materia-de-apoyo.md` | Página o etiqueta de la sección **Materia del Apoyo** |
| `foro-modulo-00.md` | Descripción y primer mensaje del **Foro** |
| `notebooks/` (en la raíz del repo) | Cuaderno de Colab, script y datos de ejemplo |
| `presentaciones/` | Presentaciones HTML autocontenidas (generadas) |
| `pdf/` | Versiones PDF de las guías y la actividad (generadas) |
| `modulo-00-moodle.zip` | Paquete completo para descargar/subir como respaldo (generado) |

Los archivos generados se crean en `dist/moodle/modulo-00/` y no se versionan.

## URLs canónicas

Estas son las URLs del sitio público. Funcionarán cuando GitHub Pages esté publicado:

| Recurso | URL |
| :--- | :--- |
| Guía del módulo | <https://map0logo.github.io/diplomado-odds/modulos/modulo-00/> |
| Sesión 1 | <https://map0logo.github.io/diplomado-odds/presentaciones/modulo-00/sesion-1.html> |
| Sesión 2 | <https://map0logo.github.io/diplomado-odds/presentaciones/modulo-00/sesion-2.html> |
| Actividad | <https://map0logo.github.io/diplomado-odds/actividades/modulo-00/> |
| Programa | <https://map0logo.github.io/diplomado-odds/programa/> |
| Catálogo de presentaciones | <https://map0logo.github.io/diplomado-odds/presentaciones/> |
| ZIP de presentaciones | <https://map0logo.github.io/diplomado-odds/presentaciones/diplomado-odd-presentaciones.zip> |

!!! warning "GitHub Pages"

    Actualmente el sitio aún no está publicado y devuelve 404. Antes de usar las URLs en Moodle, hay que hacer push de `main`, habilitar **Settings → Pages → Source: GitHub Actions** y esperar el despliegue. Mientras tanto, usa los HTML/PDF generados en este kit.

## Mapeo recomendado en la sección 2718

| Orden | Tipo | Nombre | Fuente |
| :---: | :--- | :--- | :--- |
| 1 | Etiqueta | `Módulo 0 · Introducción estratégica` | Texto breve de bienvenida |
| 2 | Página | `Orientación del Módulo 0` | `guia-modulo-00.html` o `pdf/guia-modulo-00.pdf` |
| 3 | Página | `Materia del Apoyo · Módulo 0` | `materia-de-apoyo.html` o `pdf/materia-de-apoyo.pdf` |
| 4 | URL | `M0 · Sesión 1 · ¿Qué es una organización dirigida por datos?` | URL de la sesión 1 |
| 5 | URL | `M0 · Sesión 2 · Del dato a la decisión` | URL de la sesión 2 |
| 6 | URL | `M0 · Actividad · Diagnóstico de madurez data-driven` | URL de la actividad |
| 7 | Tarea | `Entrega · Diagnóstico de madurez data-driven` | `actividad-00.html` / `pdf/actividad-00.pdf` |
| 8 | Foro | `Consultas y presentación del Módulo 0` | `foro-modulo-00.md` |
| 9 | URL | `M0 · Cuaderno de laboratorios` | <https://colab.research.google.com/github/map0logo/diplomado-odds/blob/main/notebooks/modulo-00/modulo-00-laboratorios.ipynb> |

En los recursos **URL**, usa `Apariencia → Mostrar: Abrir` o `En ventana emergente`. Evita `Incrustar` como opción principal: las presentaciones están diseñadas para pantalla completa y el iframe puede recortarlas.

## Regenerar los archivos

Desde la raíz del repositorio:

```bash
python3 scripts/package_moodle.py 00
```

El script genera:

```text
dist/moodle/modulo-00/
├── html/                    # versiones HTML para copiar/pegar en Moodle
├── pdf/                     # versiones PDF para Archivo o Tarea
├── presentaciones/          # sesion-1.html y sesion-2.html autocontenidos
├── laboratorios/            # cuaderno, script, datos y figuras
├── LEEME.txt
├── manifest.json
└── modulo-00-moodle.zip
```

Requiere Quarto instalado (usa el Pandoc y Typst incluidos con Quarto).

## Actualización

- La fuente canónica sigue siendo GitHub: `docs/` para guías y actividades, `slides/` para presentaciones.
- Los enlaces de Moodle apuntan al sitio publicado; si cambias el contenido y haces push, Moodle muestra la versión nueva.
- Los PDF y el ZIP son **instantáneas** para respaldo o para estudiantes sin conexión. Regénéralos cuando cambie el módulo.
- No cambies el nombre de las URLs de GitHub Pages; si necesitas hacerlo, actualiza el enlace en Moodle una sola vez.

## Nota sobre el foro

El archivo `foro-modulo-00.md` incluye dos versiones de la descripción y un mensaje inicial sugerido. Para el Módulo 0 se recomienda un **Foro general** con finalización por aportes, sin calificación.
