# Correcciones del tutor al TP3C, para el final

Rama `correcciones-final`, armada el jueves 3/12/2026. La devolución es la de Matías Premio Prado del
lunes 23/11/2026 (once puntos). Las de las partes A y B ya están incorporadas en la C (tabla 4 del
informe, confirmado por el tutor). Este archivo junta, por número de corrección, qué se cambió, los
números nuevos, las figuras y el texto propuesto para pegar en el informe. El informe es un Google Doc
del grupo y no se tocó: lo que va ahí está acá como propuesta.

Todo sale de dos scripts nuevos, que se corren desde `parte-c/`:

- `correcciones_final.py <experimento> [procesos]` corre las réplicas nuevas y las deja en
  `resultados/final/`. Retoma donde quedó: si una alternativa ya tiene algunas semillas, sólo corre las
  que faltan. Usa las mismas semillas que la entrega (100 a 172), así que todo sigue apareado con la
  misma réplica de hoy.
- `analisis_final.py [parte ...]` lee esas corridas y las de las rondas 1 y 2, imprime las tablas, las
  guarda en `resultados/final/*.csv` y dibuja las figuras de `figuras-final/`.

La recomendación entregada es 2 moderadores + clasificador 95/90 + degradación 0,3, con 11,7 % de
impresiones legítimas perdidas y un costo de 5.114 ± 18 miles de USD por mes (ronda 2, 73 réplicas).

## Resumen

| # | Corrección | Estado | Cambia la recomendación |
|---|---|---|---|
| 1 y 10 | Intensidades intermedias y optimización con el tope como restricción | hecha: 7 intensidades nuevas, 0,40 y 0,42 con 73 réplicas | sí: degradación 0,40 en lugar de 0,3, 96 miles de USD por mes más barata |
| 2 | Por qué los efectos no se suman | hecha, con la descomposición del costo | no |
| 3 | Comparación con el a priori de la parte A | hecha | no |
| 4 | Volumen ×1,1 y nombres de escenarios | hecha, 73 réplicas | con volumen alto la 0,40 pasa el tope contra una base colapsada; lo decide el grupo |
| 5 | Sensibilidad con N = 73 | 4 de 8 condiciones terminadas; las otras 4 siguen corriendo | la combinación se mantiene; la degradación 0,40 pasa el tope en las 4 condiciones adversas terminadas |
| 6 | Gráficos de evolución, peor episodio y percentiles | hecha, 30 réplicas, dos figuras | no |
| 7 | Calibración con más réplicas | hecha, 40 réplicas en 5 escalas: se mantiene 57,3 | no; queda una limitación declarada |
| 8 | Cascadas grandes y fricción | hecha, sin corrida nueva | no |
| 9 | Código en Windows | hecha y verificada | no |
| 10 | Efectos factoriales | hecha, con las 73 réplicas de la ronda 2 | no |
| 11 | Informe | figura 4 rehecha; índice y negritas, pendientes en el Google Doc | no |

## 1 y 10 (optimización). Intensidades intermedias sobre la combinación finalista, con el tope como restricción

Qué se hizo: un experimento de optimización sobre 2 moderadores + clasificador 95/90. El objetivo es el
costo total por mes y la restricción, que las legítimas perdidas no pasen el 15 %. Se tomó la intensidad
de la degradación como variable continua y, aparte, la reducción de la fricción con umbral 20. Primero un
barrido con 30 réplicas (semillas 100 a 129) en degradación 0,35, 0,40, 0,45 y 0,50 y en fricción con
reducción 0,45 y 0,60 (la 0,6 es la que el tutor nombra como descartada en la ronda 1). Después, la
intensidad elegida (0,40) y la que queda justo en el tope (0,42) con las 73 réplicas de la ronda 2
(`correcciones_final.py optimizacion`, `analisis_final.py optimizacion`).

Lo descartado en la ronda 1 que no se volvió a probar: la fricción con umbral 5 o 10, que sola pierde entre
el 23,7 % y el 39,9 % de las legítimas, y la degradación 0,8, que sola pierde el 22,3 %. La combinación con
el clasificador recupera entre 1,5 y 2,3 puntos (fricción u20 r0,3: de 12,2 % sola a 10,7 %; degradación
0,3: de 14,0 % a 11,7 %), así que ninguna de esas entra en el tope; ya la degradación 0,5 combinada lo pasa.

Para decidir si una alternativa está dentro del tope se usó el extremo superior del IC 95 % de las
legítimas perdidas, no la media como en la entrega, para que el error de simulación no la deje del otro
lado.

Costo total y legítimas perdidas, media ± IC 95 %; la diferencia contra la recomendada de la entrega es
apareada por semilla (`resultados/final/optimizacion_resumen.csv`):

| Sobre 2 mod. + clasif. 95/90 | Réplicas | Costo (miles USD/mes) | Legítimas perdidas | Nocivas (millones/mes) | Contra degradación 0,3 (miles USD/mes) |
|---|---|---|---|---|---|
| sin tercera palanca | 73 | 5.193 ± 20 | −1,8 % ± 0,1 | 869,5 | +79,2 ± 6,1 |
| fricción u20, reducción 0,30 (la de la entrega) | 73 | 5.135 ± 19 | 10,7 % ± 0,1 | 831,4 | +21,3 ± 6,3 |
| fricción u20, reducción 0,45 | 30 | 5.075 ± 32 | 13,3 % ± 0,2 | 815,2 | −37,4 ± 10,2 |
| fricción u20, reducción 0,60 | 30 | 5.028 ± 30 | 15,4 % ± 0,2, fuera | 802,6 | −84,7 ± 10,7 |
| degradación 0,30 (la recomendada de la entrega) | 73 | 5.114 ± 18 | 11,7 % ± 0,1 | 765,7 | — |
| degradación 0,35 | 30 | 5.061 ± 30 | 13,2 % ± 0,2 | 753,2 | −52,1 ± 2,2 |
| degradación 0,40 | 73 | 5.017 ± 18 | 14,3 % ± 0,1 | 743,7 | −96,3 ± 1,7 |
| degradación 0,42 | 73 | 5.000 ± 18 | 14,7 % ± 0,1 | 739,8 | −113,5 ± 2,0 |
| degradación 0,45 | 30 | 4.975 ± 30 | 15,4 % ± 0,3, fuera | 733,7 | −137,6 ± 3,3 |
| degradación 0,50 | 30 | 4.938 ± 29 | 16,3 % ± 0,3, fuera | 725,3 | −174,7 ± 3,7 |

El ± del costo absoluto es ancho porque mezcla la variación entre meses; lo que decide es la última
columna, que compara cada alternativa contra la degradación 0,3 en la misma semilla.

Figura: `figuras-final/f2_intensidad_degradacion.png` (diferencia de costo y legítimas perdidas según la
intensidad de la degradación, con IC y el tope).

Lo que muestra:

