---
title: "Actividad · Módulo 10 · Optimiza el mix de producción"
description: "Actividad del Módulo 10 del Diplomado en Organizaciones Dirigidas por Datos: Formular y resolver un problema de programación lineal, interpretar la solución, analizar sensibilidad y comparar escenarios para recomendar una decisión."
---

# Actividad · Módulo 10

## Optimiza el mix de producción

<div class="odd-meta" markdown>
<span class="odd-pill">:fontawesome-solid-layer-group: Nivel III · Prescriptivo</span>
<span class="odd-pill">:fontawesome-solid-calendar-days: Semana 10</span>
<span class="odd-pill">:fontawesome-solid-clock: 6–8 horas</span>
<span class="odd-pill">:fontawesome-solid-users: Individual o parejas</span>
</div>

## Propósito de aprendizaje

Formular y resolver un problema de programación lineal, interpretar la solución, analizar sensibilidad y comparar escenarios para recomendar una decisión.

## Situación de negocio

**Panadería Industrial** produce tres líneas: pan artesanal, galletas y tortas. Tiene capacidad limitada de horno, horas de mano de obra e insumos. La demanda también es limitada. El gerente quiere maximizar el margen de contribución semanal, pero necesita entender qué restricción limita el negocio y cómo cambiaría la producción si cambian los precios o la disponibilidad de insumos.

Tu tarea es construir un modelo de optimización y convertirlo en una recomendación clara.

## Datos

Trabaja con estos datos (puedes ajustarlos y documentar los cambios):

| Producto | Margen unitario | Horas de horno | Horas de mano de obra | Harina (kg) | Demanda máxima |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Pan artesanal | 1.20 | 0.35 | 0.20 | 0.50 | 900 |
| Galletas | 0.80 | 0.20 | 0.15 | 0.30 | 1200 |
| Tortas | 3.50 | 0.80 | 0.60 | 1.20 | 300 |

Recursos disponibles por semana:

- Horno: **420 horas**.
- Mano de obra: **300 horas**.
- Harina: **800 kg**.

Supón que todo lo producido se vende hasta la demanda máxima.

## Tareas

1. **Formula el modelo.** Define variables de decisión, función objetivo y restricciones. Escríbelo en notación matemática.
2. **Implementa el modelo en PuLP.** Crea variables, objetivo y restricciones. Resuelve y muestra el estado.
3. **Interpreta la solución.** Producción óptima, margen total y uso de cada recurso.
4. **Identifica la restricción activa.** ¿Qué recurso limita el margen? ¿Cuánto valdría una hora adicional?
5. **Analiza sensibilidad.** Cambia la disponibilidad de horno, mano de obra y harina en ±10 % y registra el efecto.
6. **Evalúa escenarios.** Precio del pan +15 %, demanda de tortas -20 %, harina -100 kg. Compara con la solución base.
7. **Analiza supuestos.** ¿Qué pasa si los márgenes no son lineales o si hay costos fijos?
8. **Escribe un memo de decisión** con la recomendación, los supuestos y los límites del modelo.

## Entregable

- Notebook con formulación, implementación y resultados.
- Tabla de sensibilidad y escenarios.
- Memo de decisión de una página.

## Rúbrica

<div class="rubric-table" markdown>

| Criterio y peso | Logro alto (4–3) | Logro bajo (2–1) |
| :--- | :--- | :--- |
| **Formulación** (25 %) | **Excelente:** Variables, objetivo y restricciones correctos y bien justificados. **Logrado:** Formulación correcta con detalles menores. | **En desarrollo:** Formulación incompleta o confusa. **Insuficiente:** No formula el problema. |
| **Implementación** (25 %) | **Excelente:** Modelo PuLP correcto, reproducible y bien documentado. **Logrado:** Modelo funcional con documentación básica. | **En desarrollo:** Modelo con errores o difícil de reproducir. **Insuficiente:** No implementa el modelo. |
| **Interpretación** (20 %) | **Excelente:** Explica la solución, los recursos activos y el valor marginal. **Logrado:** Interpretación correcta con poca profundidad. | **En desarrollo:** Interpretación superficial. **Insuficiente:** No interpreta los resultados. |
| **Sensibilidad y escenarios** (20 %) | **Excelente:** Analiza sensibilidad y escenarios con conclusiones claras. **Logrado:** Análisis básico de escenarios. | **En desarrollo:** Análisis incompleto. **Insuficiente:** No analiza sensibilidad. |
| **Comunicación** (10 %) | **Excelente:** Memo claro, accionable y consciente de los supuestos. **Logrado:** Memo comprensible. | **En desarrollo:** Memo técnico sin decisión. **Insuficiente:** No comunica recomendación. |

</div>

## Preguntas de reflexión

1. ¿Qué restricción conviene relajar primero y por qué?
2. ¿Qué supuesto del modelo es más frágil en la realidad?
3. ¿Cómo explicarías el precio sombra a alguien que no sabe optimización?

## Recursos de apoyo

- [PuLP · Documentation](https://coin-or.github.io/pulp/)
- [Google OR-Tools · Optimization](https://developers.google.com/optimization)
- [MIT OpenCourseWare · Linear Programming](https://ocw.mit.edu/search/?q=linear%20programming)

## Recomendaciones de entrega

- Ejecuta el notebook de principio a fin antes de entregar.
- Incluye una sección de conclusiones orientada a la decisión, no solo resultados técnicos.
- Declara las fuentes, supuestos y limitaciones de tu análisis.
- Si usaste asistentes de IA, indica para qué y verifica cada resultado.
- Cuida la privacidad: anonimiza nombres, correos y datos sensibles.

[Volver a las actividades](index.md){ .md-button }
[Ver el módulo 10](../modulos/modulo-10.md){ .md-button }
