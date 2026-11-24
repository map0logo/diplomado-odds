# Diplomado en Organizaciones Dirigidas por Datos con Python

Sitio web público, presentaciones y actividades del **Diplomado en Organizaciones Dirigidas por Datos con Python** de la Universidad de Los Andes. El programa forma profesionales capaces de convertir datos en decisiones mediante análisis descriptivo, predictivo y prescriptivo con Python.

**Sitio publicado:** <https://map0logo.github.io/diplomado-odds/>

## Contenido del repositorio

- **Sitio web** construido con [Zensical](https://zensical.org/) `0.1.0`.
- **26 presentaciones** creadas con [Quarto](https://quarto.org/) `1.11.9` y el tema [`reveal-clean`](https://github.com/grantmcdermott/quarto-revealjs-clean) `1.5.0` para Reveal.js.
- **Paquete de distribución:** las 26 presentaciones en HTML autocontenido, con índice, manifiesto y ZIP descargable.
- **Cuaderno de laboratorio del Módulo 0:** notebook para Google Colab, script y datos simulados de ejemplo.
- **Kit Moodle del Módulo 0:** guías, actividad, foro y PDF listos para cargar en el aula virtual.
- **13 actividades de módulo** con contexto de negocio, datos, tareas, entregables y rúbricas.
- **Programa completo:** objetivo, competencias, niveles, cronograma, evaluación y equipo docente.
- **Publicación automática** en GitHub Pages mediante GitHub Actions.

### Estructura curricular

| Nivel | Módulos | Semanas | Horas |
| :--- | :---: | :---: | :---: |
| I · Fundamentos | 0 – 4 | 0 – 4 | 48 |
| II · Predictivo | 5 – 8 | 5 – 8 | 48 |
| III · Prescriptivo | 9 – 12 | 9 – 12 | 48 |
| **Total** | **13** | **12 + inducción** | **144** |

El **Módulo 0** se dicta en la **Semana 0 de inducción**. Las semanas 1 a 12 corresponden a los módulos 1 al 12. Cada módulo tiene dos presentaciones y una actividad.

## Requisitos

- Python 3.11 o superior.
- [uv](https://docs.astral.sh/uv/) para gestionar el entorno y Zensical.
- [Quarto CLI](https://quarto.org/docs/get-started/) `1.11.9` para renderizar las presentaciones.
- Conexión a internet para cargar fuentes y, opcionalmente, MathJax.

La extensión `reveal-clean` ya está incluida en `slides/_extensions/`, por lo que no necesitas instalarla de nuevo.

## Inicio rápido

```bash
# 1. Instalar dependencias de Python
uv sync

# 2. Renderizar, empaquetar y construir el sitio
make site

# 3. Previsualizar en http://localhost:8000
make serve
```

Para generar solo el paquete de presentaciones:

```bash
make bundle
```

Esto crea:

- `dist/presentaciones/`: índice, LEEME, manifiesto y las 26 presentaciones.
- `dist/diplomado-odd-presentaciones.zip`: paquete listo para compartir.
- `docs/presentaciones/diplomado-odd-presentaciones.zip`: copia que publica el sitio.

Para trabajar solo en el sitio usando las presentaciones ya renderizadas:

```bash
make site-only
make serve
```

Para limpiar los artefactos generados:

```bash
make clean
```

## Estructura del proyecto

```text
.
├── docs/                          # Fuente del sitio Zensical
│   ├── index.md                   # Portada
│   ├── programa/                  # Programa, niveles, cronograma, evaluación, equipo
│   ├── modulos/                   # 13 páginas de módulo
│   ├── presentaciones/index.md    # Catálogo de las 26 presentaciones
│   ├── actividades/               # Índice + 13 actividades
│   ├── recursos/                  # Entorno, librerías, datasets y enlaces
│   ├── assets/                    # Logo y favicon
│   └── stylesheets/extra.css      # Identidad visual
├── slides/                        # Fuente Quarto de las presentaciones
│   ├── _quarto.yml                # Configuración del proyecto Quarto
│   ├── _extensions/               # Tema reveal-clean (incluido)
│   ├── assets/logo.svg            # Logo para las diapositivas
│   └── modulo-XX/
│       ├── sesion-1.qmd
│       └── sesion-2.qmd
├── scripts/
│   └── package_presentations.py   # Empaqueta HTML autocontenidos + ZIP
├── dist/                          # Paquete generado (ignorado por Git)
├── zensical.toml                  # Configuración del sitio
├── pyproject.toml                 # Dependencias de Python
├── Makefile                       # Comandos de desarrollo
└── .github/workflows/docs.yml     # Build y despliegue en GitHub Pages
```

Las presentaciones HTML se generan en `docs/presentaciones/modulo-XX/` y están ignoradas por Git. El sitio publicado las incluye porque GitHub Actions las renderiza antes de construir. El paquete ZIP también se publica en `/presentaciones/diplomado-odd-presentaciones.zip` y queda como artefacto descargable de cada ejecución del workflow.

## Editar el sitio

- **Textos del programa:** `docs/programa/`.
- **Páginas de módulo:** `docs/modulos/modulo-XX.md`.
- **Actividades:** `docs/actividades/modulo-XX.md`.
- **Portada:** `docs/index.md`.
- **Navegación:** `nav` en `zensical.toml`.
- **Colores, tipografía y estilos:** `docs/stylesheets/extra.css` y `[project.theme]` en `zensical.toml`.

## Editar las presentaciones

Cada presentación es un archivo Quarto independiente:

```bash
slides/modulo-01/sesion-1.qmd
slides/modulo-01/sesion-2.qmd
```

Para renderizar una sola presentación:

```bash
cd slides
quarto render modulo-01/sesion-1.qmd
```

El resultado se escribe en `docs/presentaciones/modulo-01/sesion-1.html`.

La configuración `embed-resources: true` de `slides/_quarto.yml` hace que cada HTML incluya sus estilos, scripts e imágenes locales. No se generan carpetas `*_files` ni archivos `mathjax-config.js`: la configuración de MathJax se inyecta en línea.

## Distribución de presentaciones

Para generar el paquete listo para compartir:

```bash
make bundle
```

El paquete contiene:

```text
dist/
├── presentaciones/
│   ├── index.html          # catálogo de las 26 sesiones
│   ├── LEEME.txt           # instrucciones de uso
│   ├── manifest.json       # títulos, autores, tamaños y SHA-256
│   └── modulo-XX/
│       ├── sesion-1.html
│       └── sesion-2.html
├── diplomado-odd-presentaciones.zip
└── diplomado-odd-presentaciones.zip.sha256
```

Cada presentación es un archivo HTML autocontenido: puedes abrirlo directamente en el navegador o enviarlo por correo sin adjuntar carpetas adicionales. Los enlaces a actividades se reescriben hacia el sitio público durante el empaquetado.

El ZIP también se copia a `docs/presentaciones/` para que Zensical lo publique y quede disponible en:

```text
https://map0logo.github.io/diplomado-odds/presentaciones/diplomado-odd-presentaciones.zip
```

Además, el workflow de GitHub Actions sube el ZIP como artefacto descargable de cada ejecución.

!!! note "Dependencias externas"

    Los recursos locales están embebidos. Las fórmulas matemáticas usan MathJax desde CDN y la tipografía Roboto se carga desde Google Fonts; si no hay conexión, el contenido sigue siendo legible con las fuentes del sistema, pero las fórmulas pueden no renderizarse. Para una distribución 100 % offline se puede empaquetar MathJax localmente.

## Laboratorios y kit Moodle

El Módulo 0 incluye un cuaderno ejecutable en Google Colab y su equivalente en script:

```text
notebooks/modulo-00/modulo-00-laboratorios.ipynb
notebooks/modulo-00/modulo-00-laboratorios.py
notebooks/modulo-00/datos/
```

Los datos son simulados y se generan con semillas fijas. El cuaderno incluye una sección con fuentes de datos reales.

Para generar el kit Moodle del módulo:

```bash
make moodle
```

El resultado queda en `dist/moodle/modulo-00/` y en `dist/moodle/modulo-00-moodle.zip`. Incluye guías, PDF, presentaciones HTML, cuaderno, script, datos y figuras.

### Agregar un módulo

1. Crea `docs/modulos/modulo-XX.md` y `docs/actividades/modulo-XX.md`.
2. Crea `slides/modulo-XX/sesion-1.qmd` y `sesion-2.qmd` a partir de otro módulo.
3. Agrega las páginas al `nav` de `zensical.toml`.
4. Agrega los enlaces en `docs/modulos/index.md`, `docs/actividades/index.md` y `docs/presentaciones/index.md`.
5. Renderiza y valida:

```bash
make slides
make check
```

### Solución de problemas

- **`quarto: command not found`:** instala Quarto CLI `1.11.9` y verifica con `quarto --version`.
- **La presentación no aparece en el sitio:** ejecuta `make bundle` antes de `make site`; los HTML generados están ignorados por Git.
- **`Invalid Date` en la portada de una presentación:** no agregues `date` con texto libre al frontmatter. El tema espera una fecha válida; el título ya incluye módulo y sesión.
- **El ZIP no aparece en el sitio:** ejecuta `make bundle` o `make site`; el paquete se copia a `docs/presentaciones/` antes del build.
- **El sitio pesa ~155 MB:** cada presentación es autocontenida (`embed-resources: true`) para que pueda compartirse como un solo archivo HTML; el ZIP de distribución añade ~54 MB. Si necesitas aligerar el sitio, cambia a `embed-resources: false` o usa un CDN para Reveal.js.

## Publicación en GitHub Pages

El flujo de trabajo `.github/workflows/docs.yml` se ejecuta en cada push a `main`:

1. Instala Zensical `0.1.0`.
2. Instala Quarto `1.11.9`.
3. Renderiza las presentaciones.
4. Empaqueta las presentaciones autocontenidas y genera el ZIP.
5. Construye el sitio, incluyendo el ZIP en `/presentaciones/`.
6. Publica `site/` en GitHub Pages.
7. Sube el ZIP como artefacto descargable del workflow.

Para habilitarlo:

1. Ve a **Settings → Pages** en el repositorio.
2. En **Build and deployment → Source**, selecciona **GitHub Actions**.
3. Haz push a `main` o ejecuta el workflow manualmente desde **Actions**.

La URL esperada es <https://map0logo.github.io/diplomado-odds/>.

## Tecnologías y créditos

- **Zensical** `0.1.0` — generador de sitios estáticos.
- **Quarto** `1.11.9` — renderizado de presentaciones y documentos.
- **reveal-clean** `1.5.0` de Grant McDermott — tema minimalista para Reveal.js. Licencia MIT.
- **Reveal.js** — motor de presentaciones HTML.
- **Google Fonts** — tipografías Inter, JetBrains Mono y Roboto.

## Contacto

- Prof. Francisco Palm — [fpalm@ula.ve](mailto:fpalm@ula.ve)
- Prof. Anavelyz Pérez — [anavelyz@gmail.com](mailto:anavelyz@gmail.com)
- Prof. Vanessa Ramírez — [vanesa.alex1997@gmail.com](mailto:vanesa.alex1997@gmail.com)

---

© 2026 Universidad de Los Andes. Contenido educativo del Diplomado en Organizaciones Dirigidas por Datos con Python.