- Cada 0,05 más de intensidad de la degradación baja el costo entre 37 y 52 miles de USD por mes y suma
  entre 0,9 y 1,4 puntos de legítimas perdidas. El costo baja siempre y las pérdidas suben siempre, así que el
  óptimo está en el borde: la intensidad en que las legítimas perdidas tocan el 15 %. Interpolando entre 0,40
  y 0,45, eso pasa en d = 0,43 con la media y en d = 0,42 con el extremo superior del IC.
- La degradación cuesta lo mismo con cualquier intensidad, porque se cobran 120 USD por día por cada
  publicación detectada de una cuenta grande (354,5 miles de USD por mes en la combinación). Subir la
  intensidad sólo agrega legítimas perdidas, y por eso cada punto de tope que se gasta en la degradación rinde
  tanto: entre 36 y 40 miles de USD por mes por punto. En la fricción rinde entre 22 y 23. Con el tope como
  restricción, lo que queda de margen conviene gastarlo en degradación y no en fricción.
- La fricción con reducción 0,6 sobre la combinación pierde el 15,4 % de las legítimas y queda afuera; la
  0,45 entra (13,3 %), pero cuesta 59 miles de USD por mes más que la degradación 0,40.
- El tutor tenía razón en la sospecha: el filtro de la ronda 1, con cada palanca sola, dejó afuera
  intensidades que dentro de la combinación sí entran. No en 0,5, que combinada pierde el 16,3 %, pero sí
  entre 0,3 y 0,43.

Lo que se propone: subir la degradación de 0,3 a 0,40. Con 73 réplicas, 2 moderadores + clasificador 95/90
+ degradación 0,40 cuesta 5.017 ± 18 miles de USD por mes, 867 ± 18 menos que hoy (la entrega decía 771),
sirve 743,7 millones de impresiones nocivas por mes, 240 millones menos que hoy, y pierde el 14,3 % de las
legítimas. Es 96,3 miles de USD por mes más barata que la recomendada de la entrega y 117,5 ± 8,7 más barata
que la misma combinación con fricción (Bonferroni con k = 3). La 0,42 ahorra 17 miles más, pero deja 0,3
puntos de margen hasta el tope, y en la sensibilidad las legítimas perdidas se mueven más que eso (ver las
correcciones 4 y 5). Elegir entre 0,40 y 0,42, o quedarse en 0,3 si se quiere un margen grande, es una
decisión del grupo.

Texto propuesto para la tabla 1 y la sección 2.2 (lógica de variación):

> En la ronda 1 cada intensidad se filtró con el tope y con la palanca sola. Dentro de la combinación, el
> clasificador nuevo baja menos contenido legítimo por error, así que intensidades que solas pasaban el tope
> pueden entrar combinadas. Por eso, sobre la combinación finalista, se hizo un experimento de optimización:
> la intensidad de la degradación como variable, el costo como objetivo y el tope del 15 % como restricción,
> medida con el extremo superior del intervalo de confianza. Se probaron 0,35, 0,40, 0,45 y 0,50 con 30
> réplicas, y 0,40 y 0,42 con 73. Cada 0,05 de intensidad baja el costo entre 37 y 52 miles de USD por mes y
> suma entre 0,9 y 1,4 puntos de legítimas perdidas, así que la intensidad óptima es la que llega al tope:
> 0,42. La degradación cobra lo mismo con cualquier intensidad, por día de cuenta grande detectada, y por eso
> cada punto del tope que se le dedica ahorra entre 36 y 40 miles de USD por mes, contra 22 o 23 de la
> fricción. Se eligió 0,40, que deja 0,7 puntos de margen.

Texto propuesto para la recomendación (sección 1 y 3.4), si el grupo elige 0,40:

> Se recomienda operar con 2 moderadores, el clasificador de precisión 0,95 y recall 0,90 y una degradación
> de 0,40 sobre el alcance de las publicaciones detectadas como parte de una campaña. Cuesta 5.017 ± 18 miles
> de USD por mes, unos 867 miles menos que la situación actual, sirve 744 millones de impresiones nocivas por
> mes contra 984 y pierde el 14,3 % de las impresiones legítimas.

Cambia la recomendación: sí, en la intensidad. La combinación es la misma; la degradación pasa de 0,3 a
0,40 y el ahorro contra hoy, de 771 a 867 miles de USD por mes.

## 2. Por qué los efectos de las palancas no se suman

Qué se hizo: se descompuso el costo total de cada alternativa en sus partes, con las 73 réplicas de la
ronda 2, y se comparó cada palanca sola contra hoy y sumada a 2 moderadores + clasificador. No hizo
falta correr nada nuevo (`analisis_final.py interaccion`, `resultados/final/interaccion.csv`).

Diferencia contra la alternativa sin la palanca, en miles de USD por mes (las impresiones nocivas, en
millones por mes), media ± IC 95 % sobre 73 réplicas apareadas:

| Palanca | Dónde | Nocivas evitadas (M) | Valor de las nocivas evitadas | Legítimas perdidas | Días de degradación cobrados | Ahorro neto |
|---|---|---|---|---|---|---|
| Degradación 0,3 | sola, contra hoy | 143,5 ± 2,8 | 849,7 ± 16,4 | 188,8 ± 1,8 | 354,5 ± 1,5 | 312,2 ± 15,0 |
| Degradación 0,3 | sobre 2 mod. + clasif. | 103,8 ± 1,0 | 614,8 ± 6,2 | 183,8 ± 1,3 | 354,5 ± 1,5 | 79,2 ± 6,1 |
| Fricción u20 r0,3 | sola, contra hoy | 82,9 ± 2,5 | 490,5 ± 14,9 | 164,4 ± 1,7 | 0 | 331,0 ± 14,0 |
| Fricción u20 r0,3 | sobre 2 mod. + clasif. | 38,1 ± 0,6 | 225,5 ± 3,6 | 169,4 ± 1,3 | 0 | 57,9 ± 4,0 |

El ahorro neto suma además unos 2 a 6 miles por menos buenas bajadas e ítems revisados, que no cambian
la lectura. Lo que se ve es que el beneficio baja y el costo de la palanca no: la degradación evita un
28 % menos de nocivas dentro de la combinación, pero su ahorro neto cae un 75 %, porque los 354,5 miles
de los días cobrados y los ~185 miles de legítimas son los mismos en los dos casos.

Texto propuesto para el informe (sección de resultados, después de la tabla de la ronda 2):

