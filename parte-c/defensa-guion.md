# Guion de la defensa del final — martes 22/12/2026

Presentación: `defensa/26C2-G05-Defensa-RedBaires.pptx` (se rearma con `defensa/armar_presentacion.py`).
Reordenada el 9/12/2026 con el anuncio de la cátedra («como una presentación de caso de negocio: ¡Resumen
ejecutivo! Y luego el sustento») y las pautas del final, que piden dos instancias de 7 a 10 minutos:

- Defensa del proyecto, de la diapositiva 1 a la 13. La 2 es el resumen ejecutivo, el caso de negocio
  entero; de la 3 a la 12 va el sustento, y la 13 cierra con la recomendación y la tabla resumen.
- Defensa del simulador, de la 14 a la 20, contando el simulador andando: cómo está hecho, verificación,
  validación, N y longitud de corrida, la demo y las dificultades.
- Anexo para las preguntas, de la 21 a la 28.

La diapositiva 2 cuenta lo mismo que el resumen ejecutivo que se sube como archivo aparte
(`final/26C2-G05-RE-RedBaires.pdf`). Lo que dice cada uno está también en las notas del orador.

**A acordar en el grupo antes del 22:**

- **La intensidad de la degradación.** La presentación, el resumen ejecutivo y el informe final recomiendan 0,40. Las opciones son tres:
  - 0,40 ahorra 96 miles por mes contra la 0,3 y deja 0,7 puntos de margen hasta el tope.
  - 0,42 ahorra 17 miles más que la 0,40 y deja 0,3 puntos.
  - 0,3 es la de la entrega y la única que entra en el tope en las ocho condiciones.

  Si cambia, hay que tocar el título y las tarjetas de la diapositiva 2, la diapositiva 6, la fila resaltada de la 13, el resumen ejecutivo y el informe final.
- **El reparto de quién presenta.** El de abajo es una propuesta: Justo abre y cierra el proyecto, Ian cuenta los resultados y la verificación, y Gonzalo el modelo, cómo está hecho el simulador y la demo.
- **El horario de la defensa:** martes 22/12 a las 18:00 (elegido; Justo, 15/12/2026).
- **Las preguntas de la plantilla de la cátedra** sobre el tiempo dedicado a cada etapa y la participación de cada uno. Las tiene que contestar el grupo con sus números; acá no se inventan.

## Lo que dice cada uno

| # | Diapositiva | Quién | Tiempo |
|---|---|---|---|
| 1 | Portada | Justo | 0:20 |
| 2 | Resumen ejecutivo | Justo | 1:20 |
| 3 | El problema: hoy el 99 % del costo es daño | Justo | 0:40 |
| 4 | Palancas, variables de referencia y criterio | Ian | 0:40 |
| 5 | Experimentación: 12 combinaciones | Ian | 0:50 |
| 6 | Intensidad de la degradación | Ian | 0:40 |
| 7 | Nocivas por día | Ian | 0:30 |
| 8 | Cola y ocupación hora por hora | Ian | 0:40 |
| 9 | Sensibilidad | Ian | 0:50 |
| 10 | Alcance y modelo (IDEF0) | Gonzalo | 0:45 |
| 11 | Lógica del bucle | Gonzalo | 0:40 |
| 12 | Cuantificaciones a priori | Justo | 0:40 |
| 13 | Recomendación final | Justo | 0:45 |
| | **Defensa del proyecto** | | **9:20** |
| 14 | Portadilla: el simulador | Gonzalo | 0:10 |
| 15 | Cómo está hecho | Gonzalo | 1:30 |
| 16 | Verificación | Ian | 1:00 |
| 17 | Validación | Ian | 1:00 |
| 18 | N y longitud de corrida | Justo | 0:50 |
| 19 | Demo | Gonzalo | 3:00 |
| 20 | Dificultades | Justo | 0:50 |
| | **Defensa del simulador** | | **8:20** |

