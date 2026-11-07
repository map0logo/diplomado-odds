---
title: "Actividad · Módulo 05 · Predice ventas y churn"
description: "Actividad del Módulo 05 del Diplomado en Organizaciones Dirigidas por Datos: Construir, evaluar y documentar dos modelos supervisados: una regresión para ventas y una clasificación para churn, comparando siempre con una línea base."
---

# Actividad · Módulo 05

## Predice ventas y churn

<div class="odd-meta" markdown>
<span class="odd-pill">:fontawesome-solid-layer-group: Nivel II · Predictivo</span>
<span class="odd-pill">:fontawesome-solid-calendar-days: Semana 5</span>
<span class="odd-pill">:fontawesome-solid-clock: 5–6 horas</span>
<span class="odd-pill">:fontawesome-solid-users: Individual o parejas</span>
</div>

## Propósito de aprendizaje

Construir, evaluar y documentar dos modelos supervisados: una regresión para ventas y una clasificación para churn, comparando siempre con una línea base.

## Situación de negocio

**RetailMax** quiere planificar el próximo trimestre y reducir la pérdida de clientes. El equipo directivo pide dos cosas: un pronóstico de ventas por tienda y una lista de clientes con mayor probabilidad de cancelar. No basta con un modelo: hay que explicar qué tan confiable es y cómo se usaría.

Tu tarea es construir ambos modelos, evaluarlos con métricas comprensibles y documentar sus límites en una model card.

## Datos

Genera un dataset sintético de clientes y ventas:

```python
import numpy as np
import pandas as pd

rng = np.random.default_rng(7)
n = 600

clientes = pd.DataFrame({
    "antiguedad_meses": rng.integers(1, 61, n),
    "compras_ultimo_ano": rng.poisson(6, n),
    "ticket_promedio": rng.normal(85, 25, n).clip(10, 250),
    "tickets_soporte": rng.poisson(1.5, n),
    "dias_desde_ultima_compra": rng.integers(1, 180, n),
    "canal": rng.choice(["Web", "Tienda", "App"], n, p=[0.5, 0.3, 0.2]),
})

logit = (-0.8 + 0.025 * clientes["dias_desde_ultima_compra"]
         - 0.08 * clientes["compras_ultimo_ano"]
         + 0.35 * clientes["tickets_soporte"])
clientes["churn"] = rng.binomial(1, 1 / (1 + np.exp(-logit)))

clientes["ventas_anuales"] = (
    clientes["compras_ultimo_ano"] * clientes["ticket_promedio"]
    + rng.normal(0, 120, n)
).clip(0, None)

clientes.to_csv("retailmax.csv", index=False)
clientes.head()
```

La variable `ventas_anuales` es continua; `churn` es binaria.

## Tareas

1. **Formula el problema.** Define la pregunta de negocio, la unidad de análisis, la variable objetivo y la métrica principal para cada modelo.
2. **Explora y prepara los datos.** Revisa distribuciones, nulos, atípicos y relación de las variables con los objetivos. Codifica variables categóricas y escala si corresponde.
3. **Separa train/test.** Usa una división reproducible y evita fuga de información.
4. **Construye una línea base.** Para ventas, predice la media; para churn, predice la clase mayoritaria. Registra sus métricas.
5. **Entrena una regresión lineal** para `ventas_anuales` y evalúa con MAE, RMSE y R². Interpreta los coeficientes principales.
6. **Entrena una clasificación** (regresión logística y/o árbol) para `churn` y evalúa con matriz de confusión, precisión, exhaustividad y F1.
7. **Analiza el umbral.** Muestra cómo cambian precisión y exhaustividad al mover el umbral. Elige uno y justifica el costo del error.
8. **Escribe una model card** con: propósito, datos, variables, métricas, supuestos, limitaciones, riesgos y uso previsto.
9. **Prepara una recomendación** de una página para el comité: qué hacer con los clientes de alto riesgo y cómo usar el pronóstico de ventas.

## Entregable

- Notebook reproducible con ambos modelos y la comparación con la línea base.
- Model card de una página.
- Recomendación ejecutiva de una página.

## Rúbrica

<div class="rubric-table" markdown>

| Criterio y peso | Logro alto (4–3) | Logro bajo (2–1) |
| :--- | :--- | :--- |
| **Formulación y preparación** (20 %) | **Excelente:** Problema, objetivos, métricas y preparación son coherentes y reproducibles. **Logrado:** Formulación correcta con detalles menores. | **En desarrollo:** Preparación incompleta o con fuga de información. **Insuficiente:** No hay separación de datos ni criterio claro. |
| **Modelos y línea base** (25 %) | **Excelente:** Dos modelos bien construidos y comparados contra una línea base sólida. **Logrado:** Modelos correctos y línea base presente. | **En desarrollo:** Modelos débiles o sin línea base. **Insuficiente:** No construye modelos funcionales. |
| **Evaluación e interpretación** (25 %) | **Excelente:** Métricas bien elegidas e interpretadas en contexto; umbral justificado. **Logrado:** Métricas correctas con interpretación básica. | **En desarrollo:** Métricas sin interpretación o mal elegidas. **Insuficiente:** No evalúa adecuadamente. |
| **Model card y límites** (20 %) | **Excelente:** Documenta supuestos, riesgos y límites con claridad. **Logrado:** Documentación suficiente con algunos vacíos. | **En desarrollo:** Documentación superficial. **Insuficiente:** No documenta el modelo. |
| **Comunicación** (10 %) | **Excelente:** Recomendación clara y accionable para el comité. **Logrado:** Recomendación comprensible. | **En desarrollo:** Recomendación vaga. **Insuficiente:** No traduce el modelo en decisiones. |

</div>

## Preguntas de reflexión

1. ¿Qué modelo es más útil para el negocio y por qué?
2. ¿Qué error es más costoso: predecir churn en un cliente fiel o no predecirlo en uno que se va?
3. ¿Qué variable no usarías aunque mejore la métrica?

## Recursos de apoyo

- [scikit-learn · Supervised learning](https://scikit-learn.org/stable/supervised_learning.html)
- [An Introduction to Statistical Learning](https://www.statlearning.com/)
- [Model Cards for Model Reporting](https://arxiv.org/abs/1810.03993)

## Recomendaciones de entrega

- Ejecuta el notebook de principio a fin antes de entregar.
- Incluye una sección de conclusiones orientada a la decisión, no solo resultados técnicos.
- Declara las fuentes, supuestos y limitaciones de tu análisis.
- Si usaste asistentes de IA, indica para qué y verifica cada resultado.
- Cuida la privacidad: anonimiza nombres, correos y datos sensibles.

[ Volver a las actividades ](index.md){ .md-button }
[ Ver el módulo 05 ](../modulos/modulo-05.md){ .md-button }
