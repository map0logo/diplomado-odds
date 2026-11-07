---
title: "Actividad · Módulo 07 · Pronóstico de demanda"
description: "Actividad del Módulo 07 del Diplomado en Organizaciones Dirigidas por Datos: Analizar una serie temporal, construir pronósticos con modelos clásicos, validarlos con backtesting y traducir la incertidumbre en una decisión de inventario."
---

# Actividad · Módulo 07

## Pronóstico de demanda

<div class="odd-meta" markdown>
<span class="odd-pill">:fontawesome-solid-layer-group: Nivel II · Predictivo</span>
<span class="odd-pill">:fontawesome-solid-calendar-days: Semana 7</span>
<span class="odd-pill">:fontawesome-solid-clock: 5–6 horas</span>
<span class="odd-pill">:fontawesome-solid-users: Individual o parejas</span>
</div>

## Propósito de aprendizaje

Analizar una serie temporal, construir pronósticos con modelos clásicos, validarlos con backtesting y traducir la incertidumbre en una decisión de inventario.

## Situación de negocio

**Distribuidora del Caribe** vende productos de consumo masivo y debe decidir cuánto inventario comprar para los próximos seis meses. La demanda tiene un componente estacional fuerte y el equipo comercial suele quedarse corto en los meses de mayor actividad. El gerente de operaciones pide un pronóstico confiable y, sobre todo, un rango para planificar.

Tu tarea es analizar la serie, comparar modelos y recomendar un nivel de inventario con escenarios.

## Datos

Genera 48 meses de demanda sintética:

```python
import numpy as np
import pandas as pd

rng = np.random.default_rng(21)
meses = pd.date_range("2022-01-01", periods=48, freq="MS")
t = np.arange(48)

tendencia = 1200 + 18 * t
estacionalidad = 220 * np.sin(2 * np.pi * (t % 12) / 12) + 90 * np.cos(4 * np.pi * (t % 12) / 12)
ruido = rng.normal(0, 75, 48)

demanda = pd.DataFrame({
    "fecha": meses,
    "demanda": (tendencia + estacionalidad + ruido).round(0),
})
demanda.to_csv("demanda.csv", index=False)
demanda.head()
```

La serie tiene 48 observaciones mensuales. Puedes agregar un cambio de nivel en el último año para probar la robustez del modelo.

## Tareas

1. **Explora la serie.** Grafica la demanda, identifica tendencia, estacionalidad, ciclos y valores atípicos.
2. **Descompón la serie** con `seasonal_decompose` o un método equivalente. Interpreta los componentes.
3. **Evalúa estacionariedad.** Aplica una prueba básica (ADF) y decide si necesitas diferenciación.
4. **Construye una línea base** con media móvil o naive estacional. Registra MAE y RMSE.
5. **Entrena Holt-Winters** con tendencia y estacionalidad. Compara contra la línea base.
6. **Prueba ARIMA/SARIMA** (manual o auto-ARIMA) y compara resultados.
7. **Haz backtesting.** Usa una ventana móvil o un corte temporal y evalúa los últimos 12 meses.
8. **Pronostica seis meses** con el mejor modelo e incluye intervalos de confianza.
9. **Analiza escenarios.** ¿Qué pasa si la demanda cae 10 % o sube 15 %? ¿Cómo cambia el inventario recomendado?
10. **Escribe un memo** con el modelo elegido, el error esperado, los supuestos y la recomendación de inventario.

## Entregable

- Notebook con exploración, descomposición, modelos y backtesting.
- Gráfico del pronóstico a seis meses con intervalos.
- Memo de una página con recomendación de inventario y escenarios.

## Rúbrica

<div class="rubric-table" markdown>

| Criterio y peso | Logro alto (4–3) | Logro bajo (2–1) |
| :--- | :--- | :--- |
| **Exploración y descomposición** (20 %) | **Excelente:** Identifica y explica correctamente los componentes de la serie. **Logrado:** Exploración correcta con interpretación básica. | **En desarrollo:** Exploración incompleta o confusa. **Insuficiente:** No analiza la serie antes de modelar. |
| **Modelos y línea base** (25 %) | **Excelente:** Compara al menos dos modelos con una línea base sólida. **Logrado:** Compara modelos con línea base presente. | **En desarrollo:** Modelos sin comparación justa. **Insuficiente:** No construye modelos funcionales. |
| **Validación y métricas** (25 %) | **Excelente:** Backtesting riguroso y métricas interpretadas en contexto. **Logrado:** Backtesting correcto con interpretación básica. | **En desarrollo:** Validación débil o ausente. **Insuficiente:** No valida el pronóstico. |
| **Incertidumbre y escenarios** (20 %) | **Excelente:** Cuantifica incertidumbre y traduce escenarios en decisiones. **Logrado:** Incluye intervalos y escenarios básicos. | **En desarrollo:** Menciona incertidumbre sin cuantificar. **Insuficiente:** Presenta una cifra única como certeza. |
| **Comunicación** (10 %) | **Excelente:** Memo claro y accionable para operaciones. **Logrado:** Memo comprensible. | **En desarrollo:** Memo técnico sin decisión. **Insuficiente:** No comunica recomendación. |

</div>

## Preguntas de reflexión

1. ¿Qué componente de la serie explica la mayor parte del error?
2. ¿Cómo cambiaría tu recomendación si el costo de quedarse sin inventario fuera el doble?
3. ¿Qué eventos del negocio podrían invalidar el pronóstico?

## Recursos de apoyo

- [Forecasting: Principles and Practice · Hyndman](https://otexts.com/fpp3/)
- [Statsmodels · Time Series Analysis](https://www.statsmodels.org/stable/tsa.html)
- [Prophet · Documentation](https://facebook.github.io/prophet/)

## Recomendaciones de entrega

- Ejecuta el notebook de principio a fin antes de entregar.
- Incluye una sección de conclusiones orientada a la decisión, no solo resultados técnicos.
- Declara las fuentes, supuestos y limitaciones de tu análisis.
- Si usaste asistentes de IA, indica para qué y verifica cada resultado.
- Cuida la privacidad: anonimiza nombres, correos y datos sensibles.

[Volver a las actividades](index.md){ .md-button }
[Ver el módulo 07](../modulos/modulo-07.md){ .md-button }