Por persona: Justo 5:25, Ian 6:10 y Gonzalo 6:05 (la 12 pasó a Justo el 15/12/2026 para emparejar). Si hay que recortar el proyecto, la 7 y la 12 se pueden
decir en 20 segundos cada una; en el simulador, la demo se achica a la corrida base y una sola variante.

### Justo — 1. Portada

Somos el grupo 05. Trabajamos para la Dirección de RedBaires, que quiere saber qué hacer con la difusión de rumores. Le pidieron cuatro medidas: más moderadores, un clasificador mejor, fricción a los reenvíos y degradar el alcance de las campañas.

### Justo — 2. Resumen ejecutivo

Primero el resultado, y después cómo llegamos.

Hoy RedBaires sirve 984 millones de impresiones nocivas por mes. Ese daño es el 99 % de lo que le cuesta: 5.885 miles de dólares por mes. Y el único moderador trabaja al 93 %.

Recomendamos dos moderadores, el clasificador 95/90 y degradar 0,40 el alcance de las campañas detectadas.

- El costo baja 867 miles de dólares por mes.
- Se sirven 240 millones menos de impresiones nocivas.
- Se pierde el 14,3 % de lo legítimo, dentro del tope del 15 %.
- La latencia baja al piso de 90 minutos.

La recomendación cambia en tres casos:

- Si cada revisión tarda 40 segundos, conviene la fricción.
- Si sube la carga, hay que bajar la degradación a 0,3.
- Si la impresión nociva vale el mínimo de su rango, alcanza con dos moderadores y el clasificador.

Todo lo que sigue es el sustento.

### Justo — 3. El problema

Casi todo el costo es el daño de lo nocivo: 984 millones de impresiones a 0,00592 dólares cada una. Los sueldos y la revisión son chicos al lado. Entonces la pregunta es cuánto nocivo saca cada medida y cuánto contenido legítimo se lleva puesto.

Nuestra latencia de hoy, 144 minutos, reproduce los 139 que se observan.

Pusimos el tope del 15 % nosotros. Sin tope, lo más barato es frenar casi todos los reenvíos, que pierde el 78 % de lo legítimo, y eso rompe el negocio.

### Ian — 4. Variables

Las variables de decisión son las cuatro palancas de la Dirección, con los valores que probamos y el que elegimos.

- La fricción frena la descendencia de una publicación cuando pasa un umbral de reenvíos.
- La degradación baja el alcance de lo que el detector marca como campaña.

Las variables de referencia son dos: las impresiones nocivas servidas y las legítimas perdidas, medidas contra la misma réplica de hoy. El costo es el criterio. Se calcula después de simular, así que cambiar un precio no obliga a correr de nuevo.

### Ian — 5. Experimentación

Primero probamos cada palanca sola, con 30 réplicas, y descartamos lo que pasaba el tope. Con lo que quedó corrimos las 12 combinaciones, con 73 réplicas cada una.

Sacamos el 73 de pedir un error de 7.920 dólares por mes, que es medio sueldo de moderador. Es la decisión más chica que hay que poder distinguir.

En el gráfico, abajo y a la izquierda es mejor. Las tres combinaciones que juntan fricción y degradación pierden más del 21 % de lo legítimo. La más baja que entra en el tope es dos moderadores más degradación más clasificador.

### Ian — 6. Intensidad

El tutor nos marcó que elegimos la intensidad con cada palanca sola, y que combinada con el clasificador podía subir. Hicimos el barrido.

El costo baja siempre y las pérdidas suben siempre, así que el óptimo está en el borde del tope. Ese borde es 0,42. Elegimos 0,40 para dejar margen, porque en la sensibilidad las pérdidas se mueven más de 0,3 puntos.

La degradación se cobra 120 dólares por día de cuenta detectada, con cualquier intensidad. Subirla no agrega costo fijo: sólo agrega legítimas perdidas.

