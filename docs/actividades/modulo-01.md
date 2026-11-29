---
title: "Actividad · Módulo 01 · Automatiza un reporte operativo"
description: "Actividad del Módulo 01 del Diplomado en Organizaciones Dirigidas por Datos: aplicar variables, tipos, operadores, f-strings, listas, diccionarios, condicionales, bucles, funciones, validación y pruebas para automatizar un reporte operativo."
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

Aplicar variables, tipos, operadores, f-strings, listas, diccionarios, condicionales, bucles, funciones, validación y pruebas para automatizar un reporte operativo verificable.

## Situación de negocio

**Distribuidora Andina** paga comisiones a sus vendedores y necesita un reporte diario de cobranza. Hoy una persona lo hace en una hoja de cálculo: copia ventas, calcula comisiones, revisa facturas vencidas y escribe alertas. El proceso tarda dos horas, tiene errores y no deja rastro de los casos inválidos.

Tu tarea es construir un script en Python que reciba una lista de ventas, valide los registros y genere un reporte con comisión, estado de cobranza y totales.

## Datos de entrada

Crea la siguiente lista en tu notebook. **No cambies los datos originales**: si quieres probar más casos, agrega registros al final.

```python
ventas = [
    {"vendedor": "Ana",      "monto": 12500, "meta": 10000, "dias_vencido": 0},
    {"vendedor": "Luis",     "monto": 8200,  "meta": 10000, "dias_vencido": 12},
    {"vendedor": "Marta",    "monto": 15800, "meta": 12000, "dias_vencido": 45},
    {"vendedor": "Pedro",    "monto": -300,  "meta": 9000,  "dias_vencido": 3},
    {"vendedor": "Ana",      "monto": 6400,  "meta": 10000, "dias_vencido": 31},
    {"vendedor": "Sofía",    "monto": 10000, "meta": 10000, "dias_vencido": 0},
    {"vendedor": "Carlos",   "monto": 10001, "meta": 10000, "dias_vencido": 30},
    {"vendedor": "Elena",    "monto": 0,     "meta": 8000,  "dias_vencido": 5},
    {"vendedor": "Diego",    "monto": 7200,  "meta": 9000,  "dias_vencido": 30},
    {"vendedor": "Lucía",    "monto": 18000, "meta": 15000, "dias_vencido": 61},
    {"vendedor": "Tomás",    "monto": 4800,  "meta": 6000,  "dias_vencido": 29},
    {"vendedor": "Valentina","monto": 9600,  "meta": 10000, "dias_vencido": 31},
]
```

### Casos especiales incluidos

| Registro | Caso | Comportamiento esperado |
| :--- | :--- | :--- |
| Pedro | Monto negativo | Registro inválido, sin comisión ni estado |
| Elena | Monto cero | Registro inválido, sin comisión ni estado |
| Sofía | Monto igual a la meta | Comisión del 3 % |
| Carlos | Monto apenas superior a la meta | Comisión del 5 % |
| Carlos / Diego | 30 días vencidos | Estado `En riesgo` |
| Ana / Valentina | 31 días vencidos | Estado `Crítico` |
| Ana | Aparece dos veces | Se procesa dos veces; el resumen por vendedor es opcional |

## Reglas de negocio

- Comisión del **3 %** sobre el monto si **no se supera** la meta.
- Comisión del **5 %** sobre el monto si **se supera** la meta.
- Estado de cobranza:
  - `Al día` si `dias_vencido == 0`.
  - `En riesgo` si `1 <= dias_vencido <= 30`.
  - `Crítico` si `dias_vencido > 30`.
- Un monto **negativo o cero** es un registro inválido: no genera comisión, no se le calcula estado y debe reportarse.
- La meta exacta **no** se considera superada.

## Tareas

### Tarea 1 · Explora los datos

Cuenta cuántos registros hay con `len(ventas)`, revisa los tipos de sus campos con `type()` e identifica a mano los registros inválidos. No escribas todavía el reporte completo.

### Tarea 2 · Construye una ficha individual

Elige un registro válido y crea variables `vendedor`, `monto`, `meta` y `dias_vencido`. Calcula la comisión, el porcentaje de la meta y el estado. Imprime una ficha con f-strings, por ejemplo:

```text
Vendedor: Ana
Venta: $12,500.00
Meta: $10,000.00
Cumplimiento: 125.0%
Comisión: $625.00
Estado: Al día
```

Comprueba con `type()` que `monto` y `meta` son numéricos. Usa operadores aritméticos, comparaciones y formato de números. Esta parte refuerza la Sesión 1.

### Tarea 3 · Escribe las funciones

Implementa y documenta:

```python
def calcular_comision(monto, meta):
    """Devuelve la comisión según la regla de negocio."""
    ...

def estado_cobranza(dias_vencido):
    """Devuelve el estado de cobranza."""
    ...
```

Usa condicionales y `return`. No imprimas dentro de las funciones: devuelve el resultado.

### Tarea 4 · Valida y prueba los límites

Verifica con `assert` los casos de la tabla anterior:

```python
assert calcular_comision(10000, 10000) == 300.0
assert calcular_comision(10001, 10000) == 500.05
assert calcular_comision(0, 10000) == 0.0
assert calcular_comision(-300, 9000) == 0.0
assert estado_cobranza(0) == "Al día"
assert estado_cobranza(30) == "En riesgo"
assert estado_cobranza(31) == "Crítico"
```