> Los efectos de las palancas no se suman. La degradación sola ahorra 312 miles de USD por mes contra la
> situación actual, pero sumada a 2 moderadores y al clasificador ahorra 79. Con la fricción pasa lo
> mismo: 331 sola y 58 en la combinación. La tabla X separa el costo en sus partes y muestra de dónde sale
> la diferencia. Lo que la palanca cuesta no cambia: la degradación cobra 354,5 miles de USD por mes en
> días de cuentas degradadas y hace perder unos 185 miles en impresiones legítimas, esté sola o
> acompañada, y la fricción hace perder unos 165 miles en legítimas. Lo que cambia es cuántas impresiones
> nocivas evita. La degradación evita 143,5 millones por mes cuando actúa sola y 103,8 millones cuando el
> clasificador ya está, y la fricción, 82,9 y 38,1 millones. Con el costo fijo y el beneficio más chico,
> el ahorro neto cae mucho más que el beneficio.
>
> El beneficio baja porque las palancas atacan las mismas impresiones nocivas. En el simulador, los hijos
> de cada generación se multiplican por la fracción que no se removió, por el alcance que deja la
> degradación y por la reducción de la fricción, así que cada palanca actúa sobre lo que dejaron las
> otras. Con el clasificador nuevo, que marca el 90 % de lo nocivo, y dos moderadores sin cola, muchas
> cascadas nocivas se achican antes de llegar a los 20 reenvíos que activan la fricción o de sumar las
> impresiones que recorta la degradación. Con las legítimas no pasa lo mismo, porque el clasificador
> 95/90 casi no baja contenido legítimo: la fricción y la degradación les siguen quitando lo mismo que
> cuando actuaban solas.
>
> Para la decisión, esto implica que el valor de una palanca no se puede leer en la ronda 1, donde cada
> una se probó sola, sino dentro de la combinación en que se la va a usar. Por eso las intensidades se
> volvieron a probar sobre 2 moderadores con el clasificador (sección X). También explica por qué sumar
> la fricción a la recomendada baja poco el costo (de 5.114 a 5.071 miles de USD por mes) y lleva las
> legítimas perdidas al 21,5 %, fuera del tope.

Cambia la recomendación: no. Explica por qué la ronda 1 no alcanzaba para elegir intensidades, que es la
corrección 1.

## 3. Comparación con la evaluación a priori de la parte A

Qué se hizo: se tomaron las predicciones de la sección «Evaluación a priori» del informe de la parte A
(`parte-a/informe-tp3a.md`) y se pusieron al lado de lo que dio la ronda 2 (73 réplicas; 30 para 3
moderadores, que sólo está en la ronda 1). No hizo falta correr nada.

| Lo que se esperaba en la parte A | Lo que dio la simulación |
|---|---|
| Con un moderador, latencia media de 161 min (fila M/M/1 al 99,5 % de ocupación) | 194 min de latencia media (promedio de las 73 réplicas) y 144 de mediana de las réplicas, con el moderador al 92,6 % |
| Con el segundo moderador la cola desaparece y la latencia queda en el piso de 90 min; el tercero no cambia nada | 90,5 min con 2 y 90,4 con 3; el tercero cuesta un sueldo más y da lo mismo (5.712 contra 5.728 miles de USD por mes en la ronda 1) |
| El segundo moderador evita del orden del 2 % de las impresiones nocivas, unos 160 miles de USD por mes contra 15,84 de sueldo | evita el 3,5 % (de 983,6 a 948,9 millones), 205 miles de USD por mes antes del sueldo; el costo total baja 174 miles |
| Con 5 % más de volumen un moderador no alcanza y la cola crece sin límite | en 12 % de los meses simulados con un moderador la latencia mediana pasa de 175 min, y en 5 de 73 pasa de 250 (ver corrección 7) |
| Hay un techo que ninguna moderación resuelve: el 26 % de las impresiones nocivas es de la publicación original | 2 moderadores + clasificador 95/90 baja las nocivas sólo un 11,6 %; para bajar más hace falta tocar el alcance o la propagación |
| La fricción debería rendir mucho sobre las campañas (R ≈ 0,977), pero frena también a las legítimas grandes: con una reducción del 10 %, les corta casi el 60 % de lo que generan después del umbral | la tensión apareció: con umbral 5 la fricción baja las nocivas entre 22 % y 33 %, pero pierde entre 29 % y 40 % de las legítimas; sólo el umbral 20 con reducción 0,3 entró en el tope |
| Los BROADCASTER generan el 69 % de las impresiones nocivas y son todos verificados | la degradación 0,3 sola evita el 14,6 % de las nocivas, más que la fricción (8,4 %) y que el segundo moderador (3,5 %) |

Texto propuesto (puede ir como tabla en el anexo, con este párrafo en el cuerpo):

> La simulación confirmó lo que la evaluación a priori esperaba de la moderación: todo el efecto está en
> el segundo moderador, que lleva la latencia al piso de 90 minutos, y el tercero no agrega nada. El
> segundo moderador evita más de lo esperado, el 3,5 % de las impresiones nocivas contra el 2 % estimado.
> La fila M/M/1 suponía un volumen constante, y en el simulador la carga sube a la tarde, la cola se arma
> en esas horas y una publicación puede volver a moderarse en cada generación, así que con un solo
> moderador hay más espera de la que daba la fórmula, y más daño que el segundo evita. Lo mismo explica que
> la situación actual sea frágil en la simulación, como se había anticipado: algunos meses la cola no
> se vacía (sección X).
>
> La diferencia más grande está en la fricción. El a priori la esperaba fuerte contra las campañas
> coordinadas, con la fórmula 1/(1 − R), que supone el mismo R en todas las generaciones. En los datos los
> hijos por evento bajan con la generación, así que pocas cascadas llegan a los umbrales y la fricción
> rinde menos de lo que daba la fórmula. Sí se confirmó la tensión que la evaluación anticipaba: con
> umbrales bajos la fricción frena casi tanto contenido legítimo como nocivo y queda fuera del tope.
> La degradación, que el a priori no cuantificó, resultó la palanca que más impresiones nocivas evita,
> porque el daño se concentra en las cuentas grandes.

Cambia la recomendación: no.

## 4. Un escenario con más volumen, y nombres distintos para los dos «conservador»

Qué se hizo: se corrió el volumen ×1,1, simétrico al ×0,9, con 73 réplicas, para hoy, la recomendada de la
entrega (degradación 0,3), la nueva (degradación 0,40) y 2 mod. + fricción + clasif.
(`correcciones_final.py volumen`, `resultados/final/sensibilidad/volumen_1.1/`). 2 mod. + clasif. sin
tercera palanca no se corrió, porque nunca estuvo cerca de las primeras.

| Volumen ×1,1, 73 réplicas | Costo (miles USD/mes) | Legítimas perdidas | Latencia mediana (min) | Peor episodio: cola máxima (máximo de las réplicas) |
|---|---|---|---|---|
| Hoy | 6.881 ± 25 | — | 1.880 | 8.672 |
| 2 mod. + clasif. + degradación 0,40 | 5.557 ± 17 | 16,2 % ± 0,1 (fuera del tope) | 91,6 | 259 |
| 2 mod. + clasif. + degradación 0,3 | 5.665 ± 17 | 13,7 % ± 0,1 | 91,8 | 288 |
| 2 mod. + clasif. + fricción | 5.692 ± 19 | 12,6 % ± 0,1 | 92,3 | 326 |

La degradación 0,3 le gana a la fricción por 26,3 ± 6,8 miles de USD por mes (73 réplicas apareadas,
contra 21,3 ± 6,3 en la base).

Lo que muestra:

- Con un 10 % más de volumen, un moderador colapsa en todos los meses: la latencia mediana pasa a 1.880
  minutos (31 horas), la cola promedio a 3.280 ítems y el costo de hoy sube de 5.885 a 6.881 miles de USD
  por mes. Es lo que la evaluación a priori de la parte A anticipaba con un 5 % más.
- Con dos moderadores no pasa nada parecido: la latencia queda en el piso y la cola máxima del peor
  episodio, en 259 a 326 ítems.
- La degradación 0,40 pasa el tope, con 16,2 % de legítimas perdidas. Pero ese salto viene casi entero de la
  base de comparación y no de la alternativa. Con el volumen ×1,1, las impresiones legítimas de las tres
  alternativas crecen exactamente ×1,10, y las de hoy crecen ×1,125: con la cola colapsada, el contenido
  legítimo marcado por error se baja mucho más tarde y se sirve más. Las legítimas perdidas se miden contra
  hoy, así que una base colapsada las infla en todas las alternativas: la degradación 0,3 pasa de 11,7 % a
  13,7 % por la misma razón. Si hoy creciera ×1,10 como las demás, la degradación 0,40 perdería el 14,5 %.

Nombres. La consigna pide «al menos un escenario conservador, uno intermedio y uno pesimista». Se
propone dejar esos tres nombres sólo para el costo de la impresión nociva (tabla 8: 0,0011, 0,0059 y 0,098
USD), que es la decisión 10 del grupo, y nombrar las condiciones de volumen y de campañas por lo que
mueven:

| Hoy en el informe | Propuesto |
|---|---|
| Volumen ×0,9 (conservador) | Volumen bajo (×0,9) |
| (no estaba) | Volumen alto (×1,1) |
| Campañas con R 0,99 (pesimista) | Campañas más fuertes (R medio 0,99) |
| Costo de la impresión nociva: conservador, intermedio, pesimista | sin cambios |

Texto propuesto (reemplaza la oración «Dos son escenarios: un volumen 10 % menor (conservador) y campañas
coordinadas con un R medio de 0,99 (pesimista)» de la sección 3.3):

> Tres de las condiciones mueven la carga del sistema: un volumen un 10 % menor, uno un 10 % mayor y campañas
> coordinadas más fuertes, con un R medio de 0,99. Los nombres conservador, intermedio y pesimista se reservan
> para el costo de la impresión nociva (tabla 8). Con el volumen alto, un solo moderador colapsa: la latencia
> mediana de la situación actual pasa a 31 horas y la cola, a 3.280 ítems en promedio. Las alternativas con
> dos moderadores mantienen la latencia en el piso de 90 minutos. La más barata dentro del tope sigue siendo
> 2 moderadores + clasificador + degradación, y le gana a la fricción por 26 miles de USD por mes.

Cambia la recomendación: depende de cómo se lea el tope (ver al final, «Lo que tiene que decidir el
grupo»). Con el tope medido contra la situación actual en la misma condición, como en la entrega, con
volumen alto la degradación 0,40 queda afuera y gana la 0,3.

## 5. La sensibilidad con N = 73

Qué se hizo: las condiciones de la tabla 10 se están volviendo a correr con 73 réplicas. A las 30 de la
entrega (semillas 100 a 129, que se copian de `resultados/sensibilidad/` sin tocar los originales) se suman
las semillas 130 a 172 de hoy, de la degradación 0,3 y de la fricción, y la degradación 0,40 se corre con
las 73. 2 mod. + clasif. sin tercera palanca queda con las 30 de la entrega, porque nunca estuvo cerca de
las primeras. Las condiciones van en orden de cuánto pueden mover la decisión: primero la del empate
(remoción ×0,5), después la que cambia la ganadora (revisión de 40 s) y la que más sube las legítimas
perdidas (campañas) (`correcciones_final.py sensibilidad`, `analisis_final.py sensibilidad`,
`resultados/final/sensibilidad_resumen.csv` y `sensibilidad_pares.csv`).

Estado al cerrar este archivo (jueves 3/12, 22:50 de Argentina): terminaron la base, el volumen alto
(corrección 4), la remoción ×0,5, la revisión de 40 s y las campañas. Siguen corriendo, en este orden,
volumen bajo, remoción ×1,5, revisión de 10 s y demora en mezcla; terminan cerca de la 1 de la madrugada del
viernes 4/12. Para completar la tabla, desde `parte-c/`: `../.venv/bin/python analisis_final.py
sensibilidad`. Mientras tanto, para esas cuatro va el número de la entrega, con 30 réplicas.

Diferencias apareadas de costo en miles de USD por mes, IC 95 % sin corrección; legítimas perdidas de la
degradación 0,40, media ± IC:

| Condición | Fricción − degradación 0,3, con 30 (entrega) | Fricción − degradación 0,3, con 73 | Degradación 0,40: legítimas perdidas | Más barata dentro del tope |
|---|---|---|---|---|
| Base | 20,7 ± 9,5 | 21,3 ± 6,3 | 14,3 % ± 0,1 | degradación 0,40 |
| Volumen alto (×1,1), nueva | — | 26,3 ± 6,8 | 16,2 % ± 0,1, fuera | degradación 0,3 |
| Remoción ×0,5 | 7,3 ± 10,1 | 7,2 ± 7,4, empate | 15,2 % ± 0,1, fuera | degradación 0,3 o fricción (empatan) |
| Revisión de 40 s | −112,3 ± 12,1 | −114,6 ± 8,4 | 15,8 % ± 0,1, fuera | fricción |
| Campañas más fuertes (R 0,99) | 37,8 ± 10,7 | 37,4 ± 6,6 | 16,2 % ± 0,2, fuera | degradación 0,3 |
| Volumen bajo (×0,9) | 14,1 ± 8,1 | corriendo | corriendo | degradación 0,3 (con 30) |
| Remoción ×1,5 | 23,8 ± 8,4 | corriendo | corriendo | degradación 0,3 (con 30) |
| Revisión de 10 s | 19,1 ± 9,2 | corriendo | corriendo | degradación 0,3 (con 30) |
| Demora entre generaciones en mezcla | 23,7 ± 9,4 | corriendo | corriendo | degradación 0,3 (con 30) |

Lo que muestra:

- Con 73 réplicas el empate de la remoción ×0,5 se mantiene: el intervalo se achica de ±10,1 a ±7,4, pero
  sigue tocando el cero. No se debía a las pocas réplicas. Con la mitad de remoción, la fricción y la
  degradación cuestan lo mismo.
- Con revisión de 40 segundos se confirma el cambio de ganadora: la fricción le gana a la degradación 0,3 por
  114,6 ± 8,4. En esa condición tampoco alcanzan dos moderadores: la latencia mediana pasa de 7.000 minutos
  en las tres alternativas.
