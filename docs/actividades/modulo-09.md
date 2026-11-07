---
title: "Actividad · Módulo 09 · Segmenta y recomienda"
description: "Actividad del Módulo 09 del Diplomado en Organizaciones Dirigidas por Datos: Aplicar RFM y K-Means para segmentar clientes, perfilar los grupos y diseñar una campaña; complementar con un recomendador simple y evaluar su utilidad."
---

# Actividad · Módulo 09

## Segmenta y recomienda

<div class="odd-meta" markdown>
<span class="odd-pill">:fontawesome-solid-layer-group: Nivel III · Prescriptivo</span>
<span class="odd-pill">:fontawesome-solid-calendar-days: Semana 9</span>
<span class="odd-pill">:fontawesome-solid-clock: 6–8 horas</span>
<span class="odd-pill">:fontawesome-solid-users: Individual o parejas</span>
</div>

## Propósito de aprendizaje

Aplicar RFM y K-Means para segmentar clientes, perfilar los grupos y diseñar una campaña; complementar con un recomendador simple y evaluar su utilidad.

## Situación de negocio

**MarketPlace** es un e-commerce con miles de clientes y quiere aumentar la recompra. El equipo de marketing envía las mismas promociones a todos y los resultados son irregulares. La gerente cree que hay grupos con necesidades distintas, pero no sabe cómo identificarlos ni qué ofrecer a cada uno.

Tu tarea es segmentar la base de clientes, describir cada segmento y proponer una acción comercial. Además, construirás un recomendador simple para personalizar la oferta.

## Datos

Genera transacciones sintéticas:

```python
import numpy as np
import pandas as pd

rng = np.random.default_rng(41)
n_clientes = 300
n_transacciones = 1500

clientes = pd.DataFrame({
    "cliente_id": range(1, n_clientes + 1),
    "segmento_oculto": rng.choice(["Fiel", "Ocasional", "Dormido"], n_clientes, p=[0.3, 0.5, 0.2]),
})

transacciones = pd.DataFrame({
    "cliente_id": rng.integers(1, n_clientes + 1, n_transacciones),
    "fecha": pd.to_datetime("2024-01-01") + pd.to_timedelta(rng.integers(0, 365, n_transacciones), unit="D"),
    "producto": rng.choice(["Café", "Té", "Chocolate", "Accesorio"], n_transacciones),
    "monto": rng.gamma(2.0, 18.0, n_transacciones).round(2),
})

transacciones = transacciones.merge(clientes, on="cliente_id")
transacciones.to_csv("transacciones.csv", index=False)
transacciones.head()
```

La columna `segmento_oculto` es solo para validar; no la uses en el clustering.

## Tareas

1. **Explora las transacciones.** Número de clientes, frecuencia, recencia, monto y productos.
2. **Calcula RFM.** Recencia, frecuencia y valor monetario por cliente. Define la fecha de referencia.
3. **Escala las variables** con `StandardScaler` y justifica la transformación.
4. **Aplica K-Means.** Prueba varios valores de k y usa codo y silueta para elegir.
5. **Perfila los segmentos.** Describe tamaño, RFM promedio, productos preferidos y valor total. Asigna un nombre de negocio a cada grupo.
6. **Diseña una campaña.** Para cada segmento define objetivo, oferta, canal, mensaje y KPI.
7. **Construye un recomendador simple.** Puede ser popularidad por segmento, filtrado colaborativo básico o similitud de productos. Evalúa con una métrica sencilla.
8. **Analiza riesgos.** ¿Qué pasa con clientes nuevos? ¿Qué sesgos puede introducir el recomendador?
9. **Prepara un informe** con perfiles, campaña y recomendación de implementación.

## Entregable

- Notebook con RFM, clustering y recomendador.
- Tabla de perfiles de segmento.
- Brief de campaña por segmento.
- Informe de recomendación y riesgos.

## Rúbrica

<div class="rubric-table" markdown>

| Criterio y peso | Logro alto (4–3) | Logro bajo (2–1) |
| :--- | :--- | :--- |
| **Feature engineering y RFM** (20 %) | **Excelente:** RFM correcto, justificado y bien interpretado. **Logrado:** RFM correcto con justificación básica. | **En desarrollo:** RFM incompleto o mal calculado. **Insuficiente:** No construye variables útiles. |
| **Clustering** (25 %) | **Excelente:** Escalado, elección de k y validación rigurosos. **Logrado:** Clustering correcto con validación básica. | **En desarrollo:** Clustering sin justificar. **Insuficiente:** Clustering incorrecto. |
| **Perfilamiento y acción** (25 %) | **Excelente:** Segmentos claros, accionables y conectados con una campaña. **Logrado:** Perfiles razonables y campaña básica. | **En desarrollo:** Perfiles descriptivos sin acción. **Insuficiente:** No traduce segmentos en decisiones. |
| **Recomendador** (15 %) | **Excelente:** Recomendador funcional, evaluado y consciente de sus límites. **Logrado:** Recomendador simple con evaluación básica. | **En desarrollo:** Recomendador sin evaluación. **Insuficiente:** No implementa recomendador. |
| **Ética y riesgos** (15 %) | **Excelente:** Identifica cold start, sesgos y riesgos de personalización. **Logrado:** Menciona riesgos principales. | **En desarrollo:** Riesgos superficiales. **Insuficiente:** Ignora riesgos. |

</div>

## Preguntas de reflexión

1. ¿Qué segmento priorizarías con presupuesto limitado?
2. ¿Qué diferencia hay entre un segmento útil y un segmento solo estadísticamente distinto?
3. ¿Cómo evitarías que el recomendador encierre a los clientes en una sola categoría?

## Recursos de apoyo

- [scikit-learn · Clustering](https://scikit-learn.org/stable/modules/clustering.html)
- [Google · Recommender Systems](https://developers.google.com/machine-learning/recommendation)
- [RFM Analysis · guía](https://www.putler.com/rfm-analysis/)

## Recomendaciones de entrega

- Ejecuta el notebook de principio a fin antes de entregar.
- Incluye una sección de conclusiones orientada a la decisión, no solo resultados técnicos.
- Declara las fuentes, supuestos y limitaciones de tu análisis.
- Si usaste asistentes de IA, indica para qué y verifica cada resultado.
- Cuida la privacidad: anonimiza nombres, correos y datos sensibles.

[Volver a las actividades](index.md){ .md-button }
[Ver el módulo 09](../modulos/modulo-09.md){ .md-button }
