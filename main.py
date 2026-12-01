import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from simulacion import N, VARIANZA, simular, saturacion
from estadistica import media_ic, validar_mc, wilson

RESULTADOS = Path(__file__).resolve().parent / "resultados"
SEMILLA = 2026


def guardar_csv(nombre, columnas, filas):
    with (RESULTADOS / nombre).open("w", newline="", encoding="utf-8") as archivo:
        tabla = csv.writer(archivo)
        tabla.writerow(columnas.split())
        tabla.writerows(filas)


def figuras(t, base, tasas, validacion):
    fig, ax = plt.subplots(figsize=(7.5, 2.8), layout="constrained")
    for i in range(5):
        ax.plot(t, tasas[:, i], lw=0.65, alpha=0.85, label=f"Serie {i+1}")
    ax.plot(t, base, "k--", lw=1.8, label="Base")
    ax.set(xlabel="Tiempo desde la apertura (s)", ylabel="Tasa (peticiones/s)", xlim=(0, 600))
    ax.legend(ncol=3, fontsize=8)
    fig.savefig(RESULTADOS / "trayectorias.png", dpi=220)
    plt.close(fig)

    n, _, _, _, error, radio = validacion.T
    fig, ax = plt.subplots(figsize=(7.5, 2.9), layout="constrained")
    ax.loglog(n, error, "o-", label="Error absoluto")
    ax.loglog(n, radio, "s-", label="Semiamplitud de Wilson")
    ax.loglog(n, 1 / np.sqrt(n), "k--", label=r"Referencia $1/\sqrt{N}$")
    ax.set(xlabel="Número de muestras", ylabel="Magnitud (probabilidad)")
    ax.grid(which="major", alpha=0.25)
    ax.legend(fontsize=8)
    fig.savefig(RESULTADOS / "validacion_monte_carlo.png", dpi=220)
    plt.close(fig)


def main():
    RESULTADOS.mkdir(exist_ok=True)
    rng = np.random.default_rng(SEMILLA)
    exacta, validacion = validar_mc(rng)
    guardar_csv("validacion.csv", "N p inferior superior error semiamplitud", validacion)
    print("Probabilidad exacta:", exacta)
    print("N, estimación, IC, error y semiamplitud:\n", validacion)
    for columna in (4, 5):
        print("Pendiente log-log:", np.polyfit(np.log(validacion[:, 0]), np.log(validacion[:, columna]), 1)[0])
    t, base, tasas, varianzas = simular(rng)
    print("Varianza teórica:", VARIANZA, "Orden del error relativo:", np.sqrt(2/N))
    for segundo, var in zip((300, 600), varianzas):
        print(segundo, "s: varianza", var, "error relativo", abs(var / VARIANZA - 1))
    figuras(t, base, tasas, validacion)
    filas = []
    anteriores = None
    for c in range(2, 8):
        evento, tiempo, exceso = saturacion(tasas, c)
        if anteriores is not None:
            assert all(np.all(a <= b) for a, b in zip((evento, tiempo, exceso), anteriores))
        anteriores = evento, tiempo, exceso
        probabilidad = wilson(evento.sum(), N)
        filas.append((c, *probabilidad, *media_ic(tiempo), *media_ic(exceso)))
    guardar_csv("metricas.csv", "c p p_inf p_sup segundos s_inf s_sup peticiones exc_inf exc_sup", filas)
    candidatas = [fila[0] for fila in filas if fila[3] < 0.05]
    print("Réplicas recomendadas:", min(candidatas) if candidatas else "ninguna evaluada")
    print("Réplicas según el pico base:", int(np.ceil(base.max() / 8)))


if __name__ == "__main__":
    main()
