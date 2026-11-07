---
title: "Módulo 05 · Fundamentos de modelado predictivo"
description: "Introducción al aprendizaje supervisado: regresión lineal para pronósticos continuos, clasificación con regresión logística y árboles, preprocesamiento y evaluación de modelos."
---

# Módulo 05 · Fundamentos de modelado predictivo

<div class="odd-meta" markdown>
<span class="odd-pill">:fontawesome-solid-layer-group: Nivel II · Predictivo</span>
<span class="odd-pill">:fontawesome-solid-calendar-days: Semana 5</span>
<span class="odd-pill">:fontawesome-solid-user: Prof. Vanessa Ramírez</span>
<span class="odd-pill">:fontawesome-solid-clock: 2 sesiones · 6 h</span>
</div>

## Enfoque del módulo

Predecir no es adivinar: es construir una representación simplificada del pasado para tomar mejores decisiones en el futuro. Este módulo presenta el flujo completo de un proyecto predictivo, desde la formulación del problema y la separación de datos hasta la evaluación con métricas que el negocio puede entender. Se insiste en la línea base y en los límites de cada modelo.

## Resultados de aprendizaje

Al finalizar este módulo, el participante será capaz de:

- Formular un problema predictivo y definir la variable objetivo.
- Preparar datos con codificación, escalado e ingeniería de características.
- Construir modelos de regresión y clasificación con scikit-learn.
- Evaluar modelos con MAE, RMSE, R², precisión, exhaustividad y matriz de confusión.
- Interpretar resultados y comunicar límites a una audiencia de negocio.

## Conceptos clave

`Aprendizaje supervisado` · `Train/test` · `Regresión lineal` · `Regresión logística` · `Árboles` · `Codificación y escalado` · `Métricas` · `Línea base`

## Sesiones de la semana

Este módulo se dicta en dos sesiones de tres horas académicas. La primera prioriza fundamentos y demostración; la segunda profundiza en aplicación, práctica y cierre de la actividad.

<div class="grid" markdown>

<div class="odd-route__step" markdown>
### Sesión 1 · Regresión lineal para pronósticos

**Predecir ventas y demanda**

- Qué se puede y qué no se puede predecir
- El flujo de un proyecto predictivo
- Regresión lineal, supuestos e interpretación
- Métricas: MAE, RMSE y R²

[:octicons-arrow-right-24: Ver presentación](../presentaciones/modulo-05/sesion-1.html){ target="_blank" rel="noopener" }
</div>

<div class="odd-route__step" markdown>
### Sesión 2 · Clasificación y evaluación de modelos

**Retención, conversión y riesgo**

- Regresión logística y árboles de decisión
- Preprocesamiento: codificación y escalado
- Matriz de confusión, precisión y exhaustividad
- Umbrales, costo del error y decisión

[:octicons-arrow-right-24: Ver presentación](../presentaciones/modulo-05/sesion-2.html){ target="_blank" rel="noopener" }
</div>

</div>

## Actividad del módulo

### Predice ventas y churn

Construye un modelo de regresión para ventas y uno de clasificación para churn. Compara con líneas base, evalúa métricas y documenta supuestos y límites.

**Entregable:** Notebook con dos modelos, comparación de métricas y model card de una página.

[ Ver actividad completa :fontawesome-solid-arrow-right: ](../actividades/modulo-05.md){ .md-button .md-button--primary }

## Preguntas orientadoras

1. ¿Cuál es la línea base y por qué es indispensable antes de celebrar un modelo?
2. ¿Qué error es más costoso en tu problema: un falso positivo o un falso negativo?
3. ¿Qué variables no deberías usar aunque mejoren la métrica?

## Recursos para profundizar

- [scikit-learn · User Guide](https://scikit-learn.org/stable/user_guide.html)
- [An Introduction to Statistical Learning](https://www.statlearning.com/)
- [Model Cards for Model Reporting](https://arxiv.org/abs/1810.03993)

## Navegación del nivel

- [Programa del Nivel II](../programa/nivel-2.md)
- [Cronograma](../programa/cronograma.md)
- [Actividades del Nivel II](../actividades/index.md#nivel-ii-predictivo)
