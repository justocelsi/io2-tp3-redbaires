# Guion de la defensa del final — martes 22/12/2026

Presentación: `defensa/26C2-G05-Defensa-RedBaires.pptx` (se rearma con `defensa/armar_presentacion.py`).
14 diapositivas para los 12 minutos y 12 de anexo para las preguntas. Lo que dice cada uno está también
en las notas del orador de cada diapositiva.

**A acordar en el grupo antes del 22:**

- **La intensidad de la degradación.** La presentación recomienda 0,40. Las opciones son tres:
  - 0,40 ahorra 96 miles por mes contra la 0,3 y deja 0,7 puntos de margen hasta el tope.
  - 0,42 ahorra 17 miles más que la 0,40 y deja 0,3 puntos.
  - 0,3 es la de la entrega y la única que entra en el tope en las ocho condiciones.

  Si cambia, hay que tocar el título de las diapositivas 3 y 14, las tarjetas de la 3, la fila resaltada de la 14 y la diapositiva 6.
- **El reparto de quién presenta.** El de abajo es una propuesta: Justo abre y cierra, Ian cuenta los resultados y Gonzalo el modelo y la demo.
- **Las preguntas de la plantilla de la cátedra** sobre el tiempo dedicado a cada etapa y la participación de cada uno. Las tiene que contestar el grupo con sus números; acá no se inventan.

## Lo que dice cada uno

| # | Diapositiva | Quién | Tiempo |
|---|---|---|---|
| 1 | Portada | Justo | 0:30 |
| 2 | Hoy: el 99 % del costo es daño | Justo | 0:50 |
| 3 | La recomendación y cuándo cambia | Justo | 1:10 |
| 4 | Palancas, variables de referencia y criterio | Ian | 0:50 |
| 5 | Experimentación: 12 combinaciones | Ian | 1:00 |
| 6 | Intensidad de la degradación | Ian | 1:00 |
| 7 | Nocivas por día | Ian | 0:40 |
| 8 | Cola y ocupación hora por hora | Ian | 0:50 |
| 9 | Sensibilidad | Gonzalo | 1:00 |
| 10 | Alcance y modelo (IDEF0) | Gonzalo | 1:00 |
| 11 | Lógica del bucle | Gonzalo | 0:50 |
| 12 | Cuantificaciones a priori | Gonzalo | 1:00 |
| 13 | Demo | Gonzalo | 1:00 |
| 14 | Recomendación final | Justo | 1:00 |

Suma unos 12:40. Si hay que recortar, la 7 y la 12 se pueden decir en 30 segundos cada una.

### Justo — 1. Portada

Somos el grupo 05. Trabajamos para la Dirección de RedBaires, que quiere saber qué hacer con la difusión de rumores. Le pidieron cuatro medidas: más moderadores, un clasificador mejor, fricción a los reenvíos y degradar el alcance de las campañas. Hoy la plataforma sirve 984 millones de impresiones nocivas por mes, y eso le cuesta unos 5,8 millones de dólares.

### Justo — 2. El problema

Hoy cuesta 5.885 miles de dólares por mes. Casi todo es el daño de lo nocivo: 984 millones de impresiones a 0,00592 dólares cada una. Los sueldos y la revisión son chicos al lado. Entonces la pregunta es cuánto nocivo saca cada medida y cuánto contenido legítimo se lleva puesto.

El moderador está al 93 %. Nuestra latencia, 144 minutos, reproduce los 139 que se observan.

Pusimos el tope del 15 % nosotros. Sin tope, lo más barato es frenar casi todos los reenvíos, que pierde el 78 % de lo legítimo, y eso rompe el negocio.

### Justo — 3. La recomendación

Recomendamos dos moderadores, el clasificador 95/90 y degradar 0,40 el alcance de las campañas detectadas.

- El costo baja 867 miles de dólares por mes.
- Se sirven 240 millones menos de impresiones nocivas.
- Se pierde el 14,3 % de lo legítimo, dentro del tope.
- La latencia baja al piso de 90 minutos.

La recomendación cambia en tres casos:

- Si cada revisión tarda 40 segundos, conviene la fricción.
- Si sube la carga, hay que bajar la degradación a 0,3.
- Si la impresión nociva vale el mínimo de su rango, alcanza con dos moderadores y el clasificador.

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

