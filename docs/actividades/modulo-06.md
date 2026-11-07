---
title: "Actividad · Módulo 06 · Audita un modelo de crédito"
description: "Actividad del Módulo 06 del Diplomado en Organizaciones Dirigidas por Datos: Evaluar un modelo de decisión desde la explicabilidad, la equidad y la gobernanza, y traducir los hallazgos en una política de decisión responsable."
---

# Actividad · Módulo 06

## Audita un modelo de crédito

<div class="odd-meta" markdown>
<span class="odd-pill">:fontawesome-solid-layer-group: Nivel II · Predictivo</span>
<span class="odd-pill">:fontawesome-solid-calendar-days: Semana 6</span>
<span class="odd-pill">:fontawesome-solid-clock: 5–6 horas</span>
<span class="odd-pill">:fontawesome-solid-users: Individual o parejas</span>
</div>

## Propósito de aprendizaje

Evaluar un modelo de decisión desde la explicabilidad, la equidad y la gobernanza, y traducir los hallazgos en una política de decisión responsable.

## Situación de negocio

**MicroCrédito** es una fintech que otorga préstamos pequeños a emprendedores. El equipo de riesgo construyó un modelo para priorizar solicitudes, pero el regulador exige explicar las decisiones y demostrar que no se discrimina por grupo. La gerencia teme que el modelo sea preciso pero imposible de defender.

Tu tarea es auditar el modelo, documentar sus explicaciones y proponer una política de decisión con mitigaciones.

## Datos

Genera un dataset sintético de solicitudes:

```python
import numpy as np
import pandas as pd

rng = np.random.default_rng(11)
n = 800

solicitudes = pd.DataFrame({
    "ingreso_mensual": rng.normal(650, 220, n).clip(120, None),
    "deuda_ingreso": rng.uniform(0.05, 0.85, n),
    "antiguedad_laboral": rng.integers(0, 20, n),
    "monto_solicitado": rng.uniform(300, 5000, n),
    "grupo": rng.choice(["A", "B"], n, p=[0.6, 0.4]),
    "edad": rng.integers(18, 70, n),
})

prob = 1 / (1 + np.exp(-(
    -1.2 + 2.8 * solicitudes["deuda_ingreso"]
    - 0.04 * solicitudes["antiguedad_laboral"]
    - 0.002 * solicitudes["ingreso_mensual"]
    + 0.25 * (solicitudes["grupo"] == "B")
)))
solicitudes["aprobado"] = rng.binomial(1, prob)

solicitudes.to_csv("credito.csv", index=False)
solicitudes.head()
```

El grupo `B` fue construido con una probabilidad base distinta. Analiza si el modelo aprende o amplifica esa diferencia.

## Tareas

1. **Entrena un modelo interpretable** (regresión logística y/o árbol) para predecir `aprobado`.
2. **Evalúa el desempeño general** con matriz de confusión, precisión, exhaustividad y AUC. Compara con una línea base.
3. **Analiza la explicabilidad global.** Identifica las variables más importantes y su dirección. Usa coeficientes, importancia de árbol o dependencia parcial.
4. **Analiza la explicabilidad local.** Selecciona dos solicitudes con decisiones distintas y explica por qué el modelo las clasificó así.
5. **Audita la equidad.** Compara tasas de aprobación, falsos positivos y falsos negativos entre grupos A y B. Discute si la diferencia es justificable.
6. **Identifica riesgos.** Construye una matriz de riesgos: sesgo, privacidad, fuga de datos, sobreajuste, uso fuera de contexto y opacidad.
7. **Propón mitigaciones.** Variables a revisar, umbrales por grupo, revisión humana, documentación y monitoreo.
8. **Redacta una política de decisión** de una página: cuándo se aprueba automáticamente, cuándo se escala a revisión y cómo se explica al solicitante.
9. **Prepara un resumen ejecutivo** para el comité de riesgos.

## Entregable

- Informe de auditoría con explicabilidad y análisis de equidad.
- Matriz de riesgos y plan de mitigación.
- Política de decisión de una página.
- Resumen ejecutivo para el comité.

## Rúbrica

<div class="rubric-table" markdown>

| Criterio y peso | Logro alto (4–3) | Logro bajo (2–1) |
| :--- | :--- | :--- |
| **Desempeño del modelo** (15 %) | **Excelente:** Modelo correcto, evaluado y comparado con línea base. **Logrado:** Modelo funcional con evaluación básica. | **En desarrollo:** Modelo débil o mal evaluado. **Insuficiente:** No hay modelo funcional. |
| **Explicabilidad** (25 %) | **Excelente:** Explicaciones globales y locales claras, correctas y conectadas con la decisión. **Logrado:** Explicaciones correctas con poca profundidad. | **En desarrollo:** Explicaciones superficiales o incorrectas. **Insuficiente:** No explica el modelo. |
| **Análisis de equidad** (25 %) | **Excelente:** Detecta brechas, las cuantifica y discute su justificación. **Logrado:** Analiza brechas principales. | **En desarrollo:** Análisis de equidad incompleto. **Insuficiente:** Ignora sesgos evidentes. |
| **Riesgos y mitigación** (20 %) | **Excelente:** Matriz completa y mitigaciones concretas y viables. **Logrado:** Riesgos y mitigaciones razonables. | **En desarrollo:** Riesgos genéricos. **Insuficiente:** No identifica riesgos. |
| **Comunicación y política** (15 %) | **Excelente:** Política clara, defendible y centrada en las personas. **Logrado:** Política comprensible con algunos vacíos. | **En desarrollo:** Política vaga o contradictoria. **Insuficiente:** No propone una política de decisión. |

</div>

## Preguntas de reflexión

1. ¿Qué significa que un modelo sea justo cuando los grupos tienen historias diferentes?
2. ¿Qué explicación le darías a una persona cuya solicitud fue rechazada?
3. ¿Qué harías si el modelo más preciso es también el menos explicable?

## Recursos de apoyo

- [Interpretable Machine Learning · Molnar](https://christophm.github.io/interpretable-ml-book/)
- [SHAP · Documentation](https://shap.readthedocs.io/)
- [Fairness and Machine Learning](https://fairmlbook.org/)

## Recomendaciones de entrega

- Ejecuta el notebook de principio a fin antes de entregar.
- Incluye una sección de conclusiones orientada a la decisión, no solo resultados técnicos.
- Declara las fuentes, supuestos y limitaciones de tu análisis.
- Si usaste asistentes de IA, indica para qué y verifica cada resultado.
- Cuida la privacidad: anonimiza nombres, correos y datos sensibles.

[ Volver a las actividades ](index.md){ .md-button }
[ Ver el módulo 06 ](../modulos/modulo-06.md){ .md-button }
