# practica_puntos_histogramas.py — Práctica guiada 4b-bis (Python)
# Completa los pasos marcados con TODO. Ejecuta desde la raíz del repositorio:
#   python scripts/practica_puntos_histogramas.py
#
# Requiere: pandas, numpy, matplotlib.
#
# Reglas del buen gráfico que debes aplicar:
#   - un punto por observación (día de una tienda), no promedios;
#   - jitter pequeño y reproducible para evitar superposición;
#   - título que diga qué se muestra y ejes con unidades;
#   - histogramas comparables: mismos límites y misma escala;
#   - bins elegidos con criterio y justificados con los conteos;
#   - gráficos guardados como archivo en figuras/.

from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # permite ejecutar sin pantalla

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.lines import Line2D

AZUL, ORO = "#205080", "#8a6d1f"
SALIDA = Path("figuras")
SALIDA.mkdir(exist_ok=True)


def guardar(fig, nombre):
    """Guarda la figura como PNG y libera la memoria."""
    fig.tight_layout()
    fig.savefig(SALIDA / f"{nombre}.png", dpi=150, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def main():
    # ------------------------------------------------------------------
    # TODO 1: carga data/ventas_express.csv en `ventas`
    #         Imprime shape, dtypes y las primeras filas.
    #         Pista: pd.read_csv("data/ventas_express.csv")
    # ------------------------------------------------------------------
    ventas = pd.read_csv("data/ventas_express.csv", parse_dates=["fecha"])

    print("FORMA DEL DATAFRAME")
    print(ventas.shape)
    print("\nTIPOS DE DATOS")
    print(ventas.dtypes)
    print("\nPRIMERAS FILAS")
    print(ventas.head())

    # ------------------------------------------------------------------
    # TODO 2: tablas resumen por tienda y por tipo_dia
    #         Columnas: count, mean, median, std, min, max.
    #         Verifica: 120 registros; 30 por tienda; 80 laborables + 40 de fin de semana.
    #         Pista: ventas.groupby("tienda")["ventas"].agg([...])
    # ------------------------------------------------------------------
    medidas = ["count", "mean", "median", "std", "min", "max"]

    resumen_tienda = (
        ventas.groupby("tienda")["ventas"]
        .agg(medidas)
        .sort_values("median", ascending=False)
    )

    resumen_tipo = (
        ventas.groupby("tipo_dia")["ventas"]
        .agg(medidas)
        .reindex(["Laborable", "Fin de semana"])
    )

    conteos_tienda = ventas.groupby("tienda").size()
    conteos_tipo = ventas["tipo_dia"].value_counts()
    total_faltantes = int(ventas.isna().sum().sum())

    assert len(ventas) == 120
    assert ventas["tienda"].nunique() == 4
    assert conteos_tienda.eq(30).all()
    assert conteos_tipo.get("Laborable") == 80
    assert conteos_tipo.get("Fin de semana") == 40
    assert total_faltantes == 0

    print("\nVERIFICACIÓN")
    print(f"Registros totales: {len(ventas)}")
    print(f"Tiendas: {ventas['tienda'].nunique()}")
    print(f"Días por tienda:\n{conteos_tienda.to_string()}")
    print(f"\nRegistros por tipo de día:\n{conteos_tipo.to_string()}")
    print(f"Valores faltantes: {total_faltantes}")

    print("\nRESUMEN POR TIENDA")
    print(resumen_tienda.round(1).to_string())
    print("\nRESUMEN POR TIPO DE DÍA")
    print(resumen_tipo.round(1).to_string())

    # ------------------------------------------------------------------
    # TODO 3: gráfico de puntos por tienda
    #         - Ordena las tiendas por mediana descendente.
    #         - Un punto por observación: ax.scatter(x + jitter, ventas)
    #         - Jitter reproducible: rng = np.random.default_rng(7)
    #           jitter = rng.uniform(-0.16, 0.16, size=len(ventas))
    #         - Marca la mediana de cada tienda con un segmento dorado (ax.hlines).
    #         - Título, xlabel "Tienda", ylabel "Ventas diarias (USD)", ylim (0, 4000).
    #         - Leyenda con la mediana; guardar "puntos_ventas_tienda".
    # ------------------------------------------------------------------
    orden = resumen_tienda.sort_values("median", ascending=False).index.tolist()
    posiciones = {tienda: i for i, tienda in enumerate(orden)}
    x = ventas["tienda"].map(posiciones).to_numpy(dtype=float)

    rng = np.random.default_rng(7)
    jitter = rng.uniform(-0.16, 0.16, size=len(ventas))

    fig, ax = plt.subplots(figsize=(9, 5))
    ax.scatter(
        x + jitter,
        ventas["ventas"],
        alpha=0.65,
        color=AZUL,
        s=30,
        edgecolors="none",
    )

    for i, tienda in enumerate(orden):
        mediana_tienda = resumen_tienda.loc[tienda, "median"]
        ax.hlines(mediana_tienda, i - 0.28, i + 0.28, color=ORO, linewidth=2.5)

    ax.set_xticks(range(len(orden)), orden)
    ax.set_title("Ventas diarias del piloto Express por tienda")
    ax.set_xlabel("Tienda")
    ax.set_ylabel("Ventas diarias (USD)")
    ax.set_ylim(0, 4000)
    ax.grid(axis="y", alpha=0.25)
    ax.set_axisbelow(True)
    ax.legend(
        handles=[Line2D([0], [0], color=ORO, linewidth=2.5, label="Mediana")]
    )

    guardar(fig, "puntos_ventas_tienda")

    # ------------------------------------------------------------------
    # TODO 4: los mismos puntos, coloreados por tipo_dia
    #         - Un color por tipo de día (AZUL laborable, ORO fin de semana).
    #         - Leyenda con el título "Tipo de día"; mismo orden de tiendas y mismo jitter.
    #         - Guardar "puntos_ventas_tipo_dia".
    # ------------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(9, 5))

    for tipo, color in [("Laborable", AZUL), ("Fin de semana", ORO)]:
        mascara = ventas["tipo_dia"].eq(tipo).to_numpy()
        ax.scatter(
            x[mascara] + jitter[mascara],
            ventas.loc[mascara, "ventas"],
            alpha=0.65,
            color=color,
            s=30,
            edgecolors="none",
            label=tipo,
        )

    ax.set_xticks(range(len(orden)), orden)
    ax.set_title("Ventas diarias por tienda y tipo de día")
    ax.set_xlabel("Tienda")
    ax.set_ylabel("Ventas diarias (USD)")
    ax.set_ylim(0, 4000)
    ax.grid(axis="y", alpha=0.25)
    ax.set_axisbelow(True)
    ax.legend(title="Tipo de día")

    guardar(fig, "puntos_ventas_tipo_dia")

    # ------------------------------------------------------------------
    # TODO 5: histogramas de 10 y 40 intervalos
    #         - Mismos límites en los dos: range=(ventas.min(), ventas.max()).
    #         - Título, xlabel "Ventas diarias (USD)", ylabel "Días", xlim (0, 4000).
    #         - Guardar "hist_bins10" y "hist_bins40".
    # ------------------------------------------------------------------
    limites = (float(ventas["ventas"].min()), float(ventas["ventas"].max()))

    for numero_bins, nombre_archivo in [(10, "hist_bins10"), (40, "hist_bins40")]:
        fig, ax = plt.subplots(figsize=(8, 4.5))
        ax.hist(
            ventas["ventas"],
            bins=numero_bins,
            range=limites,
            color=AZUL,
            edgecolor="white",
            alpha=0.85,
        )
        ax.set_title(f"Distribución de ventas diarias ({numero_bins} intervalos)")
        ax.set_xlabel("Ventas diarias (USD)")
        ax.set_ylabel("Días")
        ax.set_xlim(0, 4000)
        ax.set_ylim(bottom=0)
        ax.grid(axis="y", alpha=0.25)
        ax.set_axisbelow(True)
        guardar(fig, nombre_archivo)

    # ------------------------------------------------------------------
    # TODO 6: histograma elegido (20 intervalos) con media y mediana
    #         - ax.axvline para la media (línea sólida) y la mediana (discontinua).
    #         - Leyenda con los valores redondeados.
    #         - Guardar "hist_bins20".
    # ------------------------------------------------------------------
    media = ventas["ventas"].mean()
    mediana = ventas["ventas"].median()

    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.hist(
        ventas["ventas"],
        bins=20,
        range=limites,
        color=AZUL,
        edgecolor="white",
        alpha=0.85,
    )
    ax.axvline(media, color=ORO, linestyle="-", linewidth=2, label=f"Media: {media:.1f} USD")
    ax.axvline(mediana, color="black", linestyle="--", linewidth=2, label=f"Mediana: {mediana:.1f} USD")
    ax.set_title("Distribución de ventas diarias (20 intervalos)")
    ax.set_xlabel("Ventas diarias (USD)")
    ax.set_ylabel("Días")
    ax.set_xlim(0, 4000)
    ax.set_ylim(bottom=0)
    ax.grid(axis="y", alpha=0.25)
    ax.set_axisbelow(True)
    ax.legend()

    guardar(fig, "hist_bins20")

    # ------------------------------------------------------------------
    # TODO 7: histograma por tipo de día (dos paneles)
    #         - fig, axes = plt.subplots(1, 2, sharex=True, sharey=True)
    #         - Mismos bins (20) y el mismo range en los dos paneles.
    #         - Una línea vertical con la mediana de cada grupo.
    #         - Guardar "hist_por_tipo_dia".
    # ------------------------------------------------------------------
    fig, axes = plt.subplots(1, 2, sharex=True, sharey=True, figsize=(12, 4.5))

    for ax, tipo, color in zip(axes, ["Laborable", "Fin de semana"], [AZUL, ORO]):
        datos_grupo = ventas.loc[ventas["tipo_dia"].eq(tipo), "ventas"]
        mediana_grupo = datos_grupo.median()
        ax.hist(
            datos_grupo,
            bins=20,
            range=limites,
            color=color,
            edgecolor="white",
            alpha=0.85,
        )
        ax.axvline(
            mediana_grupo,
            color="black",
            linestyle="--",
            linewidth=2,
            label=f"Mediana: {mediana_grupo:.1f} USD",
        )
        ax.set_title(tipo)
        ax.set_xlabel("Ventas diarias (USD)")
        ax.set_xlim(0, 4000)
        ax.set_ylim(bottom=0)
        ax.grid(axis="y", alpha=0.25)
        ax.set_axisbelow(True)
        ax.legend()

    axes[0].set_ylabel("Días")
    fig.suptitle("Distribución de ventas diarias por tipo de día", y=1.02)
    guardar(fig, "hist_por_tipo_dia")

    # ------------------------------------------------------------------
    # TODO 8: verificación final
    #         - Imprime los conteos por bin para 10, 20 y 40
    #           (np.histogram con el mismo range).
    #         - Imprime los 3 valores más bajos y los 3 más altos con su fecha.
    #         - Confirma que hay 6 gráficos en figuras/.
    # ------------------------------------------------------------------
    print("\nCONTEOS POR BIN")
    for numero_bins in (10, 20, 40):
        conteos, bordes = np.histogram(ventas["ventas"], bins=numero_bins, range=limites)
        print(f"{numero_bins} bins (suma={conteos.sum()}): {conteos.tolist()}")

    columnas_extremos = ["fecha", "dia_semana", "tienda", "tipo_dia", "ventas", "clientes"]
    mas_bajos = ventas.nsmallest(3, "ventas")[columnas_extremos]
    mas_altos = ventas.nlargest(3, "ventas")[columnas_extremos]
    laborable_mas_alto = (
        ventas.loc[ventas["tipo_dia"].eq("Laborable")]
        .nlargest(1, "ventas")[columnas_extremos]
    )

    print("\n3 VALORES MÁS BAJOS")
    print(mas_bajos.to_string(index=False))
    print("\n3 VALORES MÁS ALTOS")
    print(mas_altos.to_string(index=False))
    print("\nLABORABLE MÁS ALTO")
    print(laborable_mas_alto.to_string(index=False))

    figuras_esperadas = [
        "puntos_ventas_tienda.png",
        "puntos_ventas_tipo_dia.png",
        "hist_bins10.png",
        "hist_bins20.png",
        "hist_bins40.png",
        "hist_por_tipo_dia.png",
    ]
    figuras_existentes = sorted(ruta.name for ruta in SALIDA.glob("*.png"))

    assert all((SALIDA / nombre).is_file() for nombre in figuras_esperadas)
    print(f"\nConfirmación: se generaron los {len(figuras_esperadas)} gráficos esperados.")
    print("\n".join(figuras_existentes))
    print(f"\nListo: revisa los gráficos en {SALIDA}/")


if __name__ == "__main__":
    main()