### Ian — 7. Nocivas por día

Esto es cómo evolucionan las variables dentro del mes, que nos lo pidió el tutor. Los fines de semana sube todo porque se publica un 18 % más. El peor día de la recomendada, 35 millones, queda debajo de un sábado promedio de hoy.

### Ian — 8. Cola y ocupación

Hoy la cola se arma el fin de semana y tarda días en bajar: el moderador está al 100 % en tres de cada cuatro horas. Con dos moderadores la cola casi no existe y la ocupación oscila con el día, entre 30 % y 80 %.

Las publicaciones vivas, que no están en el gráfico, quedan acotadas en las dos alternativas. El consumo de recursos no crece sin límite.

### Ian — 9. Sensibilidad

Movimos ocho cosas que la empresa no decide y que los datos no confirman.

- En las cuatro de arriba la 0,40 entra en el tope y es la más barata.
- En las cuatro de abajo lo pasa por entre 0,2 y 1,2 puntos, y la 0,3 queda adentro.
- Con 40 segundos por ítem gana la fricción.

Buena parte de esa suba viene de hoy: con más carga, hoy colapsa, y las pérdidas se miden contra hoy.

Por eso la intensidad es una perilla: 0,40 con la carga de hoy, 0,3 si sube.

### Gonzalo — 10. Alcance y modelo

Es el IDEF0 de las seis actividades. La publicación da vueltas por exponer, clasificar y reenviar, una vez por generación. La moderación corre en paralelo sobre otra entidad, el ítem, y vuelve a la publicación sólo por la fracción removida.

Si la publicación hiciera la cola ella misma, dejaría de propagarse mientras espera, y en los datos eso no pasa.

La muestra es un recorte. La escalamos hasta que la cola reprodujera la latencia observada: 57,3 veces.

### Gonzalo — 11. Lógica del bucle

Cada vuelta es una generación nueva de reenvíos, hecha por otras cuentas.

1. Centinela marca k de los n reenvíos vivos.
2. Esos k se moderan una sola vez.
3. Si se baja alguno, sube la fracción removida, que achica a todos los hijos que vienen.

El lazo termina por dos razones: el decaimiento vale cero en la generación 15, la más profunda observada (la publicación original es la 0), y desde la primera generación cada reenvío genera 0,815 hijos en promedio, menos de uno.

### Justo — 12. A priori

A la izquierda, de dónde sale cada distribución. A la derecha, lo que esperábamos con una fila M/M/1 antes de simular:

- el segundo moderador lleva la latencia al piso;
- el tercero no agrega nada.

Eso dio la simulación.

### Justo — 13. Recomendación final

La columna que decide es cuánto más cuesta cada alternativa que la recomendada, réplica a réplica. Ningún intervalo toca el cero.

En lugar de la Dirección, haríamos esto:

- Ya mismo, el segundo moderador y el clasificador, que le ganan a hoy con cualquier precio de la impresión nociva.
- La degradación en 0,40, y bajarla a 0,3 si sube el volumen.
- Si la revisión pasa a tardar 40 segundos, la fricción en lugar de la degradación.

Con esto termina la defensa del proyecto. Sigue Gonzalo con el simulador.

### Gonzalo — 14 y 15. El simulador: cómo está hecho

Arranca la segunda parte: el simulador.

Está en Python con SimPy. El tutor lo aceptó con una condición: mostrar a qué bloque de AnyLogic equivale cada parte, y es la tabla de abajo.

Arriba está el lazo de la publicación, una vuelta por generación: exponer, clasificar y reenviar. Abajo, el ítem de moderación, que es el que hace la cola.

La flecha roja es la única vía por la que la moderación cambia la propagación: la fracción removida, que achica a todos los hijos que vienen.

Las variables de decisión entran como parámetros del experimento, así que probar una alternativa nueva no toca el código.

### Ian — 16. Verificación

