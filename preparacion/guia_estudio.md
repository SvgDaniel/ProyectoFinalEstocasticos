# Cómo defender la simulación

## Del perfil base a una trayectoria

El máximo de la base ocurre cuando el exponente vale cero, a los 180 s. Allí la tasa es 8 + 17 = 25 peticiones/s. El ruido X describe una desviación en escala logarítmica. Si X = 0,2, la tasa es aproximadamente 1,22 veces la base. Como la exponencial es positiva, incluso las desviaciones negativas dejan una tasa físicamente admisible. La base es la mediana puntual de la tasa, pues X tiene mediana cero.

Una ecuación diferencial ordinaria fija la evolución a partir de su estado inicial. En la ecuación estocástica también intervienen los incrementos futuros del movimiento browniano. En un intervalo de longitud h, el término de deriva acumula un cambio proporcional a h. El incremento browniano es una normal centrada con varianza h, independiente de los incrementos de intervalos anteriores. Su desviación típica es la raíz de h. Por eso el código usa una normal nueva por instante y trayectoria.

Al integrar la ecuación entre dos nodos, el cambio es la integral de −θX más σ veces el incremento browniano. Aproximar X por su valor al inicio del intervalo produce la recurrencia de Euler–Maruyama. En simulacion.py cada fila contiene un instante y cada columna una apertura independiente. El nodo 3000 representa 300 s y el 6000 representa 600 s. [Higham, SIAM Review (2001)](https://doi.org/10.1137/S0036144500378302)

## Qué hace estacionario al ruido

La deriva empuja hacia cero con mayor intensidad cuanto más lejos está X. Si ahora vale x, su media condicional h segundos después es x exp(−θh). Después de 60 s queda aproximadamente el 37 % de la desviación inicial en promedio. El ruido sigue actuando mientras tanto. Al duplicar θ esa misma reducción tarda 30 s. Al duplicar σ se duplican los incrementos aleatorios típicos.

La varianza V del OU satisface V′ = −2θV + σ². En equilibrio, V′ = 0 y V = σ²/(2θ) = 0,048. Como la solución es gaussiana, empezar con una normal centrada de esa varianza conserva la distribución marginal exacta del proceso continuo. El generador recibe su desviación típica, √0,048. Empezar todas las trayectorias en cero eliminaría la variabilidad inicial. Al duplicar solo θ se divide V por dos. Al duplicar solo σ se multiplica V por cuatro.

Euler aproxima el proceso continuo. De su recurrencia se obtiene V siguiente = (1−θh)² V actual + σ²h. Su equilibrio discreto es V/(1−θh/2), apenas un 0,0834 % mayor con este paso. Además hay incertidumbre por usar 1000 trayectorias. La desviación relativa de una varianza muestral normal es √(2/(N−1)), aproximadamente 4,47 %. Es una escala típica, no una tolerancia máxima. Los errores observados de 5,50 % y 5,27 % son plausibles. Una discrepancia persistente al aumentar N justificaría revisar la inicialización, la raíz del paso, los índices y el sesgo de discretización.

## Por qué funciona Monte Carlo

Cada apertura aporta una observación por métrica. El indicador de saturación vale uno si hay al menos un cruce y cero en otro caso. Su esperanza es la probabilidad buscada. El promedio de segundos o de peticiones estima la esperanza correspondiente. La ley de los grandes números explica por qué esas medias se acercan a sus valores poblacionales al aumentar el número de aperturas independientes. La dependencia entre instantes de una misma apertura impide contarlos como ensayos independientes. [A. Owen, *Simple Monte Carlo*, cap. 2](https://artowen.su.domains/mc/Ch-intro.pdf)

Con varianza finita, el teorema central del límite aproxima la distribución de la media por una normal con error estándar s/√N. El intervalo pedido suma y resta 1,96 errores estándar. Para planear una semiamplitud d con una desviación preliminar s puede usarse N ≈ (1,96s/d)². Reducir d a la mitad cuesta unas cuatro veces más repeticiones. Aquí los tamaños los fija el enunciado.

Para una proporción, Wilson se obtiene al resolver en p la desigualdad (p estimada − p)² ≤ 1,96² p(1−p)/N. Así se incorpora la incertidumbre aun sin observar éxitos. Con cero éxitos en 1000, el intervalo va de 0 a 0,003827. Un nivel del 95 % describe la cobertura aproximada del procedimiento al repetir el experimento. Para siete servidores hubo una sola apertura saturada. La aproximación normal exigida para las medias resulta especialmente frágil en esa fila.

## Cómo leer las dos simulaciones

La validación tiene una respuesta exacta porque solo pregunta por X a los 600 s. Se extraen 100 000 normales estacionarias independientes una sola vez. Cada estimación usa un prefijo mayor. Los cinco estimadores comparten datos. El error real depende del azar y puede aumentar entre prefijos. La semiamplitud sigue mejor la pendiente teórica. La saturación, en cambio, depende del máximo y del tiempo sobre el umbral. Para ello se conserva la evolución de cada apertura.

Las seis configuraciones reciben exactamente las mismas aperturas. En cada trayectoria, elevar el umbral solo puede reducir el evento, la duración y el exceso. Entre configuraciones las estimaciones están relacionadas, pero para cada capacidad siguen existiendo 1000 aperturas independientes. La integral de exceso expresa volumen por encima del 80 % de capacidad. Para afirmar cuántas solicitudes se pierden haría falta un modelo de colas o descarte.

Con seis servidores, el umbral es 48 peticiones/s y el extremo superior del riesgo estimado queda por debajo del 5 %. Con cuatro servidores basta para el pico base, pero casi la mitad de las aperturas simuladas cruza su umbral de 32 peticiones/s. La conclusión depende del modelo de demanda y de observar el proceso cada 0,1 s.