### Gonzalo — 9. Sensibilidad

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

El lazo termina por dos razones: el decaimiento vale cero en la generación 16, y desde la primera generación cada reenvío genera 0,815 hijos en promedio, menos de uno.

### Gonzalo — 12. A priori

A la izquierda, de dónde sale cada distribución. A la derecha, lo que esperábamos con una fila M/M/1 antes de simular:

- el segundo moderador lleva la latencia al piso;
- el tercero no agrega nada.

Eso dio la simulación.

### Gonzalo — 13. Demo

Comando: `../.venv/bin/python demo_defensa.py`, desde `parte-c/`. Tarda menos de un minuto.

Las dos corridas ven exactamente las mismas publicaciones, así que la diferencia es sólo la decisión. Hay que mirar la cola naranja, que se arma el fin de semana, contra la azul, que no pasa de unas decenas de ítems.

Si el tribunal pide cambiar algo:

- `--volumen 1.1`: hoy colapsa.
- `--revision 40`: ahí conviene la fricción.
- `--remocion 0.5`.
- `--d 0.3`: otra intensidad.

Aclarar que es una sola réplica: la decisión se tomó con 73.

### Justo — 14. Recomendación final

La columna que decide es cuánto más cuesta cada alternativa que la recomendada, réplica a réplica. Ningún intervalo toca el cero.

En lugar de la Dirección, haríamos esto:

- Ya mismo, el segundo moderador y el clasificador, que le ganan a hoy con cualquier precio de la impresión nociva.
- La degradación en 0,40, y bajarla a 0,3 si sube el volumen.
- Si la revisión pasa a tardar 40 segundos, la fricción en lugar de la degradación.

¿Preguntas?

## Preguntas probables del tribunal

