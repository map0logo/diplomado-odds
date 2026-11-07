---
title: "Módulo 07 · Pronóstico de series de tiempo para la gestión empresarial"
description: "Componentes de las series temporales, descomposición, medias móviles, Holt-Winters, ARIMA automatizado, backtesting y pronóstico de ventas, inventario y demanda."
---

# Módulo 07 · Pronóstico de series de tiempo para la gestión empresarial

<div class="odd-meta" markdown>
<span class="odd-pill">:fontawesome-solid-layer-group: Nivel II · Predictivo</span>
<span class="odd-pill">:fontawesome-solid-calendar-days: Semana 7</span>
<span class="odd-pill">:fontawesome-solid-user: Prof. Anavelyz Pérez</span>
<span class="odd-pill">:fontawesome-solid-clock: 2 sesiones · 6 h</span>
</div>

## Enfoque del módulo

El tiempo introduce dependencias que los modelos tradicionales no capturan. Este módulo enseña a mirar una serie temporal antes de modelarla, a separar tendencia, estacionalidad y ruido, y a validar pronósticos con backtesting. El resultado no es una cifra única, sino un rango de escenarios para decidir con incertidumbre.

## Resultados de aprendizaje

Al finalizar este módulo, el participante será capaz de:

- Identificar tendencia, estacionalidad, ciclos y ruido en una serie.
- Aplicar descomposición y pruebas básicas de estacionariedad.
- Construir pronósticos con medias móviles, Holt-Winters y ARIMA.
- Evaluar pronósticos con backtesting y métricas adecuadas.
- Comunicar escenarios e intervalos de incertidumbre para la decisión.

## Conceptos clave

`Tendencia` · `Estacionalidad` · `Ciclos` · `Ruido` · `Descomposición` · `Estacionariedad` · `Holt-Winters` · `ARIMA` · `Backtesting` · `Intervalos de pronóstico`

## Sesiones de la semana

Este módulo se dicta en dos sesiones de tres horas académicas. La primera prioriza fundamentos y demostración; la segunda profundiza en aplicación, práctica y cierre de la actividad.

<div class="grid" markdown>

<div class="odd-route__step" markdown>
### Sesión 1 · Componentes y exploración de series temporales

**Antes de modelar, mirar**

- Tendencia, estacionalidad, ciclos y ruido
- Visualización y descomposición
- Estacionariedad y transformaciones
- Errores frecuentes al leer una serie

[:octicons-arrow-right-24: Ver presentación](../presentaciones/modulo-07/sesion-1.html){ target="_blank" rel="noopener" }
</div>

<div class="odd-route__step" markdown>
### Sesión 2 · Modelos de pronóstico y escenarios

**Predecir con un rango, no con una certeza**

- Promedios móviles y suavizamiento exponencial
- Holt-Winters y ARIMA automatizado
- Backtesting y métricas de error
- Escenarios, intervalos y decisiones de inventario

[:octicons-arrow-right-24: Ver presentación](../presentaciones/modulo-07/sesion-2.html){ target="_blank" rel="noopener" }
</div>

</div>

## Actividad del módulo

### Pronóstico de demanda

Pronostica la demanda mensual a seis meses con descomposición, Holt-Winters y backtesting; compara escenarios y recomienda inventario y capacidad.

**Entregable:** Notebook, gráfico de pronóstico con intervalos y memo con recomendaciones.

[ Ver actividad completa :fontawesome-solid-arrow-right: ](../actividades/modulo-07.md){ .md-button .md-button--primary }

## Preguntas orientadoras

1. ¿Qué parte de la serie es tendencia y qué parte es estacionalidad?
2. ¿Cómo cambiaría tu decisión si el pronóstico tiene un error del 20 %?
3. ¿Qué eventos futuros podrían romper el patrón histórico?

## Recursos para profundizar

- [Forecasting: Principles and Practice · Hyndman](https://otexts.com/fpp3/)
- [Statsmodels · Time Series Analysis](https://www.statsmodels.org/stable/tsa.html)
- [Prophet · Documentation](https://facebook.github.io/prophet/)

## Navegación del nivel

- [Programa del Nivel II](../programa/nivel-2.md)
- [Cronograma](../programa/cronograma.md)
- [Actividades del Nivel II](../actividades/index.md#nivel-ii-predictivo)