- La degradación 0,40 pasa el tope en todas las condiciones adversas que terminaron, por entre 0,2 y 1,2
  puntos. En todas, buena parte de la suba viene de la base: la situación actual colapsa o baja menos
  contenido legítimo por error, y sus impresiones legítimas crecen más que las de las alternativas (×1,125
  contra ×1,10 con volumen alto; ×1,049 contra ×1,025 con campañas; ×1,026 contra ×1,007 con revisión de
  40 s; ×1,015 contra ×1,004 con remoción ×0,5). La degradación 0,3 queda dentro del tope en todas.

Texto propuesto (reemplaza el título y el párrafo de la tabla 10):

> Tabla 10. Alternativa más barata dentro del tope en cada condición, con 73 réplicas.
>
> Con 73 réplicas, la degradación sigue ganándole a la fricción en las condiciones base, con volumen alto y
> con campañas más fuertes. Con la remoción a la mitad, la diferencia, 7,2 ± 7,4
> miles de USD por mes, sigue conteniendo el cero: el empate no se debía a las pocas réplicas. Con una
> revisión de 40 segundos por ítem cambia el orden: la fricción cuesta 114,6 miles de USD menos por mes. La
> intensidad de la degradación que conviene depende de la condición: 0,40 es la más barata dentro del tope
> en el caso base, pero en las condiciones adversas pierde entre el 15,2 % y el 16,2 % de las impresiones
> legítimas, mientras que 0,3 queda siempre dentro.

Cambia la recomendación: refuerza que la combinación es la correcta y que la intensidad tiene que quedar
por debajo de 0,40 si se quiere que la recomendación aguante las condiciones adversas. Ver «Lo que tiene
que decidir el grupo».

## 6. Gráficos de la evolución de las variables de referencia y de estado

Qué se hizo: se corrieron 30 réplicas de un mes (semillas 100 a 129) de hoy, de la recomendada de la
entrega (2 mod. + clasif. + degradación 0,3) y de la nueva (degradación 0,40, corrección 1), guardando
hora por hora la cola de moderación, la ocupación de los moderadores y las publicaciones vivas (promedio
ponderado por tiempo de cada hora y máximo dentro de la hora), y día por día las impresiones nocivas
servidas (`correcciones_final.py evolucion`, `resultados/final/evolucion/`). Las semillas son las mismas
que en los experimentos, así que cada réplica es la misma que en la ronda 2.

Figuras (en `figuras-final/`, letra de 11 a 13 puntos):

- `f3_nocivas_por_dia.png`: impresiones nocivas por día, promedio y máximo de las réplicas, hoy contra la
  recomendada, con los fines de semana sombreados.
- `f4_estado_por_hora.png`: tres paneles, cola, ocupación y publicaciones vivas hora por hora, con el
  promedio y el máximo de las réplicas.

El mes medido empieza un miércoles, porque la corrida arranca un lunes y descarta dos días de
calentamiento.

| 30 réplicas | Hoy | Recomendada (degradación 0,40) |
|---|---|---|
| Impresiones nocivas por día, promedio | 32,9 millones | 24,8 millones |
| Peor día de todas las réplicas | 46,5 millones | 35,3 millones |
| Cola: máximo en una hora | 1.499 ítems | 151 ítems |
| Horas con más de 500 ítems en cola (sobre todas las horas de todas las réplicas) | 11,1 % | 0 % |
| Horas con los moderadores al 100 % | 73,6 % | 2,5 % |
| Publicaciones vivas, máximo | 360 | 296 |

Los percentiles y el peor episodio que ya calculaba el simulador, promedio de las réplicas y, entre
paréntesis, el máximo (`analisis_final.py percentiles`, `resultados/final/percentiles.csv`; hoy y la
degradación 0,3 con las 73 réplicas de la ronda 2, la degradación 0,40 con las 30 del barrido):

| | Hoy | 2 mod. + clasif. + degradación 0,3 | ídem con 0,40 |
|---|---|---|---|
| Latencia: mediana del mes (min) | 159 (481) | 91 (91) | 91 (91) |
| Latencia: p90 del mes (min) | 353 (767) | 97 (99) | 96 (97) |
| Tamaño de cascada p90 / p99 / máximo | 31 / 64 / 145 (187) | 27 / 59 / 142 (187) | 26 / 59 / 141 (164) |
| Ocupación media | 93 % (98 %) | 61 % (62 %) | 59 % (60 %) |
| Ocupación de la hora pico / de la hora valle | 100 % / 75 % | 80 % / 33 % | 78 % / 32 % |
| Cola media (ítems) | 168 (628) | 3 (5) | 2 (4) |
| Peor episodio de 24 h: cola media | 595 (1.311) | 15 (58) | 12 (30) |
| Peor episodio de 24 h: cola máxima | 756 (1.499) | 78 (222) | 70 (151) |
| Peor episodio de 24 h: ocupación | 100 % | 74 % (84 %) | 73 % (82 %) |
| Peor episodio de 24 h: publicaciones vivas máximas | 288 (334) | 267 (306) | 262 (289) |

La latencia mediana de hoy en esta tabla es el promedio de las réplicas (159); la mediana de las réplicas
es 144 (ver corrección 7).

Texto propuesto (en resultados, con la figura del estado hora por hora; la de nocivas por día puede ir al
anexo):

> La figura X muestra cómo evolucionan las variables de estado dentro del mes, hora por hora, con el promedio
> de 30 réplicas y el máximo entre ellas. Con un moderador, la cola se arma los fines de semana, cuando se
> publica un 18 % más, y baja de a poco durante la semana: el promedio llega a unos 600 ítems los sábados y
> domingos, y en la peor réplica a 1.499. El moderador está ocupado al 100 % en el 74 % de las horas. Con la
> alternativa recomendada la cola nunca pasa de 151 ítems y en promedio tiene 2; los dos moderadores trabajan
> al 59 % en promedio y al 78 % en la hora pico, y llegan al 100 % sólo en el 2,5 % de las horas. En el peor
> episodio del mes, las 24 horas con más cola, hoy tiene 595 ítems esperando en promedio y la recomendada,
> 12. El consumo de recursos queda acotado.
>
> Las impresiones nocivas también suben los fines de semana, en las dos alternativas, porque hay más
> publicaciones. La recomendada sirve 24,8 millones por día contra 32,9 de hoy, y su peor día, 35,3 millones,
> queda por debajo de un sábado o domingo promedio de hoy.

Cambia la recomendación: no. Muestra que con 2 moderadores la cola queda acotada también en el peor
episodio, que es lo que pedía el tutor.

## 7. La situación actual, calibrada con más réplicas

Qué se hizo: se corrió hoy (1 moderador) con 40 réplicas de un mes, con 2 días de calentamiento, en cinco
escalas: 55,5, 56, 56,5, 57 y 57,3 (`correcciones_final.py calibracion`, 200 réplicas, 30 minutos con 8
procesos). Las semillas son las 100 a 139, las mismas de los experimentos: las 40 de 57,3 dan exactamente
lo mismo que las réplicas de hoy de la ronda 1, columna por columna. Además se usaron las 73 réplicas de
hoy de la ronda 2. En los datos se midió la latencia mediana de cada bloque de 30 días, para tener contra
qué comparar la variación entre meses.

