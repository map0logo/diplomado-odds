# Datos de los laboratorios del Módulo 0

Todos los archivos son **datos simulados** generados por `modulo-00-laboratorios.py` con semillas fijas. No contienen información real de personas u organizaciones.

| Archivo | Filas | Columnas | Uso |
| :--- | ---: | :--- | :--- |
| `ventas_checkout.csv` | 244 | `fecha`, `canal`, `ventas` | Sesión 1: caso del checkout |
| `ventas_calidad.csv` | 6 | `id_venta`, `cliente`, `fecha`, `monto` | Sesión 2: calidad e integración |
| `clientes_calidad.csv` | 4 | `cliente`, `ciudad` | Sesión 2: normalización e integración |
| `ventas_regiones.csv` | 36 | `mes`, `region`, `dias_sin_stock`, `ventas` | Sesión 2: cuatro tipos de análisis |
| `madurez_ejemplo.csv` | 6 | `dimension`, `actual`, `meta_90_dias` | Sesión 2: radar de madurez |

## Cómo se generan

```bash
cd notebooks/modulo-00
python modulo-00-laboratorios.py
```

El script usa `numpy.random.default_rng(7)` para el caso del checkout y `default_rng(11)` para las ventas por región. Las semillas hacen que los resultados sean reproducibles.

## Cómo usarlos en Google Colab

El cuaderno `modulo-00-laboratorios.ipynb` genera los datos directamente; no necesitas subir estos CSV. Si quieres usar los archivos:

```python
import pandas as pd

ventas = pd.read_csv("datos/ventas_checkout.csv", parse_dates=["fecha"])
ventas.head()
```

En Colab, sube la carpeta `datos/` o usa el panel de archivos para arrastrarla.

## Datos reales para practicar

| Fuente | Enlace |
| :--- | :--- |
| Kaggle | <https://www.kaggle.com/datasets> |
| UCI Machine Learning Repository | <https://archive.ics.uci.edu/> |
| OpenML | <https://www.openml.org/> |
| Banco Mundial | <https://data.worldbank.org/> |
| Our World in Data | <https://ourworldindata.org/> |
| Datos Abiertos Venezuela | <https://datosabiertos.gob.ve/> |
| Seaborn data | <https://github.com/mwaskom/seaborn-data> |

Si reemplazas los datos simulados por reales, conserva los nombres de columnas o adapta el código. Documenta siempre la fuente, la fecha de extracción y los supuestos.

## Privacidad

No publiques datos personales, confidenciales o propiedad de una organización sin autorización. Para los ejercicios, anonimiza nombres, correos, identificadores y cualquier dato sensible.
