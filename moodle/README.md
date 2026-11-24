# Materiales para Moodle

Esta carpeta contiene los documentos fuente para cargar gradualmente el **Diplomado en Organizaciones Dirigidas por Datos con Python** en Moodle.

## Estrategia

- **GitHub Pages** es la fuente canónica de presentaciones, guías y actividades.
- **Moodle** organiza el recorrido, las entregas, los foros y las calificaciones.
- Los recursos de Moodle apuntan a URLs estables del sitio; así, al actualizar GitHub, Moodle muestra la versión nueva sin volver a subir archivos.
- Los PDF y ZIP del kit son **instantáneas de respaldo** para estudiantes sin conexión o para archivos que la institución exija dentro de Moodle.

## Módulos disponibles

| Módulo | Carpeta | Estado |
| :---: | :--- | :--- |
| 0 | [`modulo-00/`](modulo-00/) | Listo para cargar |
| 1–12 | — | Pendientes de preparar |

## Flujo de trabajo

1. Edita el contenido canónico en `docs/` o `slides/`.
2. Haz push a `main` y verifica GitHub Pages.
3. Si cambió el módulo, regenera el kit:

```bash
python3 scripts/package_moodle.py 00
```

4. Sube a Moodle solo lo que haya cambiado:
   - Nuevas URLs: no requieren volver a subir nada.
   - PDF/HTML de respaldo: reemplaza el archivo en Moodle.
   - Tareas y foros: actualiza fechas, instrucciones o rúbricas.

## Convención de nombres

Para que la sección sea fácil de recorrer:

```text
M0 · Sesión 1 · ¿Qué es una organización dirigida por datos?
M0 · Sesión 2 · Del dato a la decisión
M0 · Actividad · Diagnóstico de madurez data-driven
M0 · Foro · Consultas y presentación
```

Mantén las URLs de GitHub Pages estables. Si cambias una ruta, actualiza el enlace en Moodle una sola vez.

## Nota

GitHub Pages aún debe publicarse. Mientras tanto, los archivos HTML/PDF generados permiten cargar el Módulo 0 en Moodle sin depender del sitio público.