La regla para decidir se escribió con 55,5 y 56 terminadas y antes de ver las otras tres (queda en
`resultados/final/calibracion.log`): se mantiene 57,3 si los 139 minutos observados caen en el IC 95 % de
la mediana de las latencias medianas mensuales y si los meses desbordados no cambian la comparación entre
finalistas; si no, se pasa a la escala cuya mediana quede más cerca de 139.

Datos: latencia mediana 139,0 min y p90 353,2. Por bloque de 30 días, la mediana va de 134,9 a 142,0
(140,6; 138,7; 139,4; 142,0; 134,9; 137,6), y por semana, de 130,5 a 147,3.

| Escala | Réplicas | Mediana de las latencias medianas (min) | IC 95 % de esa mediana | Media | Desvío entre meses | Meses de más de 175 min | p90 de latencia (mediana de las réplicas) | Ocupación |
|---|---|---|---|---|---|---|---|---|
| 55,5 | 40 | 113,1 | 111 a 116 | 114,2 | 6,2 | 0 % | 246 | 88,5 % |
| 56,0 | 40 | 119,7 | 116 a 124 | 120,7 | 10,3 | 0 % | 280 | 89,6 % |
| 56,5 | 40 | 127,0 | 122 a 131 | 131,1 | 21,7 | 5 % | 305 | 90,7 % |
| 57,0 | 40 | 138,9 | 132 a 142 | 149,1 | 48,8 | 10 % | 329 | 91,9 % |
| 57,3 | 40 | 146,0 | 138 a 153 | 165,3 | 70,8 | 12 % | 347 | 92,7 % |
| 57,3 (hoy de la ronda 2) | 73 | 144,2 | 138 a 150 | 159,3 | 57,9 | 12 % | 340 | 92,6 % |

El IC de la mediana sale de los estadísticos de orden (binomial con p = 0,5), sin suponer normalidad,
porque la distribución de los meses tiene una cola larga.

Figura: `figuras-final/f1_calibracion_escala.png` (cajas por escala, en escala logarítmica, con la franja
de los 6 meses observados).

Qué pasa con los meses desbordados, en las 73 réplicas de la ronda 2 (9 de ellas pasan de 175 min):

| | Meses normales (64) | Meses desbordados (9) |
|---|---|---|
| Costo de hoy (miles USD/mes) | 5.858,5 | 6.069,7 |
| Nocivas de hoy (millones/mes) | 979,2 | 1.014,6 |
| Ahorro de 2 mod. + degradación + clasif. contra hoy | 754,0 | 891,1 |
| Legítimas perdidas de esa alternativa | 11,6 % | 12,5 % |
| Fricción menos degradación (las dos con 2 mod. + clasif.) | 21,1 ± 6,5 | 22,9 ± 25,2 |

Decisión: se mantiene la escala 57,3, y no hace falta volver a correr nada. Los 139 minutos caen en el IC
de la mediana con las 73 réplicas (138 a 150) y con las 40 nuevas (138 a 153), y es la escala cuyo p90 queda
más cerca del observado. La escala 57 da una mediana más cercana (138,9) pero un p90 de 329 y la misma
inestabilidad (10 % de meses desbordados contra 12 %); cambiar a 57 movería el volumen un 0,5 % y obligaría a
correr todo de nuevo sin arreglar el problema. Las escalas más bajas son estables, pero subestiman la cola:
con 56 la mediana queda en 120 minutos y el p90 en 280, es decir que representan una situación actual con
30 minutos de espera por encima del piso de 90, en lugar de los 49 observados.

Lo que el tutor señala es real y queda como limitación declarada: ninguna escala reproduce a la vez el
nivel y la estabilidad de los datos. En cuanto la mediana se acerca a 139, entre el 10 % y el 12 % de los
meses simulados se desborda, mientras que en los datos ningún bloque de 30 días pasa de 142. El modelo tiene
una sola cola FIFO y ningún mecanismo de ajuste cuando se acumula trabajo (horas extra, triage, priorizar),
y la operación real seguramente lo tiene. Los meses desbordados encarecen la situación actual: el ahorro de
la recomendada contra hoy queda inflado en unos 17 miles de USD por mes en promedio (9/73 de 137 miles), un
2 % de 771, y las legítimas perdidas, en 0,1 punto. La comparación entre las finalistas no cambia, porque
todas tienen 2 moderadores, no forman cola, y la diferencia entre fricción y degradación es la misma en los
meses normales que en el total.

Texto propuesto (en la validación del simulador, donde hoy dice que la escala se calibró con 4 semillas):

> La escala se calibró con 40 réplicas por valor, entre 55,5 y 57,3. Con 57,3, la mediana de las latencias
> medianas de cada mes es de 146 minutos, con un intervalo del 95 % de 138 a 153 que contiene los 139
> observados, y el percentil 90 de la latencia es de 347 minutos contra 353. Con escalas más bajas los meses
> son estables pero la latencia queda corta: 120 minutos con la escala 56. El modelo no reproduce a la vez
> el nivel y la estabilidad de los datos. En la muestra, la latencia mediana de cada bloque de 30 días va de
> 135 a 142 minutos; en el simulador, con la escala elegida, el 12 % de los meses supera los 175 minutos,
> porque un solo moderador trabaja al 93 % de su capacidad y la cola no tiene ningún mecanismo que la
> descomprima. Esos meses encarecen la situación actual, y con ella el ahorro de todas las alternativas
> contra hoy, en un 2 %. No cambian la comparación entre las alternativas finalistas, que tienen dos
> moderadores y no forman cola: la diferencia de costo entre las dos más baratas es de 21,1 miles de USD por
> mes en los meses normales y de 21,3 en el total.

Cambia la recomendación: no. Cambia un número que el informe muestra: donde dice que la latencia de hoy es
de 174 min (ronda 1) o 159 (ronda 2), conviene informar la mediana de las réplicas (149 y 144) y aclarar que
la media la arrastran los meses desbordados.

## 8. Qué pasa con la recomendación si el modelo genera menos cascadas grandes

Qué se hizo: no se corrió una condición nueva, porque ningún parámetro agranda sólo la cola de cascadas
sin mover todo lo demás (habría que recalibrar la propagación y validar de nuevo). Se midió en los datos y
en el simulador cuánta propagación ocurre después del reenvío 20 de cada cascada, que es donde actúa la
fricción, y qué tiene esa cola, y se calculó qué le pasa a la comparación entre fricción y degradación si
el modelo la subestima (`analisis_final.py cascadas`; los tamaños simulados salen de las 30 réplicas de hoy
de la corrección 6).

| | Datos (4.986 cascadas sin las cortadas en 500) | Simulado (hoy, 30 réplicas) |
|---|---|---|
| Tamaño p99 | 151 | 64 |
| Eventos que ocurren después del reenvío 20 de su cascada | 50,1 % | 27,3 % |
| Proporción de nocivas entre esos eventos | 38,8 % (40,1 % en todos los eventos) | el tema no cambia la propagación en el modelo |
| Parte de las impresiones que llega después del reenvío 20 | nocivas 39,3 %, legítimas 40,1 % | |

