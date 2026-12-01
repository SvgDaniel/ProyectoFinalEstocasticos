# Recorrido individual de 8 minutos y 40 segundos

| Tiempo | Pantalla y función | Qué explicar y señalar |
|---|---|---|
| 0:00–0:40 | README, objetivo | Plantear la decisión para una apertura de diez minutos. Una réplica admite 10 peticiones/s y el umbral operativo es 8. |
| 0:40–2:05 | simulacion.py, simular | Ubicar el pico de 25 a los 180 s. Mostrar el sorteo inicial estacionario y una iteración de Euler. Explicar la raíz de 0,1 y la persistencia de 60 s. |
| 2:05–3:05 | Terminal, python main.py y simular | Ejecutar en pantalla. Relacionar las filas 3000 y 6000 con las dos varianzas impresas y comparar los errores con 4,47 %. Abrir trayectorias.png. |
| 3:05–4:25 | estadistica.py, validar_mc y wilson | Explicar por qué bastan normales terminales. Identificar el prefijo de 100 y luego el de 1000. Mostrar en validacion_monte_carlo.png el aumento del error y la pendiente de la semiamplitud. |
| 4:25–5:45 | simulacion.py, saturacion | Seguir una columna de tasas. Distinguir evento, segundos y exceso. Mostrar el recorte del nodo final para integrar exactamente 600 s. |
| 5:45–6:50 | estadistica.py, media_ic y wilson | Explicar el papel de la desviación muestral y la raíz de N. Abrir metricas.csv y leer la fila de seis servidores, incluidos los ceros en las medias. |
| 6:50–8:05 | main.py, main y cuadro del reporte | Mostrar la comparación del extremo superior con 0,05. Contrastar 15,12 % para cinco servidores con 2,95 % para seis. |
| 8:05–8:40 | reporte.pdf, conclusiones | Explicar por qué cuatro servidores cubren el pico base y por qué seis responden al criterio de riesgo simulado. |

**Preguntas para el ensayo**

- **¿Por qué no generar 100 000 trayectorias completas?** La validación pregunta por un único instante de un OU estacionario. Su ley marginal es conocida. Para la saturación sí importa todo el recorrido.
- **¿Por qué se comparte el tráfico entre capacidades?** Así se observa el efecto del umbral bajo la misma demanda. Las columnas son independientes dentro de cada configuración.
- **¿Cómo puede aparecer un tiempo negativo en el cuadro?** Ninguna trayectoria tiene duración negativa. Con siete réplicas hay muchos ceros y el intervalo normal simétrico solicitado para la media cruza cero.
- **¿El 1,9 % representa tiempo fuera de servicio?** Es la fracción de aperturas con al menos un cruce. El modelo mide sobrecarga respecto al umbral del 80 % y separa la duración en otra columna.
- **¿Qué ocurriría al reducir el paso?** La malla podría detectar excursiones más cortas y la aproximación de Euler tendría menor sesgo. El esfuerzo por trayectoria aumentaría.

Ensayar con la terminal legible y los gráficos abiertos. Comprobar el audio y la duración antes de subir la grabación.
