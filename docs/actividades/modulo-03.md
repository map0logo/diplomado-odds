---
title: "Actividad · Módulo 03 · Del dato a la hipótesis"
description: "Actividad del Módulo 03 del Diplomado en Organizaciones Dirigidas por Datos: Explorar un dataset de clientes con estadística descriptiva y análisis bivariado, y transformar los hallazgos en hipótesis accionables priorizadas."
---

# Actividad · Módulo 03

## Del dato a la hipótesis

<div class="odd-meta" markdown>
<span class="odd-pill">:fontawesome-solid-layer-group: Nivel I · Fundamentos</span>
<span class="odd-pill">:fontawesome-solid-calendar-days: Semana 3</span>
<span class="odd-pill">:fontawesome-solid-clock: 4–5 horas</span>
<span class="odd-pill">:fontawesome-solid-users: Individual o parejas</span>
</div>

## Propósito de aprendizaje

Explorar un dataset de clientes con estadística descriptiva y análisis bivariado, y transformar los hallazgos en hipótesis accionables priorizadas.

## Situación de negocio

**Suscripción Pro** es un servicio de contenido digital con planes Básico, Profesional y Empresarial. La tasa de cancelación creció en el último trimestre y el equipo comercial quiere saber dónde concentrar sus esfuerzos. Hay muchas variables, pero no está claro qué mirar primero.

Tu tarea es explorar los datos, encontrar patrones y proponer cinco hipótesis que puedan probarse y convertirse en acciones.

## Datos

Genera un dataset sintético de 300 clientes:

```python
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
n = 300

plan = rng.choice(["Básico", "Profesional", "Empresarial"], n, p=[0.45, 0.40, 0.15])
tenure = rng.integers(1, 37, n)
monthly = np.select(
    [plan == "Básico", plan == "Profesional", plan == "Empresarial"],
    [9.99, 19.99, 39.99],
)
tickets = rng.poisson(1.2, n)
usage = np.clip(rng.normal(45, 18, n), 1, 100)

logit = -1.2 + 0.55 * tickets - 0.035 * tenure - 0.018 * usage + 0.35 * (plan == "Básico")
prob = 1 / (1 + np.exp(-logit))
churn = rng.binomial(1, prob)

clientes = pd.DataFrame({
    "cliente_id": range(1, n + 1),
    "plan": plan,
    "antiguedad_meses": tenure,
    "cuota_mensual": monthly,
    "tickets_soporte": tickets,
    "uso_mensual_pct": usage.round(1),
    "churn": churn,
})
clientes.to_csv("clientes.csv", index=False)
clientes.head()
```

La variable `churn` indica cancelación (1) o permanencia (0).

## Tareas

1. **Describe el dataset.** Dimensiones, tipos, nulos, distribución de `plan` y tasa general de churn.
2. **Analiza variables numéricas.** Media, mediana, desviación, cuartiles y valores atípicos de antigüedad, cuota, tickets y uso.
3. **Analiza variables categóricas.** Churn por plan, por rango de antigüedad y por nivel de uso. Usa tablas y gráficos.
4. **Explora relaciones bivariadas.** Compara tickets, uso y antigüedad entre quienes cancelan y quienes no. Calcula correlaciones cuando tenga sentido.
5. **Construye al menos dos segmentos de negocio.** Por ejemplo, plan + uso, o antigüedad + tickets. Describe cada segmento con métricas.
6. **Formula cinco hipótesis accionables.** Cada una debe incluir: observación, explicación propuesta, variable de decisión y acción posible.
7. **Prioriza las hipótesis.** Usa una matriz impacto/esfuerzo y justifica el orden.
8. **Escribe un memo de una página** con los tres hallazgos principales y las cinco hipótesis.

## Entregable

- Notebook de EDA con visualizaciones y tablas.
- Memo de una página con tres hallazgos y cinco hipótesis priorizadas.
- Matriz impacto/esfuerzo.

## Rúbrica

<div class="rubric-table" markdown>

| Criterio y peso | Logro alto (4–3) | Logro bajo (2–1) |
| :--- | :--- | :--- |
| **Rigor descriptivo** (20 %) | **Excelente:** Resúmenes completos, correctos y contextualizados. **Logrado:** Resúmenes correctos con detalles menores. | **En desarrollo:** Resúmenes incompletos o mal interpretados. **Insuficiente:** Errores estadísticos relevantes. |
| **Análisis bivariado y segmentos** (25 %) | **Excelente:** Relaciones y segmentos bien construidos y explicados. **Logrado:** Análisis correcto con poca profundidad. | **En desarrollo:** Análisis superficial o confuso. **Insuficiente:** No explora relaciones. |
| **Calidad de las hipótesis** (25 %) | **Excelente:** Hipótesis específicas, falsables y conectadas con acciones. **Logrado:** Hipótesis razonables pero poco específicas. | **En desarrollo:** Hipótesis vagas o no verificables. **Insuficiente:** No formula hipótesis accionables. |
| **Priorización** (15 %) | **Excelente:** Criterios explícitos, impacto y esfuerzo bien estimados. **Logrado:** Priorización clara con criterios básicos. | **En desarrollo:** Prioriza sin justificar. **Insuficiente:** No prioriza. |
| **Comunicación** (15 %) | **Excelente:** Memo claro, visual y orientado a la decisión. **Logrado:** Memo comprensible y ordenado. | **En desarrollo:** Memo denso o desorganizado. **Insuficiente:** No se entiende el mensaje. |

</div>

## Preguntas de reflexión

1. ¿Qué hallazgo te sorprendió y qué explicación alternativa podría tener?
2. ¿Qué hipótesis requiere datos que no tienes?
3. ¿Cómo evitarías confundir correlación con causalidad al presentar resultados?

## Recursos de apoyo

- [Pandas · Descriptive statistics](https://pandas.pydata.org/docs/getting_started/intro_tutorials/06_calculate_statistics.html)
- [Seaborn · Visualizing distributions](https://seaborn.pydata.org/tutorial/distributions.html)
- [Anscombe's quartet](https://en.wikipedia.org/wiki/Anscombe%27s_quartet)

## Recomendaciones de entrega

- Ejecuta el notebook de principio a fin antes de entregar.
- Incluye una sección de conclusiones orientada a la decisión, no solo resultados técnicos.
- Declara las fuentes, supuestos y limitaciones de tu análisis.
- Si usaste asistentes de IA, indica para qué y verifica cada resultado.
- Cuida la privacidad: anonimiza nombres, correos y datos sensibles.

[ Volver a las actividades ](index.md){ .md-button }
[ Ver el módulo 03 ](../modulos/modulo-03.md){ .md-button }