La subestimación es grande: en los datos, la mitad de la propagación ocurre después del reenvío 20, y en
el simulador, poco más de un cuarto. El cociente es 1,83. Pero la tabla muestra también que esa cola no es
más nociva que el resto: tiene la misma proporción de contenido nocivo y concentra la misma parte de las
impresiones nocivas que de las legítimas. Por eso, si el modelo la subestima, subestima en la misma
proporción las dos cosas que hace la fricción: las impresiones nocivas que evita y las legítimas que hace
perder.

La cuenta, con los números de la ronda 2 sobre 2 moderadores + clasificador y suponiendo que la
subestimación multiplica por un mismo factor k el beneficio y la pérdida de la fricción:

- La fricción (u20, r0,3) ahorra 57,9 miles de USD por mes netos y gasta 12,5 puntos del tope (de −1,8 % a
  10,7 % de legítimas perdidas). La degradación 0,3 ahorra 79,2 y gasta 13,5 puntos. La diferencia, 21,3,
  es la de la comparación apareada.
- Con k = 1,37 la fricción empataría con la degradación 0,3, pero ya con k = 1,34 pasaría el tope. Con el
  k medido, 1,83, la fricción u20 r0,3 perdería alrededor del 21 % de las legítimas y habría que bajarle la
  reducción para que entre.
- Lo que no cambia con k es cuánto ahorra cada palanca por punto de tope que gasta, porque el beneficio y la
  pérdida crecen juntos. Con el tope como restricción, esa es la medida que decide (corrección 1). Al
  aumentar la intensidad sobre la combinación, la degradación ahorra entre 36 y 40 miles de USD por mes por
  cada punto de legítimas perdidas, y la fricción, unos 22 a 23. Para que la fricción la alcanzara, su
  beneficio tendría que crecer entre un 55 % y un 80 % más que su pérdida, es decir, que la cola grande fuera
  bastante más nociva que el resto, y en los datos no lo es.
- Con la intensidad nueva de la corrección 1 la distancia es mayor. Sobre 2 mod. + clasif., la degradación
  0,40 ahorra 175,4 ± 6,9 miles de USD por mes y la fricción u20 r0,3, 57,9: harían falta k = 3,0 para
  empatar, contra el 1,83 medido, y con ese k la fricción ya estaría muy por encima del tope.
- La degradación también actúa sobre las cascadas grandes, porque recorta el alcance de las publicaciones de
  BROADCASTER y CREATOR, que originan las más grandes. Si la cola está subestimada, la degradación también
  rinde más de lo simulado, así que la cuenta de arriba favorece a la fricción.

Texto propuesto (en las limitaciones o en la recomendación):

> El modelo genera menos cascadas grandes que los datos: el percentil 99 del tamaño queda en 64 eventos contra
> 151, y la parte de la propagación que ocurre después del reenvío 20, donde actúa la fricción, es del 27 %
> contra el 50 % observado. Eso subestima el efecto de la fricción, pero de los dos lados: en los datos, la
> proporción de contenido nocivo después del reenvío 20 es la misma que en el total (38,8 % contra 40,1 %), así
> que la fricción evitaría más impresiones nocivas y también haría perder más legítimas, en la misma proporción.
> Con el tope del 15 % como restricción, lo que decide entre las palancas es cuánto ahorra cada una por punto de
> legítimas perdidas, y eso no cambia con el tamaño de la cola: sobre 2 moderadores y el clasificador, la
> degradación ahorra entre 36 y 40 miles de USD por mes por punto y la fricción entre 22 y 23. La recomendación
> se mantiene. Lo que sí cambia es el ahorro absoluto de la fricción, que está subestimado, y su intensidad: con
> la cola real, la fricción con reducción 0,3 probablemente pasaría el tope.

Cambia la recomendación: no. La conclusión depende de un supuesto, que la subestimación afecta por igual a
nocivas y legítimas; es lo que muestran los datos, pero no se verificó con una corrida que agrande la cola.
Los 36 a 40 y 22 a 23 miles por punto salen del barrido de la corrección 1 (30 réplicas por intensidad).

## 9. El código en Windows

Qué se cambió:

- `simulador.ipynb`, celda 1 (etiqueta `modelo`): un parámetro `PROCESOS` y una función `mapear(f,
  tareas, procesos)`. Si `PROCESOS` es 1 corre en serie con un `for`; si es mayor, usa `mp.Pool` con el
  contexto por defecto del sistema, sin `get_context("fork")`. En Windows `PROCESOS` vale 1, porque ahí el
  contexto por defecto es `spawn` y los procesos hijos no encuentran las funciones definidas adentro de un
  notebook. En Linux y Mac vale 4. Se puede cambiar a mano.
- `simulador.ipynb`, celda 22, `experimentos.ipynb`, celda 3 (`correr_ronda`) y `cuentas_grandes.py`
  usan `mapear`. Ya no queda ningún `get_context("fork")` en el repo.

Cómo se verificó, con corridas de un día (3/12/2026):

- `correr_ronda` con `PROCESOS = 1` y con `PROCESOS = 2` da exactamente las mismas columnas réplica a
  réplica (semillas 100 y 101, hoy y 2 moderadores). Las nocivas del día 1 de la semilla 100 dan
  33.502.223,6, igual que antes del cambio.
- Forzando `spawn`, que es lo que usa Windows, con `PROCESOS = 1` la ronda corre sin error.
- `analisis_ronda2.py` reproduce la tabla de la ronda 2 sin cambios (el CSV resumen queda igual).
- Al final se volvieron a ejecutar los dos notebooks enteros (ver el estado al pie).

Texto para el informe: no hace falta. Si se quiere, en la tabla 3 (dificultades) una fila: «El código
usaba el contexto fork de multiprocessing, que no existe en Windows. Se pasó al contexto por defecto y a
un parámetro PROCESOS; con 1, las réplicas corren en serie».

## 10. Efectos del diseño factorial

Qué se hizo: con las 12 combinaciones de la ronda 2 (73 réplicas apareadas) se estimaron los efectos
principales y las interacciones. El clasificador nuevo nunca va con un solo moderador, así que el diseño
completo de 2⁴ no existe; se armaron dos factoriales 2³ completos que sí están:

- A, sin el clasificador nuevo: moderadores (1 o 2), fricción (no o u20 r0,3) y degradación (no o 0,3).
  Son hoy, dg, fr, fr+dg, c2, c2+dg, c2+fr y c2+fr+dg.
- B, con 2 moderadores: fricción, degradación y clasificador (actual o 95/90). Son c2, c2+dg, c2+fr,
  c2+fr+dg, c2+cl, c2+dg+cl, c2+fr+cl y c2+fr+dg+cl.

El efecto es el promedio de la respuesta con el factor prendido menos el promedio con el factor apagado
(contraste sobre 4), calculado réplica por réplica, con IC 95 % sobre las 73
(`analisis_final.py factorial`, `resultados/final/factorial.csv`). Una interacción positiva en el costo
quiere decir que el ahorro de una palanca se achica cuando la otra está prendida.

