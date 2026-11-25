# Actividad del Módulo 0 · Diagnóstico de madurez data-driven

**Nivel:** I · Fundamentos · **Semana:** 0 · **Duración estimada:** 3–4 horas · **Modalidad:** individual o equipos de hasta 3 personas

> **Versión para Moodle.** Esta guía acompaña la Tarea del módulo. La versión actualizada está en <https://map0logo.github.io/diplomado-odds/actividades/modulo-00/>. Si el enlace aún no está activo, usa este documento como fuente.

## Propósito de aprendizaje

Aplicar un marco de madurez para evaluar qué tan preparada está una organización para decidir con datos, identificar brechas y convertirlas en una hoja de ruta priorizada.

## Elige la organización

Cada participante elige **una** organización para realizar el diagnóstico. No es obligatorio usar el caso guía. Puedes elegir:

1. **Ferretería Los Andes (caso guía).** Úsala si no tienes acceso a una organización o si quieres comparar tu análisis con un caso común.
2. **Tu propia organización.** Ideal si trabajas en una organización con acceso a datos, personas y procesos. Pide autorización y anonimiza la información.
3. **Una organización que conozcas.** Puede ser un cliente, proveedor, emprendimiento o institución. Usa evidencia verificable.

### Criterios para elegir

- Tienes acceso razonable a evidencia: documentos, entrevistas, observación o datos agregados.
- El alcance es manejable: una unidad, área o proceso, no toda la organización.
- No necesitas datos personales ni confidenciales para el diagnóstico.
- Puedes describir la organización sin identificarla si es necesario.
- Si trabajas en equipo, pueden elegir una organización común o analizar organizaciones distintas y comparar.

### Ficha de elección

Incluye esta ficha al inicio de tu entrega:

| Campo | Tu respuesta |
| :--- | :--- |
| Organización (nombre o alias) | |
| Sector y tamaño | |
| Unidad, área o proceso analizado | |
| Relación con la organización | |
| Fuentes de evidencia | |
| Autorización o anonimización | |

## Caso guía · Ferretería Los Andes

**Ferretería Los Andes** es una cadena regional con 18 tiendas. La gerencia compró una herramienta de dashboards y contrató a un analista, pero las reuniones siguen dominadas por la intuición. Cada área mide ventas de forma distinta, no existe un dueño único de los datos y los reportes llegan tarde. El gerente general quiere saber si la empresa está realmente avanzando hacia una cultura data-driven o solo acumulando herramientas.

Si eliges este caso, tu tarea es diagnosticar la situación y proponer un plan de 90 días que priorice lo que realmente puede mover la aguja.

## Datos

No se requiere un dataset. Trabaja con evidencia organizacional de la organización elegida: documentos, entrevistas, observación o el caso guía. Si usas una organización real, anonimiza nombres y datos sensibles.

Usa la siguiente rúbrica de madurez con escala de **0 a 3**. Son los mismos seis ítems del taller de la Sesión 1:

| Dimensión | 0 · No existe | 1 · Aislado | 2 · Formal en algunas áreas | 3 · Sistemático |
| :--- | :--- | :--- | :--- | :--- |
| **Estrategia** — *Visión, patrocinio y prioridad* | No hay prioridad de datos | Iniciativas aisladas | Hoja de ruta y sponsor | Datos en la estrategia y el presupuesto |
| **Datos** — *Calidad, acceso y propiedad* | Hojas dispersas, sin dueño | Fuentes identificadas | Calidad monitoreada | Gobierno y linaje formal |
| **Tecnología** — *Herramientas, integración y automatización* | Excel y correo | Herramientas desconectadas | Ecosistema integrado | Plataforma escalable y segura |
| **Talento** — *Capacidades y cultura analítica* | Sin capacidades | Capacitación puntual | Roles y comunidades | Cultura de experimentación |
| **Gobernanza** — *Políticas, privacidad, accesos y sesgos* | Sin políticas | Políticas básicas | Privacidad y accesos gestionados | Auditoría y equidad |
| **Uso** — *Decisiones documentadas con evidencia* | Intuición | Reportes descriptivos | Decisiones con evidencia | Experimentación y prescripción |

> **Laboratorio de apoyo:** el cuaderno de laboratorios del Módulo 0 incluye un ejemplo de radar de madurez con estos mismos seis ítems. Puedes abrirlo en <https://colab.research.google.com/github/map0logo/diplomado-odds/blob/main/notebooks/modulo-00/modulo-00-laboratorios.ipynb>.

## Tareas

