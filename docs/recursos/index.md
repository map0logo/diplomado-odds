# Recursos

Material de apoyo para preparar el entorno, practicar y profundizar durante el diplomado.

## Checklist de inicio

- [ ] Cuenta de Google activa para acceder a **Google Colab**.
- [ ] Cuenta de GitHub para publicar notebooks, dashboards y el proyecto final.
- [ ] Navegador actualizado (Chrome, Firefox, Edge o Safari).
- [ ] Cuaderno o herramienta de notas para registrar decisiones y hallazgos.
- [ ] Disposición para practicar entre sesiones: la fluidez con Python se construye escribiendo código.

## Entorno de trabajo

=== "Google Colab (recomendado)"

    No requiere instalación. Abre [colab.research.google.com](https://colab.research.google.com/), crea un cuaderno y ejecuta:

    ```python
    import sys
    import pandas as pd
    import numpy as np
    import matplotlib.pyplot as plt
    import seaborn as sns

    print("Python", sys.version.split()[0])
    print("Pandas", pd.__version__)
    print("NumPy", np.__version__)
    ```

    Para instalar librerías adicionales:

    ```bash
    !pip install streamlit pulp scikit-learn statsmodels
    ```

=== "Entorno local"

    Requisitos: Python 3.11 o superior y `uv` o `pip`.

    ```bash
    python3 -m venv .venv
    source .venv/bin/activate
    pip install pandas numpy matplotlib seaborn scikit-learn statsmodels streamlit pulp jupyter
    ```

    Verifica la instalación:

    ```bash
    python -c "import pandas, numpy, sklearn, statsmodels, streamlit, pulp; print('OK')"
    jupyter lab
    ```

=== "Quarto (para presentaciones)"

    Las presentaciones del sitio se generan con Quarto y el tema `reveal-clean`.

    ```bash
    quarto --version
    cd slides
    quarto render
    ```

    Si necesitas instalar el tema en otro proyecto:

    ```bash
    quarto add grantmcdermott/quarto-revealjs-clean
    ```

## Librerías del diplomado

| Librería | Uso | Módulos |
| :--- | :--- | :--- |
| **pandas** | Carga, limpieza y transformación de datos | 2 – 12 |
| **numpy** | Cálculo numérico y generación de datos | 1 – 12 |
| **matplotlib** | Visualizaciones base | 4 – 12 |
| **seaborn** | Visualización estadística | 4 – 12 |
| **scikit-learn** | Modelado predictivo y clustering | 5, 6, 9 |
| **statsmodels** | Series de tiempo y estadística | 7 |
| **streamlit** | Dashboards interactivos | 8, 11 |
| **pulp** | Optimización lineal | 10 |
| **shap / lime** | Explicabilidad de modelos (opcional) | 6 |

## Datos para practicar

Las actividades incluyen código para generar datos sintéticos reproducibles. Si quieres explorar otros conjuntos:

| Fuente | Tipo de datos | Enlace |
| :--- | :--- | :--- |
| **Kaggle** | Ventas, clientes, marketing, finanzas | [kaggle.com/datasets](https://www.kaggle.com/datasets) |
| **UCI Machine Learning Repository** | Clasificación, regresión, series | [archive.ics.uci.edu](https://archive.ics.uci.edu/) |
| **OpenML** | Benchmarks de machine learning | [openml.org](https://www.openml.org/) |
| **Datos Abiertos Venezuela** | Datos públicos | [datosabiertos.gob.ve](https://datosabiertos.gob.ve/) |
| **World Bank Open Data** | Indicadores económicos y sociales | [data.worldbank.org](https://data.worldbank.org/) |

!!! warning "Datos sensibles"

    No publiques datos personales, confidenciales o propiedad de una organización sin autorización. Anonimiza, agrega o usa datos sintéticos cuando corresponda.

## Documentación y referencias

### Python y análisis de datos

- [Documentación de Python](https://docs.python.org/es/3/)
- [Pandas: guía del usuario](https://pandas.pydata.org/docs/user_guide/index.html)
- [NumPy: documentación](https://numpy.org/doc/stable/)
- [Matplotlib: galería](https://matplotlib.org/stable/gallery/index.html)
- [Seaborn: tutorial](https://seaborn.pydata.org/tutorial.html)

### Machine learning y series de tiempo

- [scikit-learn: guía del usuario](https://scikit-learn.org/stable/user_guide.html)
- [Statsmodels: series de tiempo](https://www.statsmodels.org/stable/tsa.html)
- [Interpretable Machine Learning (Molnar)](https://christophm.github.io/interpretable-ml-book/)
- [SHAP: documentación](https://shap.readthedocs.io/)

### Dashboards y optimización

- [Streamlit: documentación](https://docs.streamlit.io/)
- [PuLP: documentación](https://coin-or.github.io/pulp/)
- [Streamlit Community Cloud](https://streamlit.io/cloud)

### Comunicación y ética

- [Storytelling with Data](https://www.storytellingwithdata.com/)
- [Data Visualization Society](https://www.datavisualizationsociety.org/)
- [Fairness, Accountability and Transparency in ML](https://fairmlbook.org/)

## Plantillas y repositorios

- [Repositorio del diplomado](https://github.com/map0logo/diplomado-odds)
- [Presentaciones en el sitio](../presentaciones/index.md)
- [Actividades](../actividades/index.md)

## Soporte

Si tienes problemas con el entorno, comparte en el foro del aula:

1. El mensaje de error completo.
2. La versión de Python y de las librerías.
3. El código mínimo que reproduce el problema.
4. Lo que ya intentaste.

[ Escribir al equipo :fontawesome-solid-envelope: ](mailto:fpalm@ula.ve,anavelyz@gmail.com,vanesa.alex1997@gmail.com?subject=Soporte%20Diplomado%20ODD){ .md-button }
