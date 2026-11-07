---
title: "Actividad · Módulo 08 · Dashboard ejecutivo de ventas"
description: "Actividad del Módulo 08 del Diplomado en Organizaciones Dirigidas por Datos: Diseñar, construir y publicar un dashboard ejecutivo con Streamlit que priorice decisiones, no gráficos, y validarlo con usuarios."
---

# Actividad · Módulo 08

## Dashboard ejecutivo de ventas

<div class="odd-meta" markdown>
<span class="odd-pill">:fontawesome-solid-layer-group: Nivel II · Predictivo</span>
<span class="odd-pill">:fontawesome-solid-calendar-days: Semana 8</span>
<span class="odd-pill">:fontawesome-solid-clock: 6–8 horas</span>
<span class="odd-pill">:fontawesome-solid-users: Individual o parejas</span>
</div>

## Propósito de aprendizaje

Diseñar, construir y publicar un dashboard ejecutivo con Streamlit que priorice decisiones, no gráficos, y validarlo con usuarios.

## Situación de negocio

**RetailMax** celebra una reunión semanal de ventas con gerentes de región, canal y producto. Hoy revisan cinco archivos de Excel y discuten durante una hora qué significan los números. La directora comercial quiere un tablero único que permita ver los KPIs, filtrar por región y detectar desviaciones en menos de dos minutos.

Tu tarea es diseñar y publicar ese dashboard, y demostrar que responde a las preguntas reales de la reunión.

## Datos

Genera un dataset de ventas semanales:

```python
import numpy as np
import pandas as pd

rng = np.random.default_rng(31)
fechas = pd.date_range("2024-01-01", periods=78, freq="W-MON")
registros = []

for fecha in fechas:
    for region in ["Centro", "Norte", "Sur"]:
        for canal in ["Web", "Tienda"]:
            for producto in ["Café", "Té", "Chocolate"]:
                ventas = rng.normal(1200, 280)
                unidades = max(0, int(ventas / rng.uniform(8, 14)))
                margen = rng.uniform(0.18, 0.42)
                registros.append([
                    fecha, region, canal, producto,
                    round(ventas, 2), unidades, round(margen, 3)
                ])

ventas = pd.DataFrame(registros, columns=[
    "fecha", "region", "canal", "producto", "ventas", "unidades", "margen"
])
ventas["costo"] = ventas["ventas"] * (1 - ventas["margen"])
ventas.to_csv("ventas_semanales.csv", index=False)
ventas.head()
```

Ajusta el dataset si quieres simular una caída o una campaña.

## Tareas

1. **Define la reunión y las decisiones.** Entrevista a un usuario ficticio (o real) y escribe las cinco preguntas que debe responder el tablero.
2. **Selecciona cinco KPIs.** Ventas, margen, unidades, crecimiento vs. período anterior y participación por canal, u otros que justifiques.
3. **Diseña el layout en papel.** Define qué se ve sin hacer clic y qué requiere un filtro. Prioriza la lectura de arriba a abajo.
4. **Construye la app en Streamlit.** Usa `st.metric`, gráficos, tabla y sidebar con filtros por región, canal, producto y período.
5. **Añade una historia de decisión.** Incluye un bloque de “hallazgos” que se actualice con los filtros o una alerta cuando un KPI esté fuera de rango.
6. **Cuida el rendimiento.** Usa `@st.cache_data`, evita recalcular y organiza el código en funciones.
7. **Publica la app** en Streamlit Community Cloud y comparte la URL.
8. **Prueba con un usuario.** Pídele que responda tres preguntas usando el tablero y registra dónde se pierde.
9. **Itera y documenta** los cambios realizados a partir de la prueba.

## Entregable

- Aplicación publicada en Streamlit Community Cloud.
- Repositorio con el código y un README de ejecución.
- Documento de diseño: usuarios, preguntas, KPIs, decisiones y pruebas.
- Registro de la prueba de usabilidad y ajustes.

## Rúbrica

<div class="rubric-table" markdown>

| Criterio y peso | Logro alto (4–3) | Logro bajo (2–1) |
| :--- | :--- | :--- |
| **Diseño y KPIs** (25 %) | **Excelente:** KPIs relevantes y jerarquía visual que acelera la decisión. **Logrado:** KPIs correctos y diseño funcional. | **En desarrollo:** KPIs poco relevantes o diseño confuso. **Insuficiente:** No hay criterio de diseño. |
| **Funcionalidad** (25 %) | **Excelente:** App estable, con filtros, métricas y gráficos correctos. **Logrado:** App funcional con detalles menores. | **En desarrollo:** App frágil o incompleta. **Insuficiente:** La app no funciona. |
| **Storytelling y decisión** (20 %) | **Excelente:** El tablero guía una decisión y destaca desviaciones. **Logrado:** Incluye hallazgos y contexto. | **En desarrollo:** Presenta datos sin narrativa. **Insuficiente:** No ayuda a decidir. |
| **Publicación y reproducibilidad** (15 %) | **Excelente:** App publicada, repositorio limpio y README claro. **Logrado:** Publicación y documentación suficientes. | **En desarrollo:** Publicación inestable o documentación escasa. **Insuficiente:** No publica ni documenta. |
| **Prueba con usuarios** (15 %) | **Excelente:** Prueba real, hallazgos concretos y mejoras implementadas. **Logrado:** Prueba básica con algunas mejoras. | **En desarrollo:** Prueba superficial. **Insuficiente:** No prueba con usuarios. |

</div>

## Preguntas de reflexión

1. ¿Qué KPI eliminaste porque no cambiaba ninguna decisión?
2. ¿Qué información dejaste fuera del tablero y por qué?
3. ¿Cómo evitarías que el dashboard se convierta en una pared de gráficos?

## Recursos de apoyo

- [Streamlit · Documentation](https://docs.streamlit.io/)
- [Streamlit · App Gallery](https://streamlit.io/gallery)
- [Nielsen Norman Group · Dashboards](https://www.nngroup.com/articles/dashboards/)

## Recomendaciones de entrega

- Ejecuta el notebook de principio a fin antes de entregar.
- Incluye una sección de conclusiones orientada a la decisión, no solo resultados técnicos.
- Declara las fuentes, supuestos y limitaciones de tu análisis.
- Si usaste asistentes de IA, indica para qué y verifica cada resultado.
- Cuida la privacidad: anonimiza nombres, correos y datos sensibles.

[Volver a las actividades](index.md){ .md-button }
[Ver el módulo 08](../modulos/modulo-08.md){ .md-button }