| Diseño | Efecto | Costo (miles USD/mes) | Nocivas (millones/mes) | Legítimas perdidas (puntos) |
|---|---|---|---|---|
| A | 2 moderadores | −56,1 ± 4,0 | −13,1 ± 0,7 | 0,5 ± 0,0 |
| A | fricción | −210,1 ± 5,9 | −58,2 ± 1,0 | 10,2 ± 0,1 |
| A | degradación | −189,4 ± 7,3 | −118,6 ± 1,3 | 12,0 ± 0,1 |
| A | moderadores × fricción | 42,9 ± 3,4 | 7,9 ± 0,6 | −0,3 ± 0,0 |
| A | moderadores × degradación | 44,8 ± 3,3 | 8,2 ± 0,6 | −0,3 ± 0,0 |
| A | fricción × degradación | 48,0 ± 3,4 | 11,2 ± 0,6 | −1,4 ± 0,0 |
| A | las tres | −30,0 ± 3,0 | −5,5 ± 0,6 | 0,2 ± 0,0 |
| B | fricción | −108,7 ± 3,9 | −42,0 ± 0,6 | 10,5 ± 0,1 |
| B | degradación | −108,0 ± 5,9 | −105,0 ± 1,0 | 12,0 ± 0,1 |
| B | clasificador 95/90 | −417,7 ± 4,6 | −64,9 ± 0,8 | −2,1 ± 0,0 |
| B | fricción × degradación | 12,8 ± 0,9 | 5,0 ± 0,2 | −1,3 ± 0,0 |
| B | fricción × clasificador | 58,5 ± 1,6 | 8,3 ± 0,3 | 0,6 ± 0,0 |
| B | degradación × clasificador | 36,6 ± 0,9 | 5,5 ± 0,2 | 0,2 ± 0,0 |
| B | las tres | −5,1 ± 0,5 | −0,7 ± 0,1 | −0,1 ± 0,0 |

Texto propuesto:

> Con las 12 combinaciones se estimaron los efectos de un diseño factorial. Como el clasificador nuevo no
> se probó con un solo moderador, se usaron dos diseños 2³ completos: uno sin el clasificador nuevo
> (moderadores, fricción y degradación) y otro con 2 moderadores (fricción, degradación y clasificador).
> Con 2 moderadores, el clasificador 95/90 es la palanca de mayor efecto: baja el costo en 418 miles de
> USD por mes y es la única que además recupera impresiones legítimas (2,1 puntos). La fricción y la
> degradación bajan el costo lo mismo, unos 108 miles cada una, pero de maneras distintas: la degradación
> evita 105 millones de impresiones nocivas por mes y la fricción 42, a cambio de 12,0 y 10,5 puntos de
> legítimas perdidas.
>
> Todas las interacciones dobles son positivas en el costo, es decir que el ahorro de cada palanca se
> achica cuando otra está prendida. La más grande es la de la fricción con el clasificador (59 miles), del
> mismo orden que el efecto principal de la fricción: con el clasificador puesto, la fricción ahorra en
> promedio 50 miles por mes en lugar de 167. Es la misma razón de la sección X: las palancas recortan las
> mismas impresiones nocivas. Por eso la elección se hizo comparando las combinaciones y no sumando los
> efectos de cada palanca sola.

Cambia la recomendación: no. Confirma que la degradación es la segunda palanca que más baja el costo
después del clasificador, con el mismo efecto que la fricción pero evitando más del doble de nocivas.

## 11. El informe

- Figura 4 (nocivas contra legítimas perdidas): la genera `analisis_ronda2.py`. Se reescribió el bloque
  de la figura: cada etiqueta va en una posición fija con una línea guía al punto, la letra pasa de 8 a 11
  puntos y el eje x llega a 41 para que la etiqueta más larga no se salga del marco. «Fricción +
  degradación» y «2 mod. + fricción + degradación», que caen casi en el mismo punto, quedan una arriba y
  otra abajo. Está en `figuras/c4_nocivas_vs_legitimas.png`; hay que reemplazarla en el Google Doc.
- Pendiente del Google Doc, que no se tocó:
  - Insertar el índice (en Google Docs: Insertar → Índice), después de la carátula.
  - Sacar las negritas del medio del texto (moderadores, fricción, degradación, clasificador). Dejar la
    negrita sólo en la recomendación del recuadro inicial.
  - Reemplazar la figura 4 por la nueva.
  - Cambiar los nombres de los escenarios como dice la corrección 4.

## Lo que tiene que decidir el grupo

1. La intensidad de la degradación. 0,40 ahorra 96 miles de USD por mes contra la 0,3 y deja 0,7 puntos de
   margen hasta el tope; 0,42 ahorra 113 y deja 0,3; 0,3 deja 3,3 puntos y es la única que entra en el tope
   en todas las condiciones que terminaron (ver correcciones 4 y 5). Una forma de presentarlo: la intensidad
   es una perilla, 0,40 con la carga de hoy y 0,3 si sube el volumen, la carga de revisión o las campañas.
2. Contra qué se mide el tope cuando la situación actual colapsa. Con volumen ×1,1 un moderador no da abasto,
   hoy sirve más contenido legítimo (lo baja tarde) y eso infla las legítimas perdidas de todas las
   alternativas. Medido como en la entrega, la 0,40 pasa el tope; medido contra hoy escalado igual que las
   alternativas, no.
3. Si se acepta mantener la escala 57,3 con la limitación declarada (corrección 7). Cambiarla a 57 no arregla
   la inestabilidad y obliga a correr todo de nuevo.
4. Los nombres de las condiciones (corrección 4).
5. Qué textos de este archivo entran al informe y quién los redacta. Están escritos para pegar, en tercera
   persona y sin negritas, pero la regla del grupo es que la recomendación y las conclusiones son suyas.

## Pendientes

- El Google Doc del informe no se tocó: falta el índice, sacar las negritas del medio del texto, reemplazar
  la figura 4, sumar las figuras nuevas (calibración, intensidad, evolución) y los textos de cada corrección,
  y actualizar la recomendación si el grupo elige 0,40.
- Los CSV de resultados están en `.gitignore`, como los de las rondas de la entrega: quedan sólo en esta
  máquina, en `resultados/final/`. En el repo están el código, los logs, las figuras y este archivo.
  Reproducir todo lleva unas cinco horas con 8 procesos (`experimentos.ipynb`, última celda).
- La rama `correcciones-final` no está pusheada.
- La sensibilidad con N = 73 de volumen bajo, remoción ×1,5, revisión de 10 s y demora en mezcla sigue
  corriendo en esta máquina (termina cerca de la 1 del viernes 4/12). Después: `../.venv/bin/python
  analisis_final.py sensibilidad` y completar la tabla de la corrección 5. La cola de corridas no está en
  el repo; si se corta, se relanza con `../.venv/bin/python correcciones_final.py sensibilidad 8` y retoma.
