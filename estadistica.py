from statistics import NormalDist

import numpy as np

from simulacion import VARIANZA

Z = 1.96


def wilson(aciertos, n):
    p = aciertos / n
    denominador = 1 + Z**2 / n
    centro = (p + Z**2 / (2 * n)) / denominador
    margen = Z * np.sqrt(p * (1 - p) / n + Z**2 / (4 * n**2)) / denominador
    inferior = 0 if aciertos == 0 else centro - margen
    superior = 1 if aciertos == n else centro + margen
    assert 0 <= inferior < superior <= 1
    return p, inferior, superior


def media_ic(datos):
    media = datos.mean()
    margen = Z * datos.std(ddof=1) / np.sqrt(len(datos))
    return media, media - margen, media + margen


def validar_mc(rng):
    desviacion = np.sqrt(VARIANZA)
    exacta = 1 - NormalDist(0, desviacion).cdf(0.2)
    terminales = rng.normal(0, desviacion, 100_000)
    filas = []
    for n in (10, 100, 1000, 10_000, 100_000):
        p, li, ls = wilson(np.count_nonzero(terminales[:n] > 0.2), n)
        filas.append((n, p, li, ls, abs(p - exacta), (ls - li) / 2))
    return exacta, np.array(filas)
