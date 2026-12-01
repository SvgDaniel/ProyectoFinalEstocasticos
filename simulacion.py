import numpy as np

THETA = 1 / 60
SIGMA = 0.04
DT = 0.1
DURACION = 600
N = 1000
VARIANZA = SIGMA**2 / (2 * THETA)


def simular(rng):
    tiempos = np.arange(round(DURACION / DT) + 1) * DT
    base = 8 + 17 * np.exp(-((tiempos - 180) / 120)**2)
    x = np.empty((len(tiempos), N))
    x[0] = rng.normal(0, np.sqrt(VARIANZA), N)
    for k in range(len(tiempos) - 1):
        incremento = np.sqrt(DT) * rng.standard_normal(N)
        x[k + 1] = x[k] - THETA * x[k] * DT + SIGMA * incremento
    tasas = base[:, None] * np.exp(x)
    assert tasas.shape == (6001, 1000) and np.all(tasas > 0)
    assert tiempos[base.argmax()] == 180 and base.max() == 25
    varianzas = []
    for segundo in (300, 600):
        indice = round(segundo / DT)
        assert tiempos[indice] == segundo
        varianzas.append(x[indice].var(ddof=1))
    return tiempos, base, tasas, varianzas


def saturacion(tasas, replicas):
    exceso = tasas - 8 * replicas
    evento = (exceso > 0).any(axis=0)
    # Rectángulos izquierdos: el último nodo solo participa en el evento.
    tiempo = (exceso[:-1] > 0).sum(axis=0) * DT
    peticiones = np.maximum(exceso[:-1], 0).sum(axis=0) * DT
    assert np.all((0 <= tiempo) & (tiempo <= DURACION))
    assert np.all(peticiones >= 0)
    return evento, tiempo, peticiones
