# Simulación de la carga de un servidor web

Proyecto de Procesos Estocásticos de Daniel Sebastián Vargas Gutiérrez. Se busca la menor capacidad que mantenga por debajo del 5 % el límite superior del riesgo de saturación durante los primeros diez minutos de matrículas.

## Ejecución

Desde esta carpeta, con Python 3 y pip instalados, ejecutar en una terminal:

```sh
python -m pip install -r requirements.txt
python main.py
```

Se verificó con Python 3.12, NumPy 2.5.5 y Matplotlib 3.11.2. El cálculo de la normal usa la biblioteca estándar de Python. El programa imprime las varianzas, el contraste con la probabilidad exacta y la decisión. En `resultados/` escribe dos figuras PNG, las métricas con intervalos en `metricas.csv` y los cinco prefijos en `validacion.csv`. Las probabilidades de los CSV están en escala de 0 a 1.

## Recorrido del proyecto

- `simulacion.py` contiene los parámetros, la evolución temporal y las tres mediciones por trayectoria.
- `estadistica.py` calcula los intervalos y valida Monte Carlo con la distribución terminal conocida.
- `main.py` fija la semilla, compara las capacidades y genera los archivos.
- `reporte/` contiene el informe y su fuente. Para actualizar el PDF con Tectonic instalado, ejecutar `tectonic reporte/reporte.tex` desde la raíz. Completar los dos enlaces en el fuente antes de entregar. Si se cambian los parámetros o la semilla, actualizar también el texto y el cuadro a partir de los nuevos resultados.
- `preparacion/` contiene material personal para estudiar y grabar la demostración.
