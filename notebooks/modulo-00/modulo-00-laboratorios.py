#!/usr/bin/env python3
"""Laboratorios de Python del Módulo 0.

Uso local:
    python3 modulo-00-laboratorios.py

En Google Colab:
    1. Sube este archivo o copia su contenido en una celda.
    2. Ejecuta todo el archivo.
    3. Los CSV y las figuras se guardan en las carpetas datos/ y figuras/.

Los datos son simulados y se generan con semillas fijas: no requieren
descargas ni conexión a bases de datos.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats
from scipy.optimize import linprog

BASE_DIR = Path(__file__).resolve().parent if "__file__" in globals() else Path.cwd()
DATA_DIR = BASE_DIR / "datos"
FIG_DIR = BASE_DIR / "figuras"


def preparar_directorios() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    FIG_DIR.mkdir(parents=True, exist_ok=True)


def separador(titulo: str) -> None:
    print("\n" + "=" * 80)
    print(titulo)
    print("=" * 80)


# ---------------------------------------------------------------------------
# Sesión 1 · Del dato a la decisión: el caso del checkout
# ---------------------------------------------------------------------------
def sesion_1_checkout() -> pd.DataFrame:
    separador("SESIÓN 1 · PASO 1: DATO")

    rng = np.random.default_rng(7)
    dias = pd.date_range("2026-03-01", "2026-06-30", freq="D")
    fecha_cambio = pd.Timestamp("2026-05-01")

    def ventas(base: float, caida: float = 1.0) -> np.ndarray:
        ruido = rng.normal(1, 0.08, len(dias))
        factor = np.where(dias >= fecha_cambio, caida, 1.0)
        return base * ruido * factor

    df = pd.DataFrame(
        {
            "fecha": dias,
            "web": ventas(5000, caida=0.88),
            "tienda": ventas(7000),
        }
    ).melt(id_vars="fecha", var_name="canal", value_name="ventas")

    print(df.head())
    df.to_csv(DATA_DIR / "ventas_checkout.csv", index=False)
    print(f"\nGuardado: {DATA_DIR / 'ventas_checkout.csv'}")

    separador("SESIÓN 1 · PASO 2: INFORMACIÓN")
    mensual = (
        df.assign(mes=df["fecha"].dt.to_period("M"))
        .pivot_table(index="mes", columns="canal", values="ventas", aggfunc="mean")
    )
    variacion = (mensual.pct_change() * 100).round(1)
    print("Promedio diario por mes:")
    print(mensual.round(0))
    print("\nVariación porcentual mensual:")
    print(variacion)

    separador("SESIÓN 1 · PASO 3: CONOCIMIENTO")
    web = df[df["canal"] == "web"].set_index("fecha")["ventas"]
    ax = web.plot(figsize=(9, 3.5), title="Ventas diarias del canal web")
    ax.axvline(fecha_cambio, color="red", linestyle="--", label="Cambio de checkout")
    ax.legend()
    ax.set_ylabel("Ventas")
    plt.tight_layout()
    salida_figura = FIG_DIR / "checkout_web.png"
    plt.savefig(salida_figura, dpi=150, bbox_inches="tight")
    plt.close()
    print(f"Gráfica guardada: {salida_figura}")

    separador("SESIÓN 1 · PASO 4: DECISIÓN")
    antes = web.loc[:"2026-04-30"]
    despues = web.loc["2026-05-01":]
    t, p = stats.ttest_ind(antes, despues, equal_var=False)
    caida_pct = (despues.mean() / antes.mean() - 1) * 100
    print(f"Antes:   {antes.mean():,.0f} ventas/día")
    print(f"Después: {despues.mean():,.0f} ventas/día")
    print(f"Cambio:  {caida_pct:+.1f}%")
    print(f"t = {t:.2f}, p = {p:.4f}")
    if p < 0.05:
        print("Conclusión: la diferencia es estadísticamente significativa.")
    else:
        print("Conclusión: no hay evidencia suficiente de una diferencia.")
    print("Recuerda: significancia estadística no equivale a causalidad.")
    return df


# ---------------------------------------------------------------------------
# Sesión 2 · Laboratorio 1: calidad e integración
# ---------------------------------------------------------------------------
def sesion_2_calidad() -> tuple[pd.DataFrame, pd.DataFrame]:
    separador("SESIÓN 2 · LAB 1: CALIDAD E INTEGRACIÓN")

    ventas = pd.DataFrame(
        {
            "id_venta": [1, 2, 2, 3, 4, 5],
            "cliente": ["C01", "C02", "C02", "C03", "C09", "C04"],
            "fecha": [
                "2026-05-03",
                "2026-05-04",
                "2026-05-04",
                "2026-05-06",
                "2026-05-07",
                None,
            ],
            "monto": [120.0, 85.5, 85.5, None, 40.0, 300.0],
        }
    )
    clientes = pd.DataFrame(
        {
            "cliente": ["C01", "C02", "C03", "C04"],
            "ciudad": ["Mérida", "merida ", "MÉRIDA", "Caracas"],
        }
    )

    def reporte_calidad(df: pd.DataFrame) -> pd.Series:
        return pd.Series(
            {
                "filas": len(df),
                "duplicados": int(df.duplicated().sum()),
                "nulos": int(df.isna().sum().sum()),
            }
        )

    print("Ventas originales:")
    print(ventas)
    print("\nReporte de calidad:")
    print(reporte_calidad(ventas))
    print("\nClientes originales:")
    print(clientes)

    ventas_limpias = ventas.drop_duplicates().copy()
    ventas_limpias["fecha"] = pd.to_datetime(ventas_limpias["fecha"])

    clientes_limpios = clientes.copy()
    clientes_limpios["ciudad"] = (
        clientes_limpios["ciudad"]
        .str.normalize("NFKD")
        .str.encode("ascii", "ignore")
        .str.decode("ascii")
        .str.strip()
        .str.title()
    )

    print("\nClientes normalizados:")
    print(clientes_limpios)

    unido = ventas_limpias.merge(clientes_limpios, on="cliente", how="left", indicator=True)
    huerfanos = unido[unido["_merge"] == "left_only"]
    print("\nResultado de la integración:")
    print(unido)
    print("\nVentas sin cliente en la tabla de clientes:")
    print(huerfanos)
    print("\nLa venta huérfana no es un error de código: es un problema de gobierno del dato.")

    ventas.to_csv(DATA_DIR / "ventas_calidad.csv", index=False)
    clientes.to_csv(DATA_DIR / "clientes_calidad.csv", index=False)
    print(f"\nGuardados: {DATA_DIR / 'ventas_calidad.csv'} y {DATA_DIR / 'clientes_calidad.csv'}")
    return ventas_limpias, clientes_limpios


# ---------------------------------------------------------------------------
# Sesión 2 · Laboratorio 2: los cuatro tipos de análisis
# ---------------------------------------------------------------------------
def sesion_2_tipos_analisis() -> pd.DataFrame:
    separador("SESIÓN 2 · LAB 2: LOS CUATRO TIPOS DE ANÁLISIS")

    rng = np.random.default_rng(11)
    base = {"Andes": 100, "Centro": 150, "Oriente": 80}

    v = pd.DataFrame(
        {
            "mes": np.tile(np.arange(1, 13), 3),
            "region": np.repeat(list(base), 12),
        }
    )
    v["dias_sin_stock"] = np.where(
        (v["region"] == "Oriente") & (v["mes"] >= 8),
        rng.integers(6, 11, len(v)),
        rng.integers(0, 3, len(v)),
    )
    v["ventas"] = [
        base[region] * (1 + 0.03 * mes) * rng.normal(1, 0.05) * (1 - 0.03 * dias)
        for region, mes, dias in zip(v["region"], v["mes"], v["dias_sin_stock"])
    ]

    print("Datos simulados de ventas mensuales por región:")
    print(v.head(10))
    v.to_csv(DATA_DIR / "ventas_regiones.csv", index=False)

    separador("DESCRIPTIVO · ¿QUÉ PASÓ?")
    print(v.groupby("region")["ventas"].sum().round(0))

    separador("DIAGNÓSTICO · ¿POR QUÉ PASÓ?")
    correlacion = v[["ventas", "dias_sin_stock"]].corr().round(2)
    print(correlacion)
    print("\nLa correlación es una hipótesis, no una prueba de causalidad.")

    separador("PREDICTIVO · ¿QUÉ PODRÍA PASAR?")
    total = v.groupby("mes")["ventas"].sum()
    pendiente, intercepto = np.polyfit(total.index, total.values, 1)
    meses_futuros = np.array([13, 14, 15])
    pronostico = (pendiente * meses_futuros + intercepto).round(0)
    print(f"Tendencia mensual: {pendiente:,.0f} unidades")
    print("Pronóstico para los meses 13, 14 y 15:")
    print(pronostico)
    print("Supuesto: la tendencia histórica se mantiene.")

    separador("PRESCRIPTIVO · ¿QUÉ DEBERÍAMOS HACER?")
    res = linprog(
        c=[-40, -30],
        A_ub=[[2, 1], [1, 2]],
        b_ub=[100, 80],
        bounds=[(0, None), (0, None)],
        method="highs",
    )
    print(f"Estado: {res.message}")
    print(f"Producto A: {res.x[0]:.1f} unidades")
    print(f"Producto B: {res.x[1]:.1f} unidades")
    print(f"Margen total: {-res.fun:,.0f}")
    print("Supuestos a validar: demanda, calidad, plazos y capacidad real.")
    print("\nGuardado:", DATA_DIR / "ventas_regiones.csv")
    return v


# ---------------------------------------------------------------------------
# Sesión 2 · Laboratorio 3: radar de madurez
# ---------------------------------------------------------------------------
def sesion_2_radar() -> pd.DataFrame:
    separador("SESIÓN 2 · LAB 3: RADAR DE MADUREZ")

    dims = ["Estrategia", "Datos", "Tecnología", "Talento", "Gobernanza", "Uso"]
    actual = [2, 1, 2, 1, 0, 1]
    meta = [3, 2, 2, 2, 1, 2]

    madurez = pd.DataFrame({"dimension": dims, "actual": actual, "meta_90_dias": meta})
    print(madurez)
    madurez.to_csv(DATA_DIR / "madurez_ejemplo.csv", index=False)

    ang = np.linspace(0, 2 * np.pi, len(dims), endpoint=False).tolist()
    ang += ang[:1]

    fig, ax = plt.subplots(subplot_kw={"polar": True}, figsize=(6, 6))
    ax.set_theta_offset(np.pi / 2)
    ax.set_theta_direction(-1)
    for datos, nombre in [(actual, "Hoy"), (meta, "Meta a 90 días")]:
        vals = datos + datos[:1]
        ax.plot(ang, vals, label=nombre)
        ax.fill(ang, vals, alpha=0.2)
    ax.set_xticks(ang[:-1])
    ax.set_xticklabels(dims)
    ax.tick_params(pad=18)
    ax.set_ylim(0, 3)
    ax.set_yticks([0, 1, 2, 3])
    ax.legend(loc="lower center", bbox_to_anchor=(0.5, -0.22), ncol=2, frameon=False)
    plt.tight_layout()
    salida_figura = FIG_DIR / "radar_madurez.png"
    plt.savefig(salida_figura, dpi=150, bbox_inches="tight")
    plt.close()
    print(f"\nGráfica guardada: {salida_figura}")
    print(f"Guardado: {DATA_DIR / 'madurez_ejemplo.csv'}")
    return madurez


def main() -> int:
    preparar_directorios()
    print("Laboratorios del Módulo 0 · Diplomado ODD")
    print(f"Directorio de trabajo: {BASE_DIR}")
    sesion_1_checkout()
    sesion_2_calidad()
    sesion_2_tipos_analisis()
    sesion_2_radar()
    separador("FIN")
    print("Revisa las carpetas datos/ y figuras/.")
    print("Pregunta de cierre: ¿qué decisión podría cambiar cada resultado?")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