Para saber si el simulador anda, movimos una cosa por vez, con la misma semilla, y miramos que todo respondiera para el lado esperado. Con más volumen y un moderador la cola explota; con dos vuelve al piso.

Lo único inesperado fue el clasificador nuevo con un solo moderador: marca el doble, la cola llega a 9.026 ítems y las remociones llegan casi dos días tarde, cuando la cascada ya terminó. Por eso el clasificador sólo se probó con dos moderadores.

Además, cada réplica pasa controles automáticos que frenan la corrida si algo no cierra: ninguna latencia bajo el piso, la ley de Little en la cola y la ocupación contra la cuenta de balanceo.

### Ian — 17. Validación

La muestra de la cátedra es un recorte de unas 28 publicaciones por día. Escalamos el volumen hasta que la cola de hoy reprodujera la latencia observada, que es nuestro dato de validación y no un input.

Con 40 réplicas por escala, 57,3 da una mediana de 146 minutos, con un intervalo de 138 a 153 que contiene los 139 observados. El p90 da 347 contra 353.

La limitación, declarada: el 12 % de los meses simulados se desborda, porque el modelo tiene una cola FIFO sin ningún mecanismo de descompresión. Infla el ahorro contra hoy un 2 % y no cambia la comparación entre finalistas, que tienen dos moderadores y no forman cola.

### Justo — 18. N y longitud de corrida

Cada réplica es un mes. La corrida arranca un lunes, vacía, y descarta dos días de calentamiento.

N salió de pedir un error de 7.920 dólares por mes, medio sueldo de moderador, que es la decisión más chica que hay que poder distinguir. Con el desvío de la diferencia apareada más exigente, 32.947 dólares, da 73 réplicas.

Las semillas son las mismas en todas las alternativas, así que cada diferencia se mide réplica a réplica.

### Gonzalo — 19. Demo

Comando: `../.venv/bin/python demo_defensa.py`, desde `parte-c/`. Cada corrida tarda menos de un minuto.

Antes de correr, decir qué pregunta de la Dirección contesta cada una: la base, cuánto saca la recomendada contra hoy; `--volumen 1.1`, qué pasa si la plataforma crece; `--revision 40`, qué cambia si la moderación se vuelve más lenta. El tutor pidió no correr el simulador «para que vean que anda»: cada corrida tiene que contestar algo del negocio.

Las dos corridas ven exactamente las mismas publicaciones, así que la diferencia es sólo la decisión. Hay que mirar la cola naranja, que se arma el fin de semana, contra la azul, que no pasa de unas decenas de ítems.

Si el tribunal pide cambiar algo:

- `--volumen 1.1`: hoy colapsa.
- `--revision 40`: ahí conviene la fricción.
- `--remocion 0.5`.
- `--d 0.3`: otra intensidad.

Aclarar que es una sola réplica: la decisión se tomó con 73.

### Justo — 20. Dificultades

Las contamos como decisiones:

- Con el costo como único criterio, lo más barato frenaba casi todos los reenvíos. Pusimos el tope del 15 %.
- Medir los hijos por tipo de cuenta con las campañas las contaba dos veces. Se midieron sólo con las orgánicas y se recalibró la escala.
- La escala está cerca de la saturación de un moderador. Probamos escalas vecinas con 40 réplicas y lo declaramos como limitación.
- Un mes simulado tarda 40 segundos. Partimos el experimento en dos rondas y lo corrimos en paralelo, con corridas que retoman donde quedaron.

¿Preguntas?

## Preguntas probables del tribunal

