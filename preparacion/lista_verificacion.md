# Revisión frente al enunciado

| Requisito | Evidencia revisada |
|---|---|
| Modelo, parámetros y condición inicial | simulacion.py parte de 1000 normales con desviación √0,048. Los pasos son de 0,1 s, θ = 1/60 y σ = 0,04. Las comprobaciones de forma, positividad y pico en 180 s pasaron en dos ejecuciones. |
| Euler y varianza | El reporte deduce la recurrencia. simular comprueba los índices 3000 y 6000 y usa varianza entre columnas con un grado de libertad descontado. El reporte contrasta los dos errores con √(2/N). |
| Tráfico e interpretación | Figura 1 con cinco series, base, unidades y leyenda. El texto explica los cambios individuales de θ y σ. |
| Validación con respuesta exacta | validar_mc genera 100 000 terminales y calcula los cinco prefijos. validacion.csv conserva proporciones, Wilson, errores y semiamplitudes. Los cinco intervalos incluyen 0,180655. |
| Convergencia | Figura 2 en escala log-log con referencia, dos series y pendientes comentadas en el texto. |
| Seis configuraciones y tres métricas | metricas.csv y cuadro 1 recogen evento, duración y volumen excedente con sus intervalos. Las aserciones de duración, exceso y monotonía por apertura pasaron. |
| Intervalos | Se comprobó el rango de Wilson y se probó por separado el caso 0/1000. La fórmula de medias usa la desviación muestral y el factor 1,96 sin recortar los límites. |
| Decisión | main selecciona el menor límite superior inferior a 0,05 al recorrer las capacidades en orden y escoger el menor c admisible. El cuadro permite verificar 5 frente a 6 y contrastar con el pico determinista. |
| Reproducibilidad | Dos ejecuciones de main.py con semilla 2026 produjeron los mismos hashes de ambos CSV y ambas figuras. |
| Reporte individual | Fuente LaTeX compilado y dos páginas renderizadas y revisadas. Se cotejaron las cifras con la consola y los CSV. Contiene título y autor, modelo, resultados y conclusiones. Las dos figuras y el cuadro se citan en los párrafos. |
| Preparación de la exposición | guia_estudio.md explica los conceptos y guia_video.md organiza una demostración individual de 8 min 40 s. |

**Pendiente para la entrega:** Daniel debe grabar el código en ejecución, verificar audio, legibilidad y duración máxima de diez minutos, publicar el video y el repositorio, incorporar los enlaces reales al fuente y recompilar el PDF.