| # | Pregunta | Respuesta corta | Anexo |
|---|---|---|---|
| 1 | ¿Cómo saben que el simulador anda? | Stress test: moviendo una cosa por vez, todo responde para el lado esperado. Y con la escala 57,3 la latencia de hoy da 146 minutos de mediana, con intervalo de 138 a 153, que contiene los 139 observados. | 16, 17 |
| 2 | ¿Por qué la escala 57,3? | La muestra es un recorte de unas 28 publicaciones por día. La subimos hasta que la cola reprodujera la latencia observada. | 17 |
| 3 | El 12 % de los meses se desborda. ¿No invalida eso el modelo? | Es una limitación declarada. Infla el ahorro contra hoy un 2 % y no cambia la comparación entre finalistas, que tienen dos moderadores y no forman cola. | 17 |
| 4 | ¿Por qué 73 réplicas? | Por la fórmula de N con el desvío de la diferencia apareada más exigente (32.947 dólares) y un error de 7.920, medio sueldo de moderador. | 25 |
| 5 | ¿Por qué no usaron la diferencia contra hoy para calcular N? | Con un moderador la cola se desborda en algunos meses y habría pedido unas 400 réplicas. Además, contra hoy las diferencias son de cientos de miles, mucho más que el error. | 25 |
| 6 | ¿Qué es la semilla común y para qué sirve? | Cada alternativa ve las mismas publicaciones en la réplica i. La diferencia sale réplica a réplica: la de 0,3 contra 0,40 tiene ±1,7, cuando cada costo por separado tiene ±18. | — |
| 7 | ¿Por qué el tope del 15 %? | Sin tope, lo más barato frena casi todos los reenvíos y pierde el 78 % de lo legítimo. El 15 % es un supuesto nuestro y lo declaramos como tal. | 26 |
| 8 | ¿Por qué degradación y no fricción? | Con el tope como restricción, cada punto de legítimas perdidas rinde de 36 a 40 miles con degradación y de 22 a 23 con fricción. La diferencia es 117,5 ± 8,7 miles por mes, con Bonferroni. | 20 |
| 9 | ¿Por qué no fricción y degradación juntas? | Las tres combinaciones que las juntan pierden más del 21 % de lo legítimo. | 5 |
| 10 | La degradación sola ahorraba 312 y en la combinación 79. ¿Por qué? | Las palancas atacan las mismas impresiones nocivas. El clasificador ya sacó muchas cascadas, entonces la degradación evita menos y sigue costando lo mismo. | 18 |
| 11 | ¿Por qué 0,40 y no 0,42, que es más barata? | Para dejar margen. 0,42 deja 0,3 puntos hasta el tope, y en la sensibilidad las pérdidas se mueven más que eso. | 6, 9 |
| 12 | ¿Qué condición da vuelta la recomendación? | Que la revisión tarde 40 segundos: gana la fricción por 114,6 miles. Con más volumen o campañas más fuertes, hay que bajar a 0,3. | 9, 21 |
| 13 | ¿Por qué el clasificador nuevo sólo con dos moderadores? | En el stress test, con un moderador marca el doble, la cola llega a 9.026 ítems y las remociones llegan casi dos días tarde. | 16 |
| 14 | ¿Por qué un tercer moderador no sirve? | Con dos, la latencia ya está en el piso de 90 minutos, que es la demora fija hasta la bandeja. El tercero cuesta un sueldo y da 90,4. | 12 |
| 15 | ¿El bucle puede no terminar? | No. El decaimiento vale cero en la generación 16 y cada reenvío genera 0,815 hijos en promedio. Además, un control frena la corrida si alguna pasa la 16. | 11 |
| 16 | ¿Por qué una publicación aprobada vuelve a la cola? | No vuelve la misma. Cada vuelta es una generación nueva de reenvíos, hecha por otras cuentas, y se modera otra vez. | 11, 26 |
| 17 | ¿Por qué la publicación no espera en la cola? | Porque en los datos la propagación no se frena mientras se modera. La cola es del ítem, otra entidad. | 10 |
| 18 | ¿Qué distribución usaron para la demora entre generaciones, y pasa el test? | Gamma, de forma 0,55 y escala 128 minutos. Con tantos datos ninguna pasa Kolmogorov-Smirnov; la gamma es la que más se acerca, con D = 0,080. La mezcla de dos canales entra en la sensibilidad y no cambia la elección. | 12, 21 |
| 19 | ¿Y las llegadas? | Exponenciales con tasa por hora, con D = 0,014, y el fin de semana un 17,8 % más. | 12 |
| 20 | El modelo genera menos cascadas grandes. ¿No subestima la fricción? | Sí, pero de los dos lados: también subestima lo legítimo que pierde. Para que la fricción le gane a la 0,40 haría falta un factor de 3,0, y el medido es 1,83. | 22 |
| 21 | ¿Qué pasa si el precio de la impresión nociva es otro? | Con el mínimo del rango, 0,0011, alcanza con dos moderadores y el clasificador. Con el intermedio o el pesimista gana la degradación. El costo se recalcula sin simular. | 24 |
| 22 | ¿Qué esperaban antes de simular y qué cambió? | La moderación se comportó como esperábamos. El segundo moderador evitó un 3,5 % en lugar del 2 %, porque la carga sube a la tarde y se modera en cada generación. | 12, 19 |
| 23 | ¿Cuál es el efecto más grande del factorial? | El clasificador, −417,7 miles. Todas las interacciones con él son positivas: achican el ahorro de las otras palancas. | 23 |
| 24 | ¿Por qué el 26 % de lo nocivo no se puede moderar? | Es la exposición de la publicación original, antes de que nadie la marque. | 12 |
| 25 | ¿Cuánto calentamiento usaron? | Dos días. (No se explica salvo que lo pregunten.) | — |
| 26 | ¿Qué dificultades tuvieron? | Las de la tabla del anexo, contadas como decisiones: el tope, el doble conteo de las campañas, la escala cerca de la saturación y el tiempo de corrida. | 26 |
| 27 | ¿Cuánto tiempo dedicaron a cada etapa? ¿Qué hizo cada uno? | **Lo contesta el grupo.** La plantilla de la cátedra lo anticipa; hay que acordarlo antes. | — |
| 28 | ¿La degradación tiene un costo para las cuentas grandes? | Les quita menos alcance que la fricción: 12,7 % contra 14,3 %. Reparte más pérdida entre las demás cuentas: 15,5 % contra 4,3 %. | 20 |
