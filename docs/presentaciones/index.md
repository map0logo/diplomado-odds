# Presentaciones

Las **26 presentaciones** del diplomado fueron elaboradas con [Quarto](https://quarto.org/) y el tema [`reveal-clean`](https://github.com/grantmcdermott/quarto-revealjs-clean) para [Reveal.js](https://revealjs.com/). Cada módulo tiene dos sesiones que se dictan en la misma semana.

!!! tip "Cómo navegar una presentación"

    - Usa las **flechas** o la **barra espaciadora** para avanzar.
    - Pulsa **F** para pantalla completa, **O** para la vista general y **S** para las notas del presentador.
    - Pulsa **M** para abrir el menú de diapositivas.
    - Para generar un PDF, abre la presentación con `?print-pdf` al final de la URL y usa la opción de imprimir del navegador.

[ Descargar las 26 presentaciones (.zip) :fontawesome-solid-file-zipper: ](diplomado-odd-presentaciones.zip){ .md-button .md-button--primary }

!!! success "Paquete autocontenido"

    El ZIP incluye las 26 presentaciones en HTML autocontenido, un índice, un manifiesto y un LEEME. Cada archivo puede abrirse directamente en el navegador sin arrastrar carpetas de estilos, scripts o imágenes. Los enlaces a actividades abren el sitio del diplomado.

## Nivel I · Fundamentos

| Módulo | Sesión 1 | Sesión 2 | Docente |
| :---: | :--- | :--- | :---: |
| **00** | [¿Qué es una organización dirigida por datos? Y por qué Python importa](modulo-00/sesion-1.html){ target="_blank" rel="noopener" } | [Del dato a la decisión: el ecosistema, el ciclo y el papel de Python](modulo-00/sesion-2.html){ target="_blank" rel="noopener" } | FP |
| **01** | [Primeros pasos con Python y Google Colab](modulo-01/sesion-1.html){ target="_blank" rel="noopener" } | [Lógica, funciones y automatización](modulo-01/sesion-2.html){ target="_blank" rel="noopener" } | VR |
| **02** | [Series, DataFrames y carga de datos](modulo-02/sesion-1.html){ target="_blank" rel="noopener" } | [Limpieza y transformación con Pandas](modulo-02/sesion-2.html){ target="_blank" rel="noopener" } | VR |
| **03** | [Estadística descriptiva para decisiones](modulo-03/sesion-1.html){ target="_blank" rel="noopener" } | [Relaciones, segmentos e hipótesis](modulo-03/sesion-2.html){ target="_blank" rel="noopener" } | FP |
| **04** | [Principios de visualización efectiva](modulo-04/sesion-1.html){ target="_blank" rel="noopener" } | [Gráficos que comunican](modulo-04/sesion-2.html){ target="_blank" rel="noopener" } | AP |

## Nivel II · Predictivo

| Módulo | Sesión 1 | Sesión 2 | Docente |
| :---: | :--- | :--- | :---: |
| **05** | [Regresión lineal para pronósticos](modulo-05/sesion-1.html){ target="_blank" rel="noopener" } | [Clasificación y evaluación de modelos](modulo-05/sesion-2.html){ target="_blank" rel="noopener" } | VR |
| **06** | [Modelos interpretables y explicabilidad](modulo-06/sesion-1.html){ target="_blank" rel="noopener" } | [Sesgos, riesgos y decisiones](modulo-06/sesion-2.html){ target="_blank" rel="noopener" } | FP |
| **07** | [Componentes y exploración de series temporales](modulo-07/sesion-1.html){ target="_blank" rel="noopener" } | [Modelos de pronóstico y escenarios](modulo-07/sesion-2.html){ target="_blank" rel="noopener" } | AP |
| **08** | [Diseño de dashboards ejecutivos](modulo-08/sesion-1.html){ target="_blank" rel="noopener" } | [Construcción y publicación con Streamlit](modulo-08/sesion-2.html){ target="_blank" rel="noopener" } | AP |

## Nivel III · Prescriptivo

| Módulo | Sesión 1 | Sesión 2 | Docente |
| :---: | :--- | :--- | :---: |
| **09** | [Segmentación de clientes con K-Means](modulo-09/sesion-1.html){ target="_blank" rel="noopener" } | [Sistemas de recomendación y selección de técnicas](modulo-09/sesion-2.html){ target="_blank" rel="noopener" } | FP |
| **10** | [Optimización y programación lineal con PuLP](modulo-10/sesion-1.html){ target="_blank" rel="noopener" } | [Sensibilidad y escenarios what-if](modulo-10/sesion-2.html){ target="_blank" rel="noopener" } | FP |
| **11** | [Definición del problema y hoja de ruta](modulo-11/sesion-1.html){ target="_blank" rel="noopener" } | [Modelado, dashboard y propuesta prescriptiva](modulo-11/sesion-2.html){ target="_blank" rel="noopener" } | VR |
| **12** | [Storytelling con datos](modulo-12/sesion-1.html){ target="_blank" rel="noopener" } | [Ética, presentación final y hoja de ruta](modulo-12/sesion-2.html){ target="_blank" rel="noopener" } | AP |

**Docentes:** FP = Francisco Palm · AP = Anavelyz Pérez · VR = Vanessa Ramírez.

## Estructura de cada presentación

Cada sesión sigue una estructura común:

1. **Apertura:** propósito, agenda y resultados de aprendizaje.
2. **Bloques conceptuales:** ideas, ejemplos y demostraciones.
3. **Práctica guiada:** código, caso o ejercicio en vivo.
4. **Actividad del módulo:** conexión con el entregable semanal.
5. **Cierre:** ideas clave, próxima sesión y recursos.

## Reproducibilidad

Las presentaciones se generan desde los archivos `.qmd` del directorio [`slides/`](https://github.com/map0logo/diplomado-odds/tree/main/slides) y se publican automáticamente con GitHub Actions. Para regenerarlas y empaquetarlas localmente:

```bash
make bundle
```

El resultado se escribe en `docs/presentaciones/` como HTML autocontenido y en `dist/diplomado-odd-presentaciones.zip` como paquete listo para distribuir. Luego se integra al sitio con:

```bash
make site
```
