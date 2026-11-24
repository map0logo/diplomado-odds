# Cuadernos y scripts del diplomado

Esta carpeta contiene los laboratorios de Python que acompañan las presentaciones.

## Módulo 0

| Archivo | Uso |
| :--- | :--- |
| [`modulo-00/modulo-00-laboratorios.ipynb`](modulo-00/modulo-00-laboratorios.ipynb) | Cuaderno completo para Google Colab |
| [`modulo-00/modulo-00-laboratorios.py`](modulo-00/modulo-00-laboratorios.py) | Script equivalente para ejecutar en local |
| [`modulo-00/datos/`](modulo-00/datos/) | CSV de ejemplo generados por los laboratorios |
| [`modulo-00/figuras/`](modulo-00/figuras/) | Gráficas de ejemplo generadas por el script |

## Abrir en Google Colab

1. Entra a [colab.research.google.com](https://colab.research.google.com/).
2. Selecciona **Archivo → Abrir cuaderno → GitHub**.
3. Pega la URL del repositorio o busca `map0logo/diplomado-odds`.
4. Abre `notebooks/modulo-00/modulo-00-laboratorios.ipynb`.

También puedes usar el botón **Open in Colab** del propio cuaderno una vez que el repositorio esté publicado.

## Ejecutar el script en local

```bash
cd notebooks/modulo-00
python3 -m venv .venv
source .venv/bin/activate
pip install pandas numpy matplotlib scipy
python modulo-00-laboratorios.py
```

El script crea las carpetas `datos/` y `figuras/` si no existen.

## Datos

Los datos de los laboratorios son **simulados** y se generan con semillas fijas. No requieren descargas ni conexión a una base de datos. En `modulo-00/datos/` hay una copia CSV de cada tabla para inspección o para usar en una hoja de cálculo.

Para practicar con datos reales, consulta la sección **¿Dónde conseguir datos reales?** del cuaderno. Allí encontrarás fuentes como Kaggle, UCI, OpenML, Banco Mundial y Our World in Data.

> No publiques datos personales, confidenciales o propiedad de una organización sin autorización. Anonimiza o usa datos sintéticos cuando corresponda.