1. **Elige y describe la organización.** Completa la ficha de elección y explica en media página su tamaño, sector, modelo de negocio y el problema que intenta resolver con datos.
2. **Recolecta evidencia.** Entrevista a dos personas, revisa documentos o usa los hechos del caso guía. Registra citas, documentos y observaciones que sustenten cada puntaje.
3. **Puntúa las seis dimensiones.** Asigna un valor de **0 a 3** a Estrategia, Datos, Tecnología, Talento, Gobernanza y Uso. Escribe una justificación de 2–3 líneas por dimensión. Evita promedios sin evidencia.
4. **Construye un radar de madurez.** Usa matplotlib para visualizar los seis puntajes de 0 a 3. Añade el puntaje promedio y una meta a 90 días.
5. **Identifica brechas y quick wins.** Selecciona las tres brechas más críticas y tres acciones de impacto rápido. Ubícalas en una matriz impacto/esfuerzo.
6. **Diseña la hoja de ruta de 90 días.** Para cada acción define responsable, indicador, hito y riesgos. Prioriza dos o tres acciones, no diez.
7. **Prepara el pitch.** Cinco diapositivas: contexto de la organización, diagnóstico, brechas, hoja de ruta y llamado a la acción.

## Entregable

- Ficha de elección de la organización.
- Documento de diagnóstico de 2 páginas con evidencia y puntajes.
- Radar de madurez en PNG o PDF.
- Matriz impacto/esfuerzo y hoja de ruta de 90 días.
- Presentación de 5 diapositivas.

## Rúbrica

> La rúbrica de madurez (0–3) evalúa a la organización elegida; esta rúbrica (logro alto 4–3 / logro bajo 2–1) evalúa la calidad de tu entrega.

| Criterio y peso | Logro alto (4–3) | Logro bajo (2–1) |
| :--- | :--- | :--- |
| **Contexto, diagnóstico y evidencia** (25 %) | **Excelente:** La organización está bien contextualizada y los puntajes se sustentan con evidencia concreta. **Logrado:** Contexto y puntajes razonables con evidencia suficiente. | **En desarrollo:** Contexto débil o puntajes sin justificación. **Insuficiente:** Diagnóstico genérico o sin relación con la organización elegida. |
| **Priorización** (20 %) | **Excelente:** Brechas y quick wins priorizados con criterios explícitos. **Logrado:** Priorización clara con criterios básicos. | **En desarrollo:** Prioriza sin criterios o mezcla todo. **Insuficiente:** No distingue lo urgente de lo importante. |
| **Hoja de ruta** (25 %) | **Excelente:** Acciones concretas, responsables, indicadores y hitos realistas. **Logrado:** Plan viable con algunos vacíos de responsables o métricas. | **En desarrollo:** Plan general o poco realista. **Insuficiente:** No hay plan accionable. |
| **Comunicación** (20 %) | **Excelente:** Narrativa clara, visual y orientada a la decisión. **Logrado:** Presentación comprensible y ordenada. | **En desarrollo:** Exceso de texto o mensaje difuso. **Insuficiente:** No se entiende la propuesta. |
| **Ética y riesgos** (10 %) | **Excelente:** Identifica riesgos de privacidad, sesgo y gobernanza. **Logrado:** Menciona riesgos relevantes. | **En desarrollo:** Riesgos superficiales. **Insuficiente:** Ignora riesgos evidentes. |

## Preguntas de reflexión

1. ¿Cuál es la dimensión más débil de la organización elegida y por qué no se resuelve solo comprando tecnología?
2. ¿Qué evidencia usarías para convencer a un gerente escéptico de invertir en datos?
3. ¿Qué acción de 90 días podría fracasar por resistencia cultural y cómo la mitigarías?

## Cómo entregar en Moodle

Sube en la Tarea del módulo:

1. Ficha de elección de la organización.
2. PDF del diagnóstico de 2 páginas.
3. PNG o PDF del radar de madurez.
4. PDF o imagen de la matriz impacto/esfuerzo y la hoja de ruta.
5. PDF de las 5 diapositivas.

Antes de enviar, verifica que:

- [ ] La organización elegida está descrita y justificada.
- [ ] Cada puntaje tiene al menos una evidencia.
- [ ] La hoja de ruta tiene máximo tres acciones prioritarias.
- [ ] Cada acción incluye responsable, indicador y hito.
- [ ] El documento está anonimizado y no contiene datos sensibles.
- [ ] Se reconocen los límites del diagnóstico.

## Recursos de apoyo

- [DAMA International · Data Management Body of Knowledge](https://www.dama.org/)
- [McKinsey · Data transformation insights](https://www.mckinsey.com/capabilities/quantumblack/our-insights)
- [Data Ethics Canvas · ODI](https://www.theodi.org/article/the-data-ethics-canvas-2021/)

## Recomendaciones de entrega

- Incluye la ficha de elección de la organización.
- Verifica que cada puntaje tenga al menos una evidencia.
- Incluye una sección de conclusiones orientada a la decisión, no solo resultados técnicos.
- Declara las fuentes, supuestos y limitaciones de tu análisis.
- Si usaste asistentes de IA, indica para qué y verifica cada resultado.
- Anonimiza nombres, correos y datos sensibles.