### Tarea 5 · Recorre y acumula

Con un bucle `for`, procesa todos los registros. Usa `continue` para saltar los inválidos y acumula:

- total de ventas válidas;
- total de comisiones;
- cantidad de registros inválidos;
- una línea de reporte por cada registro válido;
- una línea de alerta por cada registro inválido, por ejemplo: `Pedro: registro inválido`.

### Tarea 6 · Genera y guarda el reporte

Construye una lista de líneas, únela con `"\n".join(...)` y guarda el resultado en `reporte.txt` con `with open(..., "w", encoding="utf-8")`.

### Tarea 7 · Analiza y recomienda

Responde:

- ¿Cuántos registros se procesaron y cuántos fueron inválidos?
- ¿Cuál es el total de comisiones?
- ¿Qué vendedor generó más comisión? (opcional: resumen por vendedor con un diccionario).
- ¿Qué recomendarías para reducir los registros inválidos?
- ¿Qué parte del proceso todavía requiere revisión humana?

## Autochequeo

Al procesar los 12 registros con las reglas anteriores deberías obtener:

| Indicador | Valor esperado |
| :--- | ---: |
| Registros totales | 12 |
| Registros válidos | 10 |
| Registros inválidos | 2 |
| Ventas válidas | $102,501.00 |
| Comisiones | $4,201.05 |
| Porcentaje de inválidos | 16.7 % |
| Mayor comisión individual | Lucía: $900.00 |

Si tus totales no coinciden, revisa los casos límite antes de cambiar los datos.

## Entregable

- Notebook reproducible con la ficha individual, las funciones y el reporte.
- Archivo `reporte.txt` generado por el script.
- Bloque de pruebas con `assert` y sus resultados.
- Breve análisis con totales, recomendación y límites del script.

## Rúbrica

<div class="rubric-table" markdown>

| Criterio y peso | Logro alto (4–3) | Logro bajo (2–1) |
| :--- | :--- | :--- |
| **Ficha individual y cálculos básicos** (20 %) | **Excelente:** Usa variables, tipos, operadores y f-strings correctamente; la ficha es clara y verificable. **Logrado:** La ficha calcula bien con detalles de formato menores. | **En desarrollo:** Errores en tipos, operadores o formato. **Insuficiente:** No construye una ficha funcional. |
| **Funciones y lógica** (20 %) | **Excelente:** Funciones parametrizadas, documentadas, con `return` y condiciones correctas. **Logrado:** Funciones correctas con documentación básica. | **En desarrollo:** Funciones rígidas, sin retorno o con condiciones incompletas. **Insuficiente:** No usa funciones o están mal estructuradas. |
| **Validación y pruebas** (20 %) | **Excelente:** Detecta inválidos, prueba los límites con `assert` y explica cada caso. **Logrado:** Valida y prueba los casos principales. | **En desarrollo:** Validación o pruebas incompletas. **Insuficiente:** El programa falla ante datos inválidos. |
| **Reporte, totales y archivo** (25 %) | **Excelente:** Reporte legible, totales correctos y archivo UTF-8 reproducible. **Logrado:** Reporte comprensible con la información principal. | **En desarrollo:** Reporte desordenado, totales incompletos o archivo mal guardado. **Insuficiente:** No genera un reporte utilizable. |
| **Análisis, ética y reflexión** (15 %) | **Excelente:** Interpreta los resultados, prioriza acciones y reconoce límites, privacidad y riesgos. **Logrado:** Análisis básico con recomendaciones razonables. | **En desarrollo:** Análisis superficial o recomendaciones genéricas. **Insuficiente:** No interpreta los resultados ni reconoce límites. |

</div>

## Preguntas de reflexión

1. ¿Qué parte del proceso seguiría requiriendo revisión humana?
2. ¿Qué caso límite es más peligroso si no se prueba y por qué?
3. ¿Qué harías si la regla de comisión cambia cada mes?
4. ¿Cómo explicarías la ficha individual a un gerente que solo quiere ver el total?

## Recursos de apoyo

- [Python · Funciones](https://docs.python.org/es/3/tutorial/controlflow.html#defining-functions)
- [Python · Estructuras de datos](https://docs.python.org/es/3/tutorial/datastructures.html)
- [Python · Entrada y salida de archivos](https://docs.python.org/es/3/tutorial/inputoutput.html#reading-and-writing-files)
- [Google Colab](https://colab.research.google.com/)
- [Automate the Boring Stuff · Capítulos 1–3](https://automatetheboringstuff.com/)
- [Dive into Python 3](https://diveintopython3.net/)

## Recomendaciones de entrega

- Ejecuta el notebook de principio a fin antes de entregar.
- Incluye la ficha individual y el bloque de pruebas con `assert`.
- Verifica que `reporte.txt` se genere con tildes y eñes correctas.
- Incluye una sección de conclusiones orientada a la decisión, no solo resultados técnicos.
- Declara las fuentes, supuestos y limitaciones de tu análisis.
- Si usaste asistentes de IA, indica para qué y verifica cada resultado.
- Cuida la privacidad: anonimiza nombres, correos y datos sensibles.

[ Volver a las actividades ](index.md){ .md-button }
[ Ver el módulo 01 ](../modulos/modulo-01.md){ .md-button }