| # | Pregunta | Respuesta corta | Diapositiva |
|---|---|---|---|
| 1 | ¿Cómo saben que el simulador anda? | Stress test: moviendo una cosa por vez, todo responde para el lado esperado. Y con la escala 57,3 la latencia de hoy da 146 minutos de mediana, con intervalo de 138 a 153, que contiene los 139 observados. | 16, 17 |
| 2 | ¿Por qué la escala 57,3? | La muestra es un recorte de unas 28 publicaciones por día. La subimos hasta que la cola reprodujera la latencia observada. | 17 |
| 3 | El 12 % de los meses se desborda. ¿No invalida eso el modelo? | Es una limitación declarada. Infla el ahorro contra hoy un 2 % y no cambia la comparación entre finalistas, que tienen dos moderadores y no forman cola. | 17 |
| 4 | ¿Por qué 73 réplicas? | Por la fórmula de N con el desvío de la diferencia apareada más exigente (32.947 dólares) y un error de 7.920, medio sueldo de moderador. | 18 |
| 5 | ¿Por qué no usaron la diferencia contra hoy para calcular N? | Con un moderador la cola se desborda en algunos meses y habría pedido unas 400 réplicas. Además, contra hoy las diferencias son de cientos de miles, mucho más que el error. | 18 |
| 6 | ¿Qué es la semilla común y para qué sirve? | Cada alternativa ve las mismas publicaciones en la réplica i. La diferencia sale réplica a réplica: la de 0,3 contra 0,40 tiene ±1,7, cuando cada costo por separado tiene ±18. | — |
| 7 | ¿Por qué el tope del 15 %? | Sin tope, lo más barato frena casi todos los reenvíos y pierde el 78 % de lo legítimo. El 15 % es un supuesto nuestro y lo declaramos como tal. | 20 |
| 8 | ¿Por qué degradación y no fricción? | Con el tope como restricción, cada punto de legítimas perdidas rinde de 36 a 40 miles con degradación y de 22 a 23 con fricción. La diferencia es 117,5 ± 8,7 miles por mes, con Bonferroni. | 24 |
| 9 | ¿Por qué no fricción y degradación juntas? | Las tres combinaciones que las juntan pierden más del 21 % de lo legítimo. | 5 |
| 10 | La degradación sola ahorraba 312 y en la combinación 79. ¿Por qué? | Las palancas atacan las mismas impresiones nocivas. El clasificador ya sacó muchas cascadas, entonces la degradación evita menos y sigue costando lo mismo. | 22 |
| 11 | ¿Por qué 0,40 y no 0,42, que es más barata? | Para dejar margen. 0,42 deja 0,3 puntos hasta el tope, y en la sensibilidad las pérdidas se mueven más que eso. | 6, 9 |
| 12 | ¿Qué condición da vuelta la recomendación? | Que la revisión tarde 40 segundos: gana la fricción por 114,6 miles. Con más volumen o campañas más fuertes, hay que bajar a 0,3. | 9, 25 |
| 13 | ¿Por qué el clasificador nuevo sólo con dos moderadores? | En el stress test, con un moderador marca el doble, la cola llega a 9.026 ítems y las remociones llegan casi dos días tarde. | 16 |
| 14 | ¿Por qué un tercer moderador no sirve? | Con dos, la latencia ya está en el piso de 90 minutos, que es la demora fija hasta la bandeja. El tercero cuesta un sueldo y da 90,4. | 12 |
| 15 | ¿El bucle puede no terminar? | No. El decaimiento vale cero en la generación 15 (la original es la 0), así que son a lo sumo 16 vueltas, y cada reenvío genera 0,815 hijos en promedio. Además, un control frena la corrida si alguna pasa la 15. | 11 |
| 16 | ¿Por qué una publicación aprobada vuelve a la cola? | No vuelve la misma. Cada vuelta es una generación nueva de reenvíos, hecha por otras cuentas, y se modera otra vez. | 11, 20 |
| 17 | ¿Por qué la publicación no espera en la cola? | Porque en los datos la propagación no se frena mientras se modera. La cola es del ítem, otra entidad. | 10 |
| 18 | ¿Qué distribución usaron para la demora entre generaciones, y pasa el test? | Gamma, de forma 0,55 y escala 128 minutos. Con tantos datos ninguna pasa Kolmogorov-Smirnov; la gamma es la que más se acerca, con D = 0,080. La mezcla de dos canales entra en la sensibilidad y no cambia la elección. | 12, 25 |
| 19 | ¿Y las llegadas? | Exponenciales con tasa por hora, con D = 0,014, y el fin de semana un 17,8 % más. | 12 |
| 20 | El modelo genera menos cascadas grandes. ¿No subestima la fricción? | Sí, pero de los dos lados: también subestima lo legítimo que pierde. Para que la fricción le gane a la 0,40 haría falta un factor de 3,0, y el medido es 1,83. | 26 |
| 21 | ¿Qué pasa si el precio de la impresión nociva es otro? | Con el mínimo del rango, 0,0011, alcanza con dos moderadores y el clasificador. Con el intermedio o el pesimista gana la degradación. El costo se recalcula sin simular. | 28 |
| 22 | ¿Qué esperaban antes de simular y qué cambió? | La moderación se comportó como esperábamos. El segundo moderador evitó un 3,5 % en lugar del 2 %, porque la carga sube a la tarde y se modera en cada generación. | 12, 23 |
| 23 | ¿Cuál es el efecto más grande del factorial? | El clasificador, −417,7 miles. Todas las interacciones con él son positivas: achican el ahorro de las otras palancas. | 27 |
| 24 | ¿Por qué el 26 % de lo nocivo no se puede moderar? | Es la exposición de la publicación original, antes de que nadie la marque. | 12 |
| 25 | ¿Cuánto calentamiento usaron? | Dos días. (No se explica salvo que lo pregunten.) | — |
| 26 | ¿Qué dificultades tuvieron? | Las de la tabla del anexo, contadas como decisiones: el tope, el doble conteo de las campañas, la escala cerca de la saturación y el tiempo de corrida. | 20 |
| 27 | ¿Cuánto tiempo dedicaron a cada etapa? ¿Qué hizo cada uno? | **Lo contesta el grupo.** La plantilla de la cátedra lo anticipa; hay que acordarlo antes. | — |
| 28 | ¿La degradación tiene un costo para las cuentas grandes? | Les quita menos alcance que la fricción: 12,7 % contra 14,3 %. Reparte más pérdida entre las demás cuentas: 15,5 % contra 4,3 %. | 24 |
| 29 | ¿El costo es una variable de referencia? | No. Es la función objetivo, armada con salidas del simulador (impresiones nocivas servidas, legítimas perdidas, publicaciones legítimas bajadas, ítems revisados y días de degradación cobrados) por sus precios, más los sueldos y el clasificador, que son fijos. Se calcula después de simular, así que un precio nuevo no pide correr de nuevo. | 4 |
| 30 | ¿La latencia observada entra al modelo? | No. Los 139 minutos son una salida de la cola de hoy: si entraran como parámetro, el segundo moderador no podría bajarlos. Son el dato con el que se validó la escala. | 17 |
| 31 | ¿Cómo calcularon la ocupación a priori? | ρ = λ · E[servicio] / c, dividiendo por la cantidad de moderadores. Con uno, la parte A esperaba 99,5 % (fila M/M/1); simulado dio 92,6 %. | 12, 23 |
| 32 | ¿Qué pasa con la cola y las publicaciones vivas al cierre del mes? | La corrida se corta a los 32 días, 2 de calentamiento y 30 medidos, y sólo se mide esa ventana. Lo que queda vivo o en cola no se procesa; un control verifica que las publicaciones creadas sean las extinguidas más las vivas. | 18 |
| 33 | ¿Las lógicas son instantáneas? | Sí. Cada evento cambia el estado y agenda el siguiente; las demoras (entre generaciones, los 90 minutos hasta la bandeja, la revisión) son eventos futuros, no esperas adentro de la lógica. | 11, 15 |
