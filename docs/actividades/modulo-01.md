---
title: "Actividad · Módulo 01 · Automatiza un reporte operativo"
description: "Actividad del Módulo 01 del Diplomado en Organizaciones Dirigidas por Datos: Aplicar variables, estructuras de control, listas, diccionarios y funciones para automatizar un cálculo repetitivo y generar un reporte verificable."
---

# Actividad · Módulo 01

## Automatiza un reporte operativo

<div class="odd-meta" markdown>
<span class="odd-pill">:fontawesome-solid-layer-group: Nivel I · Fundamentos</span>
<span class="odd-pill">:fontawesome-solid-calendar-days: Semana 1</span>
<span class="odd-pill">:fontawesome-solid-clock: 3–4 horas</span>
<span class="odd-pill">:fontawesome-solid-users: Individual</span>
</div>

## Propósito de aprendizaje

Aplicar variables, estructuras de control, listas, diccionarios y funciones para automatizar un cálculo repetitivo y generar un reporte verificable.

## Situación de negocio

**Distribuidora Andina** paga comisiones a sus vendedores y necesita un reporte diario de cobranza. Hoy una persona lo hace en una hoja de cálculo: copia ventas, calcula comisiones, revisa facturas vencidas y escribe alertas. El proceso tarda dos horas, tiene errores y no deja rastro de los casos inválidos.

Tu tarea es construir un script en Python que reciba una lista de ventas y genere un reporte con comisión, estado de cobranza y alertas.

## Datos

Crea la siguiente lista en tu notebook. Puedes agregar más registros y casos inválidos:

```python
ventas = [
    {"vendedor": "Ana",   "monto": 12500, "meta": 10000, "dias_vencido": 0},
    {"vendedor": "Luis",  "monto": 8200,  "meta": 10000, "dias_vencido": 12},
    {"vendedor": "Marta", "monto": 15800, "meta": 12000, "dias_vencido": 45},
    {"vendedor": "Pedro", "monto": -300,  "meta": 9000,  "dias_vencido": 3},
    {"vendedor": "Ana",   "monto": 6400,  "meta": 10000, "dias_vencido": 31},
]
```

Reglas de negocio:

- Comisión del **3 %** sobre el monto si no se supera la meta.
- Comisión del **5 %** sobre el monto si se supera la meta.
- Estado de cobranza: `Al día` si `dias_vencido == 0`; `En riesgo` si está entre 1 y 30; `Crítico` si supera 30.
- Un monto negativo o cero es un registro inválido: no genera comisión y debe reportarse.

## Tareas

1. **Crea la estructura de datos.** Copia la lista y agrega al menos tres registros propios, incluyendo un caso inválido.
2. **Escribe una función `calcular_comision(monto, meta)`** que devuelva la comisión según las reglas. Documéntala con un docstring.
3. **Escribe una función `estado_cobranza(dias_vencido)`** que devuelva el estado y una alerta textual.
4. **Recorre la lista con un bucle** y construye un reporte con una línea por vendedor.
5. **Valida los datos.** Si el monto es negativo o cero, agrega el registro a una lista de inválidos y explica por qué no se procesó.
6. **Calcula totales.** Comisión total, número de vendedores, ventas totales y porcentaje de registros inválidos.
7. **Guarda el reporte** en un archivo `reporte.txt` y muestra el resumen en pantalla.
8. **Prueba con casos límite.** Monto exactamente igual a la meta, monto cero, 30 días vencidos y 31 días vencidos.

## Entregable

- Notebook reproducible con el código y las pruebas.
- Archivo `reporte.txt` generado por el script.
- Breve explicación de las decisiones de validación y de los casos límite.

## Rúbrica

<div class="rubric-table" markdown>

| Criterio y peso | Logro alto (4–3) | Logro bajo (2–1) |
| :--- | :--- | :--- |
| **Corrección del cálculo** (30 %) | **Excelente:** Comisiones y estados correctos en todos los casos, incluidos los límites. **Logrado:** Cálculos correctos con errores menores en casos límite. | **En desarrollo:** Errores en reglas o casos límite. **Insuficiente:** El cálculo no sigue las reglas. |
| **Uso de funciones** (20 %) | **Excelente:** Funciones claras, parametrizadas, documentadas y reutilizables. **Logrado:** Funciones correctas con documentación básica. | **En desarrollo:** Funciones rígidas o sin parámetros. **Insuficiente:** No usa funciones o están mal estructuradas. |
| **Validación y robustez** (20 %) | **Excelente:** Detecta y reporta datos inválidos sin romper el programa. **Logrado:** Valida los casos principales. | **En desarrollo:** Validación incompleta. **Insuficiente:** El programa falla ante datos inválidos. |
| **Claridad del reporte** (20 %) | **Excelente:** Reporte legible, con totales y alertas útiles. **Logrado:** Reporte comprensible con la información principal. | **En desarrollo:** Reporte desordenado o incompleto. **Insuficiente:** No genera un reporte utilizable. |
| **Reflexión** (10 %) | **Excelente:** Explica qué automatizaría después y qué riesgos ve. **Logrado:** Reflexión básica sobre el ejercicio. | **En desarrollo:** Reflexión superficial. **Insuficiente:** No reflexiona sobre el proceso. |

</div>

## Preguntas de reflexión

1. ¿Qué parte del proceso seguiría requiriendo revisión humana?
2. ¿Cómo probarías el script antes de usarlo con datos reales?
3. ¿Qué harías si la regla de comisión cambia cada mes?

## Recursos de apoyo

- [Python · Funciones](https://docs.python.org/es/3/tutorial/controlflow.html#defining-functions)
- [Google Colab](https://colab.research.google.com/)
- [Automate the Boring Stuff · Capítulos 1–3](https://automatetheboringstuff.com/)

## Recomendaciones de entrega

- Ejecuta el notebook de principio a fin antes de entregar.
- Incluye una sección de conclusiones orientada a la decisión, no solo resultados técnicos.
- Declara las fuentes, supuestos y limitaciones de tu análisis.
- Si usaste asistentes de IA, indica para qué y verifica cada resultado.
- Cuida la privacidad: anonimiza nombres, correos y datos sensibles.

[ Volver a las actividades ](index.md){ .md-button }
[ Ver el módulo 01 ](../modulos/modulo-01.md){ .md-button }
