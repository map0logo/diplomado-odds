---
title: "Actividad · Módulo 02 · Depura el dataset de ventas"
description: "Actividad del Módulo 02 del Diplomado en Organizaciones Dirigidas por Datos: Diagnosticar y limpiar un dataset con problemas típicos de la vida real, documentando cada decisión para que el análisis sea reproducible y auditable."
---

# Actividad · Módulo 02

## Depura el dataset de ventas

<div class="odd-meta" markdown>
<span class="odd-pill">:fontawesome-solid-layer-group: Nivel I · Fundamentos</span>
<span class="odd-pill">:fontawesome-solid-calendar-days: Semana 2</span>
<span class="odd-pill">:fontawesome-solid-clock: 4–5 horas</span>
<span class="odd-pill">:fontawesome-solid-users: Individual</span>
</div>

## Propósito de aprendizaje

Diagnosticar y limpiar un dataset con problemas típicos de la vida real, documentando cada decisión para que el análisis sea reproducible y auditable.

## Situación de negocio

**Tienda Nova** exporta las ventas de sus cinco sucursales a un CSV. El archivo llegó con duplicados, fechas en formatos distintos, montos negativos, clientes sin nombre y productos escritos de varias formas. El gerente quiere un reporte confiable, pero primero necesita saber qué se puede usar y qué no.

Tu tarea es convertir ese archivo en un dataset limpio y dejar una bitácora de decisiones.

## Datos

Genera el archivo con este código:

```python
import pandas as pd

datos = pd.DataFrame({
    "id_venta": [1, 2, 2, 3, 4, 5, 6, 7, 8, 9, 10, None],
    "fecha": ["2025-01-05", "05/01/2025", "05/01/2025", "2025-01-07",
              "2025-01-08", "2025-01-09", "2025-01-10", "2025-01-11",
              "2025-01-12", "2025-01-13", "2025-01-14", "2025-01-15"],
    "sucursal": ["Centro", "Norte", "Norte", "Sur", "Centro", "Este",
                 "Oeste", "Centro", "Norte", "Sur", "Este", "Oeste"],
    "cliente": ["Ana", None, "Ana", "Luis", "Marta", "Pedro", None,
                "Ana", "Luis", "Marta", "Pedro", "Sofía"],
    "producto": ["Café", "cafe", "Café", "Té", "TÉ", "Café", "Té",
                 "Café", "Té", "Café", "Té", "Café"],
    "cantidad": [2, 1, 1, 3, 2, 1, 2, 1, 1, 2, 3, 1],
    "precio_unitario": [5.0, 5.0, 5.0, 3.5, 3.5, 5.0, 3.5, 5.0, 3.5, 5.0, 3.5, 5.0],
    "monto": [10.0, 5.0, 5.0, 10.5, 7.0, 5.0, 7.0, 5.0, 3.5, -10.0, 10.5, 5.0],
})

datos.to_csv("ventas_crudas.csv", index=False)
```

El dataset tiene, al menos: un duplicado exacto, un `id_venta` nulo, fechas en dos formatos, nombres de producto inconsistentes, un cliente nulo y un monto negativo.

## Tareas

1. **Carga el CSV** con Pandas y muestra las primeras filas, dimensiones, tipos y valores nulos.
2. **Diagnostica la calidad.** Cuenta duplicados, nulos por columna, valores únicos de `producto` y rangos de `monto`, `cantidad` y `precio_unitario`.
3. **Estandariza fechas y productos.** Convierte `fecha` a `datetime` y normaliza `producto` a minúsculas y sin espacios extra. Corrige las variantes de Café y Té.
4. **Trata duplicados y nulos.** Decide qué hacer con el duplicado, el `id_venta` nulo y el cliente nulo. Justifica cada decisión.
5. **Corrige inconsistencias.** Recalcula `monto` como `cantidad * precio_unitario` y documenta las diferencias con el valor original. Marca los casos negativos.
6. **Crea variables derivadas.** Añade `año`, `mes`, `dia_semana` y `monto_valido`.
7. **Exporta** el dataset limpio a `ventas_limpias.csv` y guarda una tabla de cambios.
8. **Escribe una bitácora** con: problema encontrado, decisión tomada, justificación e impacto esperado.

## Entregable

- Notebook reproducible con el diagnóstico y la limpieza.
- Archivo `ventas_limpias.csv`.
- Bitácora de decisiones (tabla o sección en el notebook).
- Resumen de tres hallazgos sobre la calidad de los datos.

## Rúbrica

<div class="rubric-table" markdown>

| Criterio y peso | Logro alto (4–3) | Logro bajo (2–1) |
| :--- | :--- | :--- |
| **Diagnóstico de calidad** (25 %) | **Excelente:** Identifica todos los problemas relevantes con evidencia cuantitativa. **Logrado:** Identifica la mayoría de los problemas. | **En desarrollo:** Diagnóstico parcial. **Insuficiente:** No detecta problemas evidentes. |
| **Decisiones de limpieza** (30 %) | **Excelente:** Cada decisión está justificada y su impacto es claro. **Logrado:** Decisiones correctas con justificación básica. | **En desarrollo:** Decisiones sin justificar o inconsistentes. **Insuficiente:** Limpieza incorrecta o destructiva. |
| **Transformación y reproducibilidad** (20 %) | **Excelente:** Pipeline reproducible, tipos correctos y variables derivadas útiles. **Logrado:** Pipeline funcional con detalles menores. | **En desarrollo:** Código frágil o difícil de reproducir. **Insuficiente:** No se puede ejecutar. |
| **Comunicación** (15 %) | **Excelente:** La bitácora y el resumen son claros y orientados al negocio. **Logrado:** Comunicación comprensible. | **En desarrollo:** Exceso de detalle técnico o falta de contexto. **Insuficiente:** No explica qué se hizo. |
| **Ética y límites** (10 %) | **Excelente:** Reconoce el impacto de imputar o eliminar datos y los límites del dataset. **Logrado:** Menciona límites relevantes. | **En desarrollo:** Límites superficiales. **Insuficiente:** Ignora el impacto de la limpieza. |

</div>

## Preguntas de reflexión

1. ¿Qué decisión de limpieza podría cambiar una conclusión del negocio?
2. ¿Cuándo es mejor marcar un dato como inválido en lugar de eliminarlo?
3. ¿Qué información necesitarías para imputar el cliente nulo sin inventar?

## Recursos de apoyo

- [Pandas · Working with missing data](https://pandas.pydata.org/docs/user_guide/missing_data.html)
- [Pandas · Duplicated values](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.duplicated.html)
- [Pandas · Group by](https://pandas.pydata.org/docs/user_guide/groupby.html)

## Recomendaciones de entrega

- Ejecuta el notebook de principio a fin antes de entregar.
- Incluye una sección de conclusiones orientada a la decisión, no solo resultados técnicos.
- Declara las fuentes, supuestos y limitaciones de tu análisis.
- Si usaste asistentes de IA, indica para qué y verifica cada resultado.
- Cuida la privacidad: anonimiza nombres, correos y datos sensibles.

[ Volver a las actividades ](index.md){ .md-button }
[ Ver el módulo 02 ](../modulos/modulo-02.md){ .md-button }
