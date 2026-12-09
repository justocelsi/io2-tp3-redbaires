---
title: "RedBaires: qué combinación de medidas contiene la difusión de publicaciones nocivas al menor costo"
subtitle: "Informe final del trabajo práctico de simulación"
author:
  - "11.87 Investigación de Operaciones II · Instituto Tecnológico de Buenos Aires · Segundo cuatrimestre de 2026"
  - "Grupo 05: Justo Conrado Celsi (65548), Ian Erlij (62736) y Gonzalo Ian Haro (65811)"
  - "Tutor: Matías Premio Prado"
date: "22 de diciembre de 2026"
---

# Objetivo

El objetivo es determinar qué combinación de medidas conviene que adopte la Dirección de Confianza y Seguridad de RedBaires para contener la difusión de publicaciones nocivas. Las alternativas salen de cuatro palancas, solas o combinadas: la cantidad de moderadores, el reemplazo del clasificador Centinela por uno de precisión 0,95 y recall 0,90, la fricción a los reenvíos de las cascadas que superan un umbral y la degradación del alcance de las publicaciones que un detector marca como parte de una campaña coordinada. El criterio es el menor costo total esperado por mes, con la condición de no perder más del 15 % de las impresiones legítimas que la plataforma sirve con la operación actual. El horizonte es un mes con la carga actual, y la recomendación se pone a prueba con el precio de la impresión nociva en su mínimo, su valor base y su máximo, y en ocho condiciones de carga y de supuestos que la empresa no controla.

::: {custom-style="Recuadro"}
**Se recomienda operar con 2 moderadores, reemplazar Centinela por el clasificador de precisión 0,95 y recall 0,90 y degradar en 0,40 el alcance de las publicaciones detectadas como parte de una campaña coordinada.**

Con 73 meses simulados, esa combinación cuesta 5.017 ± 18 miles de USD por mes, 867 miles menos que la operación actual; sirve 744 millones de impresiones nocivas por mes en lugar de 984 y pierde el 14,3 % de las impresiones legítimas. La intensidad de la degradación conviene bajarla a 0,3 si sube el volumen, si se refuerzan las campañas o si la moderación remueve menos de lo supuesto. Si cada revisión tardara 40 segundos convendría la fricción en lugar de la degradación, y si la impresión nociva valiera el mínimo de su rango, 0,0011 USD, alcanzaría con los 2 moderadores y el clasificador.
:::

## Definición del problema y alcance

RedBaires es una red social con 7,8 millones de usuarios activos por día que vive de las impresiones que sirve. Sus publicaciones se difunden en cascadas: una cuenta publica, otras reenvían, y cada reenvío expone la publicación a los seguidores de quien reenvía. Una parte del contenido es nocivo, como el rumor sobre PagoYá del 14 de junio, y cada impresión nociva servida le cuesta a la empresa en daño social, en usuarios que abandonan y en valor de marca. Hoy el clasificador Centinela marca reenvíos sospechosos; cada lote marcado espera un mínimo de 90 minutos y entra a la bandeja de un único moderador, que revisa los reenvíos y baja los que corresponde. Bajar reenvíos achica la descendencia futura de la publicación, pero no las impresiones que ya sirvió. La tabla 1 fija el alcance, la primera decisión del modelo conceptual (Robinson, 2008).

Con la operación actual se sirven 984 millones de impresiones nocivas por mes, que explican el 99 % de un costo total de 5.885 miles de USD por mes. El moderador trabaja al 93 % de su capacidad y la latencia de moderación, desde la marca hasta el fin de la revisión, tiene una mediana de 139 minutos en la muestra, de los cuales 90 son el piso fijo.

Tabla 1. Alcance del modelo.

| Dentro del modelo | Fuera del modelo |
|---------------------------------------------|---------------------------------------------|
| La propagación de cada publicación, generación por generación, según el tipo de cuenta, la generación y si la publicación es parte de una campaña coordinada | El comportamiento individual de los 7,8 millones de usuarios: el modelo sigue publicaciones y reenvíos, no personas |
| El marcado de Centinela o del clasificador nuevo, el piso de 90 minutos y la cola FIFO de los moderadores | Horas extra, prioridades o triage cuando la cola crece, que la consigna no describe y la muestra no muestra |
| La remoción de reenvíos y su efecto sobre la descendencia | La reacción de las cuentas sancionadas o de las campañas ante las medidas |
| Los costos del archivo de parámetros, llevados a USD por mes | Ingresos por publicidad distintos del valor de la impresión legítima |

El horizonte es un mes de 30 días. La plataforma no se detiene, así que cada mes se simula como un tramo de una operación continua (*long run*), con dos días previos de calentamiento que no se miden. La muestra de la cátedra tiene 4.986 cascadas utilizables en 180 días; para representar el volumen de la plataforma, la tasa de publicaciones de la muestra se multiplica por una escala de 57,3, calibrada para que la latencia simulada reproduzca la observada (sección 2.3.2). La tabla 2 resume los supuestos que más pesan en el resultado.

Tabla 2. Supuestos principales y su fuente.

| Supuesto | Valor | Fuente |
|------------------------|------------------------------------|----------------------------|
| Contenido nocivo | publicaciones con código de tema DISARM: el 40 % de los eventos y el 41 % de las impresiones de la muestra | código de tema de la muestra (DISARM Foundation, s. f.) |
| Campaña coordinada | clúster de hashtags con sufijo C2: el 10 % de las publicaciones, con 30,0 eventos por cascada contra 9,8 del resto | muestra |
| Latencia de moderación | piso fijo de 90 min más la espera en la cola | ninguna latencia de la muestra es menor que 90 min |
| Revisión | 20 s por reenvío marcado, moderadores idénticos y cola FIFO | archivo de parámetros: 0,12 USD por ítem a 22 USD por hora |
| Marcado de Centinela | probabilidad según si la publicación es nociva y el quintil de toxicidad: entre 20 % y 40 % en lo nocivo y entre 9 % y 26 % en lo legítimo | muestra; la precisión y el recall declarados, 0,72 y 0,63, no se reproducen en ella (0,57 y 0,34) |
| Remoción | probabilidad igual a la toxicidad, × 1,5 en los temas sensibles (DISARM, ORG-POL y ORG-HLTH) y a la mitad en las cuentas verificadas, con tope 1 | supuesto: la muestra no registra qué se bajó |
| Detección de campañas | una cuenta de menos de 30 días entre los reenvíos de las primeras 2 horas; precisión 0,21 y recall 0,47 | regla del grupo, medida en la muestra |
| Cascadas cortadas en 500 eventos | las 14 se excluyen | muestra |

### Variables de decisión y de referencia

Las variables de decisión son las cuatro palancas que la Dirección puede mover (tabla 3). Los rangos salen del archivo de parámetros, salvo el de la degradación: el archivo da sólo su costo, y el grupo la definió como la fracción del alcance que se quita. Cuando se mueve una, las demás quedan como hoy: un moderador, Centinela, sin fricción y sin degradación. En las combinaciones, cada palanca está prendida en su valor finalista o apagada.

Tabla 3. Variables de decisión: valor actual, rango, valores probados y valor recomendado.

| Variable de decisión | Hoy | Rango | Valores probados | Recomendado |
|------------------------------|--------------|--------------------|-------------------------------|--------------|
| Moderadores, *c* | 1 | 1 a 12 | 1, 2 y 3 | 2 |
| Clasificador (precisión y recall) | Centinela | precisión de 0,5 a 0,95 y recall de 0,3 a 0,9 | 0,85 y 0,75; 0,95 y 0,90, sólo con *c* ≥ 2 | 0,95 y 0,90 |
| Fricción: umbral *u*, en reenvíos acumulados | sin fricción | 1 a 20 | 5, 10 y 20 | sin fricción |
| Fricción: reducción *r* de la descendencia | 0 | 0 a 0,9 | 0,3, 0,45 y 0,6 | — |
| Degradación *d* del alcance de lo detectado | 0 | 0 a 1, definido por el grupo | 0,3, 0,35, 0,40, 0,42, 0,45 y 0,5; 0,8 sola | 0,40 |

Más de tres moderadores no se probaron: en el stress test, 2, 4 y 10 moderadores sirvieron las mismas impresiones nocivas (212,2, 212,1 y 212,1 millones en una semana; anexo B), y en la primera ronda, 2 y 3 moderadores dieron 949 millones por mes. El clasificador nuevo no se prueba con un moderador: con 2 moderadores y ese clasificador se revisan 174.403 reenvíos por mes, unos 4,04 por minuto, y un moderador revisa 3 por minuto (20 s cada uno), así que con *c* = 1 la ocupación sería ρ = 4,04 / 3 = 1,35 y la cola crecería sin límite. En la prueba llegó a 36.000 ítems.

Las variables de referencia son las dos que miden el efecto buscado. Las impresiones nocivas servidas en el mes suman, para cada publicación nociva y cada generación *g*, las impresiones de los reenvíos de esa generación:

$$\text{NOC} = \sum_{p\ \text{nociva}} \sum_{g} \text{0,1525} \cdot S_{p,g} \cdot (1 - d \cdot D_p)$$

donde *S*~p,g~ es la suma de los seguidores de las cuentas que reenvían *p* en la generación *g*, 0,1525 son las impresiones por seguidor medidas en la muestra y *D*~p~ vale 1 si la publicación fue detectada como campaña. Las impresiones legítimas perdidas se miden contra la misma réplica de la operación actual, con las mismas publicaciones:

$$\text{LP} = \frac{(\text{LEG}_{\text{hoy}} - \text{LEG}) + 0{,}15 \cdot \text{LEG}_{>u}}{\text{LEG}_{\text{hoy}}} \times 100$$

donde LEG son las impresiones legítimas que sirve la alternativa, LEG~hoy~ las que sirve la operación actual en la misma réplica y LEG~>u~ las legítimas servidas después del umbral de fricción, de las que el archivo de parámetros da por perdido el 15 %. LP puede ser negativo: el clasificador nuevo baja por error menos contenido legítimo que Centinela. Tres variables de referencia más entran sólo en el costo: las publicaciones legítimas bajadas por error (BB), los reenvíos revisados (IR) y los días de degradación cobrados (CD), uno por cada publicación detectada que sale de una cuenta BROADCASTER o CREATOR. Las cinco son estocásticas y salen de cada réplica. La latencia de moderación se registra para validar el modelo y no entra en la decisión; el archivo de parámetros fija como objetivo 120 minutos, que la operación actual no cumple (mediana de 144) y la recomendada sí (91).

El costo total es la función objetivo, armada con esas variables después de simular y llevada a USD por mes (tabla 4):

$$\text{FO} = 0{,}00592\,\text{NOC} + 0{,}0009\,\Delta\text{LEG} + 1{,}50\,\text{BB} + 0{,}12\,\text{IR} + 15.840\,c + 120\,\text{CD} + 11.572\,K$$

donde ΔLEG es el numerador de LP, en impresiones, y *K* vale 1 si se adopta el clasificador nuevo. Como los precios se aplican después de simular, los escenarios de precio no requieren volver a correr.

Tabla 4. Costos del archivo de parámetros llevados a USD por mes.

| Concepto | En el archivo | En la función objetivo |
|-----------------------------------|----------------------------------------------|------------------------------|
| Impresión nociva servida | costo social + tasa de abandono × valor de marca por usuario: de 0,0011 a 0,098 USD | 0,00592 USD por impresión (base) |
| Impresión legítima perdida | valor de la impresión | 0,0009 USD por impresión |
| Publicación legítima bajada por error | costo por falso positivo | 1,50 USD por publicación |
| Revisión | 20 s por reenvío a 22 USD por hora | 0,12 USD por reenvío |
| Moderador | 22 USD por hora, 720 horas por mes | 15.840 USD por mes cada uno |
| Clasificador nuevo | 250.000 USD de inversión y 60.000 USD por año de operación, a 4 años y 10 % anual | 11.572 USD por mes (anualidad más operación) |
| Degradación | 120 USD por día por cuenta grande detectada | 120 USD por día de degradación |
| Fricción | se pierde el 15 % de las impresiones legítimas servidas después del umbral | entra en ΔLEG |

El criterio de decisión es minimizar la esperanza de FO con la restricción de que el extremo superior del intervalo de confianza del 95 % de LP no pase el 15 %. El tope es una decisión del grupo y responde a lo que pide la consigna, contener el daño sin destruir el negocio. Hace falta porque una impresión nociva cuesta 6,6 veces lo que una legítima: sin tope, el menor costo se obtiene frenando casi todos los reenvíos, con el 78 % de las impresiones legítimas perdidas.

## Experimentación y resultados

La experimentación siguió los pasos de la figura 1. Todas las alternativas usan las mismas semillas: cada publicación, cada generación y cada ítem de moderación tienen su propio generador de números aleatorios, así que la réplica *k* de una alternativa ve las mismas publicaciones que la réplica *k* de la operación actual y las comparaciones se hacen sobre la diferencia réplica a réplica (Law, 2015, cap. 11).

En la primera ronda, con cada palanca sola y 30 réplicas (anexo A), respetaron el tope los moderadores, los dos clasificadores con 2 moderadores, la fricción con umbral 20 y reducción 0,3 (12,2 % de legítimas perdidas) y la degradación 0,3 (14,0 %). El tercer moderador da lo mismo que el segundo (latencia mediana de 90,4 y 90,5 minutos) y cuesta un sueldo más. Las fricciones con umbral 5 y 10 bajan más las nocivas, hasta 662 millones por mes, pero pierden entre el 23,7 % y el 39,9 % de las legítimas, y la degradación 0,5 y 0,8, el 18,6 % y el 22,3 %. La segunda ronda combinó las palancas finalistas con 73 réplicas cada una (tabla 5 y figura 2). El clasificador nuevo va siempre con 2 moderadores, así que de las 2⁴ = 16 combinaciones quedan 12.

Figura 1. Guía de la experimentación.

![](figuras/g1_guia_experimentacion.png){width=88%}

Tabla 5. Segunda ronda: las 12 combinaciones, 73 réplicas cada una. Costo e impresiones nocivas, media ± semiamplitud del IC del 95 %; legítimas perdidas contra la misma réplica de hoy; latencia, mediana de las latencias medianas de cada mes.

| Combinación | Costo (miles de USD por mes) | Nocivas (millones por mes) | Legítimas perdidas (%) | Latencia (min) | Dentro del tope |
|------------------------------------------|------------|------------|-----------|---------|---------|
| Hoy (1 moderador, Centinela) | 5.885 ± 30 | 984 ± 5 | 0,0 | 144 | sí |
| Degradación 0,3 | 5.572 ± 20 | 840 ± 3 | 13,9 | 96 | sí |
| Fricción (*u* = 20, *r* = 0,3) | 5.554 ± 21 | 901 ± 3 | 12,1 | 98 | sí |
| Fricción + degradación | 5.397 ± 19 | 791 ± 3 | 22,8 | 93 | no |
| 2 moderadores | 5.711 ± 22 | 949 ± 4 | 1,3 | 91 | sí |
| 2 moderadores + degradación | 5.548 ± 20 | 833 ± 3 | 14,2 | 91 | sí |
| 2 moderadores + fricción | 5.526 ± 20 | 893 ± 3 | 12,4 | 91 | sí |
| 2 moderadores + fricción + degradación | 5.399 ± 19 | 788 ± 3 | 22,9 | 91 | no |
| 2 moderadores + clasificador | 5.193 ± 20 | 870 ± 3 | −1,8 | 92 | sí |
| 2 moderadores + clasificador + degradación 0,3 | 5.114 ± 18 | 766 ± 3 | 11,7 | 91 | sí |
| 2 moderadores + clasificador + fricción | 5.135 ± 19 | 831 ± 3 | 10,7 | 92 | sí |
| 2 moderadores + clasificador + fricción + degradación | 5.071 ± 17 | 736 ± 3 | 21,5 | 91 | no |

Figura 2. Impresiones nocivas contra impresiones legítimas perdidas en las 12 combinaciones, con su IC del 95 %. La línea punteada es el tope del 15 %.

![](figuras/c4_nocivas_vs_legitimas.png){width=78%}

Las tres combinaciones que juntan fricción y degradación pierden entre el 21,5 % y el 22,9 % de las legítimas. Los efectos de las palancas no se suman. La degradación 0,3 sola ahorra 312,2 ± 15,0 miles de USD por mes contra hoy y sumada a 2 moderadores y al clasificador ahorra 79,2 ± 6,1; la fricción, 331,0 y 57,9 (anexo D). Lo que la palanca cuesta no cambia: la degradación cobra 354,5 miles de USD por mes en días de cuentas degradadas y hace perder unos 185 miles en impresiones legítimas, esté sola o acompañada. Lo que cambia es cuántas nocivas evita, 143,5 millones por mes sola y 103,8 dentro de la combinación, porque las palancas recortan las mismas cascadas: con el clasificador marcando el 90 % de lo nocivo y dos moderadores sin cola, muchas cascadas nocivas se achican antes de llegar a los 20 reenvíos que activan la fricción o de sumar las impresiones que recorta la degradación. Por eso las intensidades se volvieron a probar dentro de la combinación en que se van a usar.

Sobre 2 moderadores y el clasificador se trató la intensidad de la degradación como una variable continua, con el costo como objetivo y el tope como restricción (figura 3). Cada 0,05 más de intensidad baja el costo entre 37 y 52 miles de USD por mes y suma entre 0,9 y 1,4 puntos de legítimas perdidas, así que el óptimo está en el borde: el extremo superior del intervalo de LP toca el 15 % en *d* ≈ 0,42. La degradación cobra lo mismo con cualquier intensidad, porque se paga por día de cuenta grande detectada, y por eso cada punto del tope que se le dedica ahorra entre 36 y 40 miles de USD por mes; en la fricción ahorra entre 22 y 23. La fricción con reducción 0,45 entra en el tope (13,3 %) pero cuesta unos 59 miles de USD por mes más que la degradación 0,40, y con reducción 0,6 lo pasa (15,4 %).

Figura 3. Diferencia de costo contra la degradación 0,3 y legítimas perdidas, según la intensidad de la degradación, sobre 2 moderadores y el clasificador 95/90, con IC del 95 % (30 réplicas en 0,35, 0,45 y 0,5; 73 en las demás). En gris, las que pasan el tope.

![](figuras/f2_intensidad_degradacion.png){width=88%}

La tabla 6 compara cada alternativa dentro del tope contra la recomendada, con la diferencia de costo réplica a réplica y la corrección de Bonferroni para diez comparaciones (Law, 2015, cap. 10). Ningún intervalo contiene el cero. La prueba de Friedman, que ordena las once alternativas dentro de cada réplica, da un estadístico de 714,9 con 10 grados de libertad (p < 0,001), y el rango medio ordena las alternativas igual que el costo medio: la degradación 0,42 es la más barata en las 73 réplicas y la 0,40, la segunda en todas.

Tabla 6. Alternativas dentro del tope contra la recomendada, 73 réplicas apareadas. Intervalos de Bonferroni con 10 comparaciones (99,5 % cada uno).

| Alternativa | Costo (miles de USD por mes) | Legítimas perdidas: extremo superior del IC (%) | Diferencia contra la recomendada (miles de USD por mes) |
|---------------------------------------------|--------------|--------------|-------------------|
| 2 moderadores + clasificador + degradación 0,42 | 5.000 ± 18 | 14,87 | −17,3 ± 1,0 |
| 2 moderadores + clasificador + degradación 0,40 | 5.017 ± 18 | 14,43 | recomendada |
| 2 moderadores + clasificador + degradación 0,3 | 5.114 ± 18 | 11,88 | +96,3 ± 2,5 |
| 2 moderadores + clasificador + fricción | 5.135 ± 19 | 10,79 | +117,5 ± 10,2 |
| 2 moderadores + clasificador | 5.193 ± 20 | −1,71 | +175,4 ± 10,0 |
| 2 moderadores + fricción | 5.526 ± 20 | 12,46 | +508,2 ± 12,1 |
| 2 moderadores + degradación 0,3 | 5.548 ± 20 | 14,32 | +530,8 ± 7,8 |
| Fricción | 5.554 ± 21 | 12,21 | +536,2 ± 12,6 |
| Degradación 0,3 | 5.572 ± 20 | 14,03 | +555,0 ± 8,5 |
| 2 moderadores | 5.711 ± 22 | 1,36 | +693,3 ± 13,1 |
| Hoy | 5.885 ± 30 | — | +867,2 ± 25,7 |

Se recomienda 0,40 y no 0,42. La 0,42 ahorra 17,3 miles de USD por mes más, pero el extremo superior de sus legítimas perdidas queda a 0,13 puntos del tope, y en la sensibilidad las legítimas perdidas de la 0,40 se mueven hasta 1,9 puntos según la condición. La 0,40 deja 0,57 puntos con el extremo superior y 0,7 con la media. La tabla 7 separa la función objetivo de la recomendada en sus términos: el ahorro sale de las impresiones nocivas, y lo que más cuesta es la degradación, por los días cobrados y por las impresiones legítimas que pierde.

Tabla 7. La función objetivo separada en sus términos (miles de USD por mes, promedio de 73 réplicas).

| Término | Hoy | Recomendada | Diferencia |
|------------------------------------------------|-----------|-----------|-----------|
| Impresiones nocivas, 0,00592 × NOC | 5.822,8 | 4.402,5 | −1.420,2 |
| Impresiones legítimas perdidas, 0,0009 × ΔLEG | 0,0 | 193,9 | +193,9 |
| Publicaciones legítimas bajadas, 1,50 × BB | 31,5 | 4,8 | −26,8 |
| Reenvíos revisados, 0,12 × IR | 14,4 | 18,4 | +4,0 |
| Moderadores, 15.840 × *c* | 15,8 | 31,7 | +15,8 |
| Días de degradación, 120 × CD | 0,0 | 354,5 | +354,5 |
| Clasificador nuevo, 11.572 × *K* | 0,0 | 11,6 | +11,6 |
| Total | 5.884,5 | 5.017,3 | −867,2 |

Tabla 8. Variables de referencia y de estado, hoy y con la recomendada (promedio de 73 réplicas; entre paréntesis, el máximo de las réplicas).

| Variable | Hoy | Recomendada |
|----------------------------------------------------|----------------|----------------|
| Impresiones nocivas, NOC (millones por mes) | 983,6 | 743,7 |
| Impresiones legítimas perdidas, LP (%) | 0 | 14,3 |
| Publicaciones legítimas bajadas por error, BB (por mes) | 21.015 | 3.171 |
| Reenvíos revisados, IR (por mes) | 119.965 | 153.343 |
| Días de degradación cobrados, CD (por mes) | 0 | 2.954 |
| Latencia mediana del mes (min) | 159 (481) | 91 (91) |
| Percentil 90 de la latencia (min) | 353 (767) | 96 (98) |
| Ocupación media de los moderadores | 93 % (98 %) | 59 % (61 %) |
| Cola media (ítems) | 168 (628) | 2 (4) |
| Peor episodio de 24 horas: cola máxima (ítems) | 756 (1.499) | 69 (191) |
| Peor episodio: publicaciones vivas, máximo | 288 (334) | 262 (300) |

La figura 4 muestra las variables de estado hora por hora. Con la operación actual la cola crece los sábados y domingos, que tienen un 17,8 % más de publicaciones, y en el peor mes de las réplicas llega a 1.499 ítems; el moderador pasa el 73,6 % de las horas al 100 %. Con la recomendada la cola no pasa de 191 ítems en ninguna réplica, los moderadores están al 100 % sólo el 2,5 % de las horas y las publicaciones vivas quedan acotadas. La media de la latencia de hoy, 159 minutos, la arrastran los meses en que la cola no se vacía: la mediana entre meses es de 144 (sección 2.3.2).

El precio de la impresión nociva es el dato más incierto del archivo de costos: va de 0,0011 a 0,098 USD según se tomen en su mínimo o en su máximo el costo social, la tasa de abandono y el valor de marca. La tabla 9 recalcula la función objetivo con esos extremos. En el escenario pesimista la recomendada sigue siendo la más barata de las finalistas. En el conservador conviene 2 moderadores + clasificador, y la recomendada cuesta más que hoy, porque los 354,5 miles de USD de días de degradación pesan más que las nocivas evitadas. Cada alternativa le gana a la operación actual desde un precio de la impresión nociva; la recomendada, desde 0,00231 USD, el 39 % del valor base.

Tabla 9. Costo total según el precio de la impresión nociva (miles de USD por mes), recalculado sin volver a simular.

| Alternativa | Conservador, 0,0011 USD | Intermedio, 0,0059 USD | Pesimista, 0,098 USD | Le gana a hoy desde (USD por impresión) |
|-----------------------------------------------|------------|------------|------------|--------------|
| Hoy | 1.144 | 5.885 | 96.452 | — |
| 2 moderadores + clasificador | 1.002 | 5.193 | 85.257 | cualquier precio |
| 2 moderadores + clasificador + fricción | 1.127 | 5.135 | 81.692 | 0,00099 |
| 2 moderadores + clasificador + degradación 0,3 | 1.423 | 5.114 | 75.615 | 0,00238 |
| 2 moderadores + clasificador + degradación 0,40 | 1.433 | 5.017 | 73.495 | 0,00231 |

Figura 4. Variables de estado hora por hora en 30 réplicas de un mes, hoy y con la recomendada. En gris, sábados y domingos; el mes medido empieza un miércoles, después de los dos días de calentamiento.

![](figuras/f4_estado_por_hora.png){width=64%}

Las alternativas finalistas se corrieron además en ocho condiciones que la empresa no decide, con 73 réplicas y las mismas semillas (tabla 10 y figura 5). Tres mueven la carga: el volumen un 10 % menor o mayor y campañas coordinadas más fuertes, con un R medio de 0,99. Las otras cinco mueven supuestos que la muestra no puede confirmar: la fracción que remueve la moderación, a la mitad y a una vez y media; el tiempo de revisión, a 10 y a 40 segundos; y la demora entre generaciones, con una mezcla de dos canales en lugar de la gamma.

Tabla 10. Sensibilidad, sobre 2 moderadores + clasificador, 73 réplicas por condición. Diferencias de costo apareadas con IC del 95 %.

| Condición | Legítimas perdidas, *d* = 0,40 (%) | Legítimas perdidas, *d* = 0,3 (%) | *d* = 0,3 menos *d* = 0,40 (miles de USD por mes) | Fricción menos *d* = 0,3 (miles de USD por mes) | Más barata dentro del tope |
|--------------------------|---------|---------|------------|------------|--------------------|
| Base | 14,3 | 11,7 | 96,3 ± 1,7 | 21,3 ± 6,3 | degradación 0,40 |
| Volumen bajo (×0,9) | 13,5 | 11,0 | 86,2 ± 1,6 | 17,1 ± 5,8 | degradación 0,40 |
| Remoción ×1,5 | 13,4 | 10,9 | 90,9 ± 1,7 | 22,6 ± 5,8 | degradación 0,40 |
| Revisión de 10 s | 13,2 | 10,6 | 94,8 ± 1,7 | 19,6 ± 6,1 | degradación 0,40 |
| Demora en mezcla | 14,6 | 12,1 | 97,1 ± 1,7 | 25,2 ± 6,2 | degradación 0,40 |
| Volumen alto (×1,1) | 16,2 | 13,7 | 108,7 ± 1,9 | 26,3 ± 6,8 | degradación 0,3 |
| Campañas más fuertes (R 0,99) | 16,2 | 13,7 | 99,4 ± 2,1 | 37,4 ± 6,6 | degradación 0,3 |
| Remoción ×0,5 | 15,2 | 12,7 | 105,2 ± 1,8 | 7,2 ± 7,4 | degradación 0,3 o fricción, empatan |
| Revisión de 40 s | 15,8 | 13,3 | 115,8 ± 1,9 | −114,6 ± 8,4 | fricción |

Figura 5. Impresiones legítimas perdidas con la degradación 0,3 y 0,40 en cada condición, con IC del 95 % y el tope del 15 %.

![](figuras/d1_sensibilidad_tope.png){width=100%}

La combinación de 2 moderadores y clasificador se mantiene en las ocho condiciones; lo que cambia es la tercera palanca. La degradación 0,40 entra en el tope en las cinco condiciones que no cargan el sistema y lo pasa por entre 0,2 y 1,2 puntos en las cuatro adversas, donde la 0,3 queda siempre dentro. Con el volumen ×1,1, parte de la suba viene de la base de comparación: la operación actual, con la cola desbordada, baja tarde el contenido legítimo marcado por error, y sus impresiones legítimas crecen ×1,125 contra ×1,10 en las alternativas; si hoy creciera como las demás, la degradación 0,40 perdería el 14,5 %. Con la remoción a la mitad, fricción y degradación 0,3 empatan. Con 40 segundos por revisión gana la fricción, que cuesta 114,6 miles de USD por mes menos que la degradación 0,3; en esa condición tampoco alcanzan dos moderadores (la latencia mediana pasa de 7.000 minutos en las tres finalistas), y la cantidad de moderadores habría que volver a evaluarla.

El caso real más cercano a la fricción es el límite de reenvíos de WhatsApp, que según de Freitas Melo et al. (2019) demora la difusión pero no frena los contenidos más virales. En RedBaires pasa algo parecido, con un agravante: en la muestra lo nocivo se propaga igual que lo legítimo (0,912 y 0,918 reenvíos por evento), a diferencia de lo que Vosoughi et al. (2018) encontraron en Twitter, así que la fricción frena a los dos por igual. Con umbral 5, la fricción baja las nocivas entre un 22 % y un 33 % pero pierde entre el 29 % y el 40 % de las legítimas, y la única que entra en el tope sola, umbral 20 con reducción 0,3, evita el 8,4 % de las nocivas, contra el 14,6 % de la degradación 0,3. La degradación rinde más porque recorta el alcance desde la publicación original, donde está el 26 % de las impresiones nocivas, mientras que la fricción actúa recién después del reenvío 20, al que llegan pocas cascadas. También reparte distinto la pérdida: medido con la intensidad 0,3 en 16 réplicas, las cuentas grandes pierden con la degradación el 12,7 % ± 0,2 de sus impresiones legítimas y con la fricción el 14,3 % ± 0,2, y las demás cuentas, el 15,5 % ± 0,4 y el 4,3 % ± 0,2.

El segundo moderador y el clasificador le ganan a la operación actual con cualquier precio de la impresión nociva, así que conviene adoptarlos ya. La degradación funciona como una perilla: 0,40 con la carga de hoy y 0,3 si sube el volumen, se refuerzan las campañas o la remoción rinde la mitad de lo supuesto.

# Modelo

## Modelo conceptual

El modelo tiene dos entidades temporales (tabla 11). La publicación nace en el arribo exógeno y vive mientras su cascada genera reenvíos; cada generación de reenvíos es su frente. El ítem de moderación es el lote de reenvíos que el clasificador marca en una generación de una publicación: nace al marcarse y muere al terminar su revisión. Los moderadores son un recurso con *c* unidades idénticas, con una cola FIFO sin límite de capacidad; no son entidades.

Tabla 11. Entidades y atributos.

| Entidad | Atributo | Qué es | Se asigna en | Lo usa |
|--------------|----------------------|----------------------------------------------|----------------------|--------------------------|
| Publicación | tipo, tema, nociva, coordinada, tox | tipo de la cuenta de origen, tema, si es nociva, si es de campaña y toxicidad, de una semilla real | publicar | marcado, remoción, hijos |
| | detectada | si la regla la detecta como campaña | publicar | alcance, CD |
| | frente | reenvíos de la generación actual, por tipo de cuenta | publicar y saltar de generación | impresiones, marcado, hijos |
| | *g* | generación actual | saltar de generación | δ(*g*) |
| | *f* | fracción removida acumulada | fin de revisión | hijos |
| | acum | reenvíos acumulados | saltar de generación | fricción |
| Ítem de moderación | *k*, *n* | reenvíos marcados y reenvíos de esa generación | saltar de generación | revisión, remoción, *f* |
| | *v* | fracción de cuentas verificadas en el frente | saltar de generación | remoción |
| | t_marca | instante del marcado | saltar de generación | latencia |

Las variables de estado son tres contadores: *V*, las publicaciones vivas; *Q*, los ítems en la cola; y *B*, los moderadores ocupados, con 0 ≤ *B* ≤ *c*. Se actualizan en los eventos y su promedio se pondera por el tiempo.

### Diagrama de proceso

El diagrama IDEF0 muestra el sistema completo como una sola actividad (figura 6) y lo abre en sus seis actividades (figura 7). Las entradas entran por la izquierda, los controles por arriba y los mecanismos por abajo, y las entidades se llaman como en el simulador.

Figura 6. Diagrama IDEF0, nivel A-0: el sistema completo.

![](figuras/c1_idef0_a-0.png){width=68%}

El lazo de la figura 7 termina siempre. Cada vuelta es una generación nueva de reenvíos, hecha por otras cuentas, y la moderación revisa en esa vuelta los ítems de esa generación. El decaimiento δ(*g*) medido en la muestra vale cero en la generación 15, la más profunda observada (la publicación original es la generación 0), y desde la primera generación cada reenvío orgánico genera en promedio 0,815 reenvíos nuevos; las campañas, que multiplican ese número por 1,076, llegan a 0,88. Como es menos de uno, casi todas las cascadas se extinguen mucho antes del tope (Harris, 1963). La moderación sólo achica la descendencia, porque la multiplica por (1 − *f*).

Figura 7. Diagrama IDEF0, nivel A0: las seis actividades. En azul, la publicación que vuelve a exponerse en la generación siguiente; en rojo punteado, la fracción removida, la única vía por la que la moderación cambia la propagación.

![](figuras/c2_idef0_a0.png){width=96%}

### Eventos destacados y lógicas

Tabla 12. Eventos: qué lee, qué modifica y qué programa cada uno.

| Evento | Lee | Modifica | Programa |
|------------------|----------------------------------|----------------------------------|----------------------------------|
| Publicar (exógeno) | tasa λ(hora, día), escala, volumen; VD *d* | atributos de la publicación; *V*; CD | el próximo publicar; saltar de generación en el mismo instante |
| Saltar de generación | frente, *g*, *f*, acum, detectada, nociva; VD *u*, *r*, *d* y clasificador | NOC o LEG; LF; acum; frente y *g*; *V* si se extingue | la llegada del ítem a la bandeja en t + 90 min, si *k* > 0; el próximo salto en t + Gamma |
| Ítem llega a la bandeja | *B*, *c* | *B* o *Q* | el fin de revisión en t + Erlang(*k*, 20 s), si *B* < *c* |
| Fin de revisión | t_marca, *k*, *n*, *v*, tox, tema | latencia; *f* de la publicación; IR y BB; *Q* o *B* | el fin de revisión del siguiente ítem, si *Q* > 0 |
| Fin del calentamiento | — | NOC, LEG, LF, IR, BB, CD, las latencias y los tamaños vuelven a cero | — |
| Fin de la corrida | todo lo registrado | indicadores, peor episodio y controles | — |

Figura 8. Lógica de los eventos. Cada lógica es instantánea: las demoras se programan como eventos futuros.

![](figuras/g2_logicas.png){width=100%}

Como en todo modelo de eventos discretos (Banks et al., 2013), las lógicas empiezan y terminan en el mismo instante. El piso de 90 minutos, la revisión, la demora entre generaciones y el tiempo entre publicaciones son eventos futuros que la lógica programa, y ninguna rama queda retenida: la publicación termina al extinguirse y el ítem al terminar su revisión. Cada variable de la tabla 12 tiene quién la escribe y quién la lee. LF acumula las impresiones legítimas servidas después del umbral de fricción, que entran en LP.

La corrida arranca un lunes a las 0 horas con el sistema vacío: sin publicaciones vivas, sin cola y con los moderadores libres. Con un moderador cerca de la saturación la cola tarda en llegar al régimen, por eso los dos primeros días son de calentamiento: al terminar vuelven a cero los acumuladores de las variables de referencia, y las variables de estado siguen con su valor. El mes medido empieza un miércoles y termina a los 32 días. Al cortar, las impresiones ya servidas quedan contadas; las publicaciones que siguen vivas (en cada instante hay en promedio entre 165 y 195) no se siguen, y los ítems en cola no se revisan ni entran en la latencia. Los controles las cuentan para verificar que lo que entró sea igual a lo que salió más lo que quedó.

## Modelo de datos

### Variables aleatorias, parámetros y relación entre ellos

La muestra de la cátedra tiene 66.153 eventos, con 30 columnas, de 5.000 cascadas en 180 días (Cátedra de Investigación de Operaciones II, 2026). Antes de medir se limpiaron 132 filas duplicadas, 39 fechas en 2099 y unas 13.800 celdas con mayúsculas mezcladas; se dejaron fuera 196 latencias de más de un día, 66 tiempos de visualización negativos, 39 tiempos entre eventos negativos y las 14 cascadas cortadas en 500 eventos, y se tomaron como faltantes los 625 eventos sin impresiones (anexo H).

Tabla 13. Variables aleatorias del modelo.

| Variable aleatoria | Distribución | Parámetros | Ajuste |
|--------------------------|----------------|--------------------------------------------|----------------------------|
| Tiempo entre publicaciones | Exponencial | tasa λ(hora, día): de 0,51 a 1,62 publicaciones por hora en la muestra, 17,8 % más los sábados y domingos con el mismo total semanal, × 57,3 | KS: D = 0,014; CV = 1,04 |
| Semilla de la publicación | empírica | tipo, tema, nociva, coordinada y toxicidad de una semilla real | remuestreo |
| Seguidores de cada cuenta | empírica por tipo | seguidores observados en las cuentas de ese tipo | remuestreo |
| Hijos de una generación | Poisson | media Λ = Σ *n*~i~ *R*~i~ · δ(*g*) · *m* · (1 − *f*) · (1 − *r*) · (1 − *d*) | tamaño medio de cascada: 11,9 predicho, 11,8 observado |
| Tipo de cuenta de los hijos | Multinomial | proporción de cada tipo entre los reenvíos: STANDARD 0,50, AGGREGATOR 0,22, LURKER 0,20, CREATOR 0,05 y BROADCASTER 0,03 | medidas en la muestra |
| Demora entre generaciones | Gamma | forma 0,545 y escala 128,5 min (media 70 min) | KS: D = 0,080; mezcla de dos canales, D = 0,011 |
| Reenvíos marcados | Binomial(*n*, *p*) | *p* según si es nociva y el quintil de toxicidad; con el clasificador nuevo, 0,90 en lo nocivo y alrededor de 0,03 en lo legítimo | marcado observado por quintil |
| Tiempo de revisión de un ítem | Erlang(*k*) | media de 20 s por reenvío marcado | supuesto |
| Reenvíos removidos | Binomial(*k*, *p*) | *p* = tox × 1,5 si el tema es sensible × (1 − 0,5 *v*) | supuesto |
| Detección de campaña | Bernoulli | 0,467 en las campañas y, en el resto, la que da una precisión de 0,208 | medida en la muestra |

En Λ, *m* = 1,076 sólo en las campañas, (1 − *r*) sólo después del umbral de fricción y (1 − *d*) sólo en las publicaciones detectadas. Los parámetros fijos salen de la muestra: los hijos medios por evento orgánico *R*~i~ (BROADCASTER 4,34; CREATOR 3,44; AGGREGATOR 0,54; LURKER 0,56; STANDARD 0,55), el decaimiento δ(*g*), las 0,1525 impresiones por seguidor (mediana del cociente entre impresiones y seguidores de cada evento), el piso de 90 minutos y el aumento del 17,8 % de los fines de semana (Mann-Whitney, p < 0,001). Los costos son los de la tabla 4 y la escala se calibró (sección 2.3.2).

La figura 9 muestra cómo se relacionan las variables. Las flechas llenas son relaciones medidas en la muestra y las punteadas, supuestos del modelo; el signo indica el sentido. Los hijos por evento dependen sobre todo del tipo de cuenta y bajan con la generación, también dentro de cada tipo: una cuenta estándar pasa de 0,69 hijos en la primera generación a 0,41 en la séptima, y por eso δ(*g*) multiplica a los *R*~i~ en lugar de reemplazarlos. Los BROADCASTER son todos verificados, como el 75 % de los CREATOR, y una cuenta verificada tiene la mitad de probabilidad de remoción. El formato y la superficie mueven poco los hijos (de 0,77 a 0,95 según el formato y de 0,55 a 1,12 según la superficie) y el modelo no los usa: al sortear una semilla real, esos efectos quedan en la mezcla de tipos. El tema no cambia la propagación (0,912 hijos por evento en lo nocivo y 0,918 en lo legítimo), así que el daño depende de qué cuentas reciben el rumor. Es la misma concentración en pocos individuos que Lloyd-Smith et al. (2005) describen en las epidemias.

Figura 9. Relaciones entre las variables del modelo, con su signo. Las variables de decisión van en rectángulos; las variables de referencia no se dibujan.

![](figuras/g3_influencias.png){width=100%}

La demora entre generaciones es la variable con peor ajuste. La gamma reproduce el cuerpo de la distribución hasta el percentil 95, pero no la cola extrema: el percentil 99,9 observado es de 1.521 minutos y el de la gamma, de 715 (figura 10). Por eso el coeficiente de variación de la muestra es 3,9 y el de la gamma 1,35 (1/√0,545): la diferencia la produce el 0,1 % más extremo. La mezcla de dos canales, con un 58,5 % de reenvíos directos y el resto con un piso de 55 minutos, ajusta mejor el cuerpo (D = 0,011) y tampoco alcanza la cola. Se probó en la sensibilidad y no cambia la elección (tabla 10).

Figura 10. Gráfico Q-Q de la demora entre generaciones, en escala logarítmica.

![](figuras/g4_qq_demora.png){width=46%}

Antes de simular se estimó qué podía esperarse (tabla 14). Con la escala calibrada llegan unas 1.580 publicaciones por día, 47.476 por mes. La cola se evaluó como M/M/*c* con unidades homogéneas, en reenvíos por minuto: la evaluación a priori estimó una llegada de λ = 2,985 reenvíos marcados por minuto, unos 4.300 por día, y cada moderador revisa μ = 3 por minuto, 4.320 por día. Con ρ = λ / (*c* · μ), un moderador queda al 99,5 % y dos al 49,8 %. La propagación se evaluó como un proceso de ramificación con los *R*~i~ medidos (sección 3.3).

Tabla 14. Lo que anticipaba la evaluación a priori y lo que dio la simulación.

| Evaluación a priori | Simulación |
|----------------------------------------------------|----------------------------------------------------|
| Proceso de ramificación con los *R*~i~ medidos: tamaño medio de cascada de 11,9 eventos (11,8 observado) | 11,3 eventos |
| M/M/1, ρ = 0,995: espera de 71 min y latencia media de 161 min | llegaron 2,78 reenvíos marcados por minuto (119.965 por mes) y la ocupación fue del 92,6 %; latencia media de 194 min y mediana entre meses de 144 |
| M/M/2, ρ = 0,498: la cola desaparece y la latencia queda en el piso de 90 min; el tercer moderador no cambia nada | 90,5 min con 2 moderadores y 90,4 con 3 |
| El segundo moderador evita alrededor del 2 % de las nocivas, unos 160 miles de USD por mes | evita el 3,5 % (de 983,6 a 948,9 millones), 205 miles de USD por mes antes del sueldo |
| Con un 5 % más de volumen un moderador no alcanza | con un 10 % más, la latencia mediana pasa a 1.880 min; con la carga actual, el 12 % de los meses pasa de 175 min |
| El 26 % de las impresiones nocivas es de la publicación original y ninguna moderación lo evita | 2 moderadores + clasificador bajan las nocivas sólo un 11,6 % |
| La fricción debería rendir contra las campañas, con R ≈ 0,977 | la fricción sola evita el 8,4 % de las nocivas: δ(*g*) baja los hijos con la generación y pocas cascadas llegan al umbral |

El segundo moderador evita más de lo esperado porque la fórmula M/M/1 supone una carga constante, y en el simulador la carga sube a la tarde y los fines de semana, la cola se arma en esas horas y una publicación puede volver a moderarse en cada generación. La fricción rinde menos que lo anticipado por la fórmula 1 / (1 − R), que supone el mismo R en todas las generaciones.

## Modelo operacional (simulador)

### Simulador

El simulador está programado en Python con la biblioteca SimPy (Team SimPy, 2023), que tiene un reloj, una lista de eventos futuros y recursos con cola. La clase del modelo recibe los parámetros, un diccionario de variables de decisión, una semilla y un escenario, y devuelve los indicadores de una réplica. Los parámetros se calculan de la muestra al iniciar o se leen del archivo de parámetros, y las condiciones de la sensibilidad (volumen, remoción, tiempo de revisión, demora, campañas) son un diccionario de escenario, así que ningún valor está escrito en el código. Una función corre todas las réplicas de todas las alternativas en procesos paralelos, guarda los resultados de cada alternativa apenas termina y retoma desde donde quedó si la corrida se corta. El modelo y los pases a mano están en `simulador.ipynb`, las dos rondas en `experimentos.ipynb` y las corridas posteriores, con su análisis, en `correcciones_final.py` y `analisis_final.py`. La tabla 15 da la equivalencia con los bloques de AnyLogic.

Tabla 15. Equivalencia entre los bloques de AnyLogic y el simulador.

| AnyLogic | En el simulador |
|----------------------------------|------------------------------------------------------------------------|
| Agent type con parámetros | diccionarios con los atributos de la publicación y del ítem |
| Source | el proceso `llegadas`, que espera un tiempo exponencial con la tasa de la hora y del día y crea una publicación |
| Delay | `env.timeout(t)`: la demora entre generaciones, el piso de 90 minutos y la revisión |
| SelectOutput | un sorteo binomial: si se marca algún reenvío, nace un ítem de moderación |
| Queue + Service + ResourcePool | `simpy.Resource(capacity=c)` con `request()`: la cola FIFO y los *c* moderadores |
| TimeMeasureStart y TimeMeasureEnd | `t_marca` al marcar y `now − t_marca` al terminar la revisión |
| Sink | el fin del proceso de la publicación, al extinguirse, y del ítem, al terminar la revisión |
| Statistics y Dataset | el diccionario de variables de referencia, el registro de las variables de estado en cada evento y las listas de latencias y tamaños |
| Parameters Variation | el diccionario de variables de decisión por alternativa, con la semilla y el escenario |

### Verificación y validación

La verificación se hizo en tres niveles. Primero, pases a mano: una publicación seguida generación por generación y la cola con seis ítems, cuyas salidas coinciden con las calculadas a mano (anexo B). Segundo, siete controles automáticos que corren en cada réplica y la detienen si algo no cierra: que δ(*g*) valga cero en la última generación; que ninguna latencia sea menor que 90 minutos; que las publicaciones creadas sean las extinguidas más las vivas; que los ítems creados sean los revisados más los que esperan; que ningún contador sea negativo; la ley de Little en la cola, comparando el largo promedio con la tasa de entrada por la espera promedio, con una tolerancia del 2 %; y que la ocupación medida coincida con la tasa de entrada al servicio por el tiempo medio de revisión, con una tolerancia del 5 %. En un mes de la operación actual, por ejemplo, el largo promedio de la cola es de 125,5 ítems y λ*W* da 125,5, y la ocupación medida es de 0,9173 contra 0,9169 del balance. Las 4.818 réplicas corridas para este informe pasaron los controles. Tercero, un stress test con valores extremos de cada variable de decisión y del volumen (anexo B), en el que el simulador respondió en la dirección y el orden de magnitud esperados; cada escenario de ese test se corrió con una sola semilla y una semana, por lo que sólo sirve para verificar el comportamiento, y las decisiones se toman con las réplicas de la experimentación.

La validación compara la operación actual simulada con la muestra (tabla 16). La escala del volumen se calibró con 40 réplicas por valor, entre 55,5 y 57,3 (anexo C). La regla para elegirla se fijó antes de ver las últimas tres escalas: se mantiene 57,3 si los 139 minutos observados caen en el intervalo del 95 % de la mediana de las latencias medianas mensuales, calculado con estadísticos de orden porque la distribución entre meses tiene cola larga.

Tabla 16. Validación contra la muestra: operación actual, 40 réplicas de un mes con la escala 57,3.

| Medida | Observado | Simulado |
|------------------------------------------|----------------|------------------------------------|
| Latencia mediana (min) | 138,7 | 146,0 (IC del 95 % de la mediana entre meses: 138 a 153) |
| Percentil 90 de la latencia (min) | 353 | 347 |
| Tamaño medio de cascada (eventos) | 11,8 | 11,3 |
| Percentil 90 del tamaño (eventos) | 28,5 | 31,5 |
| Percentil 99 del tamaño (eventos) | 151 | 64 |
| Fracción de impresiones nocivas | 0,408 | 0,394 |

El modelo tiene dos limitaciones. La primera es que no reproduce a la vez el nivel y la estabilidad de la latencia: en la muestra, la mediana de cada bloque de 30 días va de 135 a 142 minutos, y en el simulador el 12 % de los meses pasa de 175, porque un solo moderador trabaja al 93 % de su capacidad y la cola no tiene ningún mecanismo que la descomprima. Esos meses encarecen la operación actual e inflan el ahorro de todas las alternativas contra hoy en unos 17 miles de USD por mes, un 2 %. No cambian la comparación entre las finalistas, que tienen dos moderadores y no forman cola: la diferencia de costo entre fricción y degradación es de 21,1 miles de USD por mes en los meses normales y de 21,3 en el total. La segunda es que el modelo genera menos cascadas grandes que la muestra: el percentil 99 del tamaño es de 64 eventos contra 151, y la parte de la propagación que ocurre después del reenvío 20, donde actúa la fricción, es del 27 % contra el 50 %. Eso subestima el efecto de la fricción de los dos lados, porque después del reenvío 20 la proporción de contenido nocivo es la misma que en el total (38,8 % contra 40,1 %): la fricción evitaría más nocivas y también haría perder más legítimas. Con el tope como restricción, lo que decide entre palancas es cuánto ahorra cada una por punto de legítimas perdidas, y eso no depende del tamaño de la cola (anexo F).

### N y longitud de corrida

Cada réplica es un mes de 30 días con dos días previos de calentamiento, con una semilla propia; las réplicas son independientes entre sí y apareadas entre alternativas. El error admitido es de ±7.920 USD por mes, la mitad del sueldo de un moderador, que es la decisión más chica que hay que poder distinguir. N se calculó con la diferencia de costo apareada entre cada par de finalistas de la primera ronda, tomando el par más exigente (tabla 17), con $N \geq (s \cdot t_{0{,}025;\,29} / \varepsilon)^2$ (Devore, 2016; Law, 2015, cap. 9).

Tabla 17. Cálculo de N con las 30 réplicas de la primera ronda.

| | Valor |
|------------------------------------------------|----------------------------------------------|
| Par más exigente | degradación 0,3 contra 2 moderadores + clasificador 95/90 |
| Desvío de la diferencia de costo, *s* | 32.947 USD por mes |
| *t* de Student con 29 grados de libertad | 2,045 |
| Error admitido, ε | 7.920 USD por mes |
| N | (32.947 · 2,045 / 7.920)² = 72,4, es decir, 73 réplicas |

Las diferencias contra la operación actual no se usaron para calcular N: con un moderador la cola se desborda en algunos meses, y el desvío de esas diferencias habría pedido unas 400 réplicas para distinguir diferencias que son de cientos de miles de USD. Con 73 réplicas, la semiamplitud del intervalo del 95 % de las diferencias entre finalistas va de 1,7 miles de USD por mes (degradación 0,3 contra 0,40) a 7,0 (fricción contra degradación 0,40), por debajo de los 7,9 admitidos. Con Bonferroni la semiamplitud llega a 10,2 miles de USD contra la combinación con fricción, que está a 117,5, y a 13,1 contra alternativas que están a más de 500, así que ninguna conclusión cambia. Un mes simulado tarda unos 40 segundos por proceso; la primera ronda, 420 réplicas, llevó 72 minutos con procesos en paralelo.

# Bibliografía, referencias y anexos

## Bibliografía

Banks, J., Carson, J. S., Nelson, B. L. y Nicol, D. M. (2013). *Discrete-event system simulation* (5.ª ed.). Pearson.

Cátedra de Investigación de Operaciones II. (2026). *TP3: RedBaires. Consigna, muestra de cascadas y archivo de parámetros y costos* [Material de curso]. Instituto Tecnológico de Buenos Aires.

Devore, J. L. (2016). *Probabilidad y estadística para ingeniería y ciencias* (9.ª ed.). Cengage Learning.

Harris, T. E. (1963). *The theory of branching processes*. Springer.

Law, A. M. (2015). *Simulation modeling and analysis* (5.ª ed.). McGraw-Hill Education.

Lloyd-Smith, J. O., Schreiber, S. J., Kopp, P. E. y Getz, W. M. (2005). Superspreading and the effect of individual variation on disease emergence. *Nature*, *438*, 355–359.

Robinson, S. (2008). Conceptual modelling for simulation Part I: Definition and requirements. *Journal of the Operational Research Society*, *59*(3), 278–290.

Team SimPy. (2023). *SimPy: Discrete event simulation for Python* (versión 4.1) [Software]. https://simpy.readthedocs.io

## Referencias

de Freitas Melo, P., Coimbra Vieira, C., Garimella, K., Vaz de Melo, P. O. S. y Benevenuto, F. (2019). Can WhatsApp counter misinformation by limiting message forwarding? En *Complex networks and their applications VIII*. Springer.

DISARM Foundation. (s. f.). *DISARM framework*. https://github.com/DISARMFoundation/DISARMframeworks

Vosoughi, S., Roy, D. y Aral, S. (2018). The spread of true and false news online. *Science*, *359*(6380), 1146–1151.

## Descripción teórica de temas desarrollados que exceden los temas tratados en el curso

Un proceso de ramificación de Galton-Watson describe una población en la que cada individuo deja una cantidad aleatoria de descendientes, independiente de los demás, con media R (Harris, 1963). Si R < 1 la población se extingue con probabilidad 1 y su tamaño total esperado es 1 / (1 − R); si R ≥ 1 crece sin límite con probabilidad positiva. El modelo usa una versión con tipos: el R de cada reenvío depende del tipo de cuenta, el frente de cada generación es un vector con cuántos reenvíos hay de cada tipo y el decaimiento δ(*g*) lo achica con la generación, lo que hace la cola de tamaños más fina que la de un R constante. La heterogeneidad entre individuos, con pocos que generan la mayor parte de la descendencia, es la que Lloyd-Smith et al. (2005) llaman superpropagación.

Los números aleatorios comunes son una técnica de reducción de varianza para comparar alternativas (Law, 2015, cap. 11): si las dos alternativas ven las mismas publicaciones, la varianza de la diferencia es la suma de las varianzas menos dos veces su covarianza, que es positiva. Para que la sincronización se mantenga aunque una alternativa genere más o menos eventos, cada publicación, cada generación y cada ítem tienen su propio generador, derivado de la semilla de la réplica, y los sorteos se hacen por transformada inversa.

La prueba de Friedman compara *k* alternativas medidas en los mismos bloques, acá las réplicas, sin suponer normalidad: ordena las alternativas dentro de cada bloque y contrasta si los rangos medios difieren. Complementa la corrección de Bonferroni, que mantiene el nivel conjunto de varias comparaciones dividiendo α por su cantidad. El intervalo de confianza de la mediana por estadísticos de orden usa que la cantidad de observaciones por debajo de la mediana es Binomial(*n*; 0,5): el intervalo entre el *j*-ésimo y el *k*-ésimo valor ordenado tiene la confianza que da esa binomial, sin suponer ninguna distribución.

## «Dificultades y aprendizajes» (gestión del conocimiento)

Tabla 18. Dificultades del proyecto y lo que dejaron.

| Contexto | Dificultad | Cómo se resolvió | Aprendizaje |
|--------------------|------------------------------|------------------------------|------------------------------|
| Criterio de decisión | El menor costo sin restricciones frenaba casi todos los reenvíos y perdía el 78 % de las impresiones legítimas | Tope del 15 % de legítimas perdidas, medido con el extremo superior del IC | El criterio se fija antes de comparar, con lo que la consigna pide preservar |
| Hijos medios por tipo | Medidos con todas las publicaciones, contaban dos veces el efecto de las campañas; al corregirlo, la latencia simulada dejó de coincidir con la observada | Se midieron sólo con las orgánicas y se recalibró la escala de 53 a 57,3 | Cada cambio del modelo obliga a validar de nuevo |
| Fracción removida | Se sumaba entre generaciones y sobrestimaba la moderación | Se acumula de forma multiplicativa | Un efecto que se repite en el tiempo se compone, no se suma |
| Escala cerca de la saturación | El 12 % de los meses se desborda, y en la muestra ninguno | Regla de calibración escrita antes de ver los resultados; limitación declarada y medida | Una limitación se mide para saber si cambia la decisión |
| Ítems que vuelven a la cola | Una publicación revisada vuelve a moderarse en la generación siguiente, y parecía un error | Se verificó que cada vuelta es una generación nueva y que δ(15) = 0 la acota | El lazo se justifica con su condición de corte |
| Palancas probadas solas | El filtro de la primera ronda descartó intensidades que dentro de la combinación entran en el tope | Optimización de la intensidad sobre la combinación finalista | El valor de una palanca se mide donde se va a usar |
| Tiempo de cómputo | Con el N de la segunda entrega, 238 réplicas de unos 40 segundos, cada alternativa llevaba unas dos horas y media | Dos rondas, procesos paralelos y corridas que retoman | El diseño del experimento también administra el cómputo |
| Stress test | Cada escenario se corrió con una semilla | Se declara como verificación de comportamiento; las decisiones usan réplicas | Una corrida sirve para ver dirección, no para estimar |

El conocimiento del proyecto quedó en un repositorio con el código, los cuadernos ejecutados, las réplicas en CSV y los registros de cada corrida. Cada número de este informe sale de un archivo de resultados y de un script que lo recalcula, de modo que cambiar un supuesto obliga a correr y no a editar a mano. Las decisiones quedaron escritas con su fecha y su motivo, incluida la regla de calibración, que se fijó antes de ver los resultados para que no se eligiera la escala que más convenía.

# Anexo A. Primera ronda: cada palanca sola

Tabla A1. Primera ronda, 30 réplicas por alternativa. Costo e impresiones nocivas, media ± semiamplitud del IC del 95 %; legítimas perdidas contra la misma réplica de hoy.

| Alternativa | Costo (miles de USD por mes) | Nocivas (millones por mes) | Legítimas perdidas (%) | Dentro del tope |
|------------------------------------------|------------|------------|------------|----------|
| Hoy (1 moderador) | 5.903 ± 54 | 987 ± 9 | 0,0 | sí |
| 2 moderadores | 5.712 ± 35 | 949 ± 6 | 1,4 | sí |
| 3 moderadores | 5.728 ± 35 | 949 ± 6 | 1,4 | sí |
| Fricción, *u* = 5, *r* = 0,3 | 5.027 ± 27 | 773 ± 5 | 29,3 | no |
| Fricción, *u* = 5, *r* = 0,6 | 4.503 ± 22 | 662 ± 4 | 39,9 | no |
| Fricción, *u* = 10, *r* = 0,3 | 5.202 ± 30 | 815 ± 5 | 23,7 | no |
| Fricción, *u* = 10, *r* = 0,6 | 4.792 ± 25 | 727 ± 4 | 32,2 | no |
| Fricción, *u* = 20, *r* = 0,3 | 5.557 ± 35 | 901 ± 6 | 12,2 | sí |
| Fricción, *u* = 20, *r* = 0,6 | 5.350 ± 32 | 856 ± 5 | 16,5 | no |
| Degradación 0,3 | 5.575 ± 33 | 840 ± 5 | 14,0 | sí |
| Degradación 0,5 | 5.368 ± 33 | 795 ± 5 | 18,6 | no |
| Degradación 0,8 | 5.196 ± 32 | 758 ± 5 | 22,3 | no |
| Clasificador 0,85 y 0,75, 2 moderadores | 5.309 ± 33 | 884 ± 5 | −0,4 | sí |
| Clasificador 0,95 y 0,90, 2 moderadores | 5.189 ± 32 | 869 ± 5 | −1,7 | sí |

# Anexo B. Verificación: pase a mano y stress test

Tabla B1. Pase a mano de la cola de moderación con seis ítems y un moderador.

| Marcado (min) | *k* | Llega a la bandeja (min) | Sale (min) | Latencia (min) |
|-----------|-----------|-----------|-----------|-----------|
| 0 | 6 | 90 | 91,7 | 91,7 |
| 0 | 3 | 90 | 92,5 | 92,5 |
| 0 | 4 | 90 | 93,6 | 93,6 |
| 5 | 2 | 95 | 96,1 | 91,1 |
| 30 | 5 | 120 | 120,7 | 90,7 |
| 31 | 1 | 121 | 121,3 | 90,3 |

Tabla B2. Stress test: una semana y una sola semilla por escenario.

| Escenario | Nocivas servidas (millones) | Legítimas perdidas (millones) | Latencia mediana (min) | Cola máxima (ítems) | Publicaciones vivas, máximo |
|------------------------------|-----------|-----------|-----------|-----------|-----------|
| Hoy, *c* = 1 | 218,1 | 0 | 114 | 306 | 271 |
| *c* = 2 | 212,2 | 3,7 | 91 | 16 | 261 |
| *c* = 4 | 212,1 | 3,7 | 90 | 6 | 261 |
| *c* = 10 | 212,1 | 3,7 | 90 | 1 | 261 |
| Volumen +5 %, *c* = 1 | 231,8 | — | 148 | 327 | 294 |
| Volumen +5 %, *c* = 2 | 224,1 | — | 91 | 19 | 292 |
| Fricción, *u* = 5, *r* = 0,3 | 171,3 | 108,4 | 92 | 39 | 228 |
| Degradación | 175,9 | 61,7 | 93 | 134 | 229 |
| Clasificador 0,85 y 0,75, *c* = 1 | 241,0 | −11,9 | 2.639 | 9.026 | 293 |
| Volumen +50 %, *c* = 1 | 360,1 | — | 2.506 | 11.020 | 427 |
| Volumen +50 %, *c* = 2 | 320,4 | — | 91 | 36 | 378 |
| Volumen +50 %, *c* = 4 | 320,4 | — | 90 | 8 | 377 |
| Volumen +50 %, *c* = 10 | 320,4 | — | 90 | 1 | 377 |
| Volumen ×2, *c* = 4 | 421,5 | — | 90 | 21 | 513 |

El segundo moderador lleva la latencia al piso de 90 minutos y del tercero en adelante no cambia nada. Con un 50 % más de volumen, un moderador deja crecer la cola hasta 11.020 ítems y dos la devuelven al piso; con el doble de volumen cuatro todavía alcanzan. El clasificador 0,85 y 0,75 con un moderador desborda la cola, que es lo que anticipa ρ > 1. En los escenarios de volumen no se informan legítimas perdidas, porque cambian las publicaciones que llegan y no hay contra qué compararlas.

# Anexo C. Calibración de la escala

Tabla C1. Latencia de la operación actual según la escala, 40 réplicas de un mes por escala.

| Escala | Mediana de las latencias medianas (min) | IC del 95 % de esa mediana | Media (min) | Desvío entre meses (min) | Meses de más de 175 min | Percentil 90 de la latencia (min) | Ocupación |
|--------|---------|---------|--------|--------|--------|--------|--------|
| 55,5 | 113,1 | 111 a 116 | 114,2 | 6,2 | 0 % | 246 | 88,5 % |
| 56,0 | 119,7 | 116 a 124 | 120,7 | 10,3 | 0 % | 280 | 89,6 % |
| 56,5 | 127,0 | 122 a 131 | 131,1 | 21,7 | 5 % | 305 | 90,7 % |
| 57,0 | 138,9 | 132 a 142 | 149,1 | 48,8 | 10 % | 329 | 91,9 % |
| 57,3 | 146,0 | 138 a 153 | 165,3 | 70,8 | 12 % | 347 | 92,7 % |

Figura C1. Latencia mediana de cada mes simulado con un moderador, según la escala. La franja gris es la latencia mediana de los seis bloques de 30 días de la muestra.

![](figuras/f1_calibracion_escala.png){width=78%}

La escala 57 da una mediana más cercana a la observada, pero un percentil 90 más lejano y la misma inestabilidad; cambiarla movería el volumen un 0,5 % sin resolver el problema. Las escalas más bajas son estables pero representan una operación actual con 30 minutos de espera por encima del piso, en lugar de los 49 observados.

# Anexo D. Interacción entre palancas y efectos factoriales

Tabla D1. Cada palanca sola contra hoy y sumada a 2 moderadores + clasificador. Diferencia contra la alternativa sin la palanca, 73 réplicas apareadas, IC del 95 %.

| Palanca | Dónde | Nocivas evitadas (millones por mes) | Valor de las nocivas evitadas (miles de USD por mes) | Legítimas perdidas (miles de USD por mes) | Días de degradación (miles de USD por mes) | Ahorro neto (miles de USD por mes) |
|----------------|----------------|---------|---------|---------|---------|---------|
| Degradación 0,3 | sola, contra hoy | 143,5 ± 2,8 | 849,7 ± 16,4 | 188,8 ± 1,8 | 354,5 ± 1,5 | 312,2 ± 15,0 |
| Degradación 0,3 | sobre 2 moderadores + clasificador | 103,8 ± 1,0 | 614,8 ± 6,2 | 183,8 ± 1,3 | 354,5 ± 1,5 | 79,2 ± 6,1 |
| Fricción | sola, contra hoy | 82,9 ± 2,5 | 490,5 ± 14,9 | 164,4 ± 1,7 | 0 | 331,0 ± 14,0 |
| Fricción | sobre 2 moderadores + clasificador | 38,1 ± 0,6 | 225,5 ± 3,6 | 169,4 ± 1,3 | 0 | 57,9 ± 4,0 |

Como el clasificador nuevo no se probó con un moderador, el diseño 2⁴ completo no existe y se usaron dos diseños 2³ completos: A, sin el clasificador nuevo (moderadores, fricción y degradación), y B, con 2 moderadores (fricción, degradación y clasificador). El efecto es el promedio con el factor prendido menos el promedio con el factor apagado, réplica por réplica. Una interacción positiva en el costo indica que el ahorro de una palanca se achica cuando la otra está prendida.

Tabla D2. Efectos principales e interacciones, 73 réplicas, IC del 95 %.

| Diseño | Efecto | Costo (miles de USD por mes) | Nocivas (millones por mes) | Legítimas perdidas (puntos) |
|--------|--------------------------------|------------|------------|------------|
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

Con 2 moderadores, el clasificador 95/90 es la palanca de mayor efecto y la única que además recupera impresiones legítimas. La fricción y la degradación bajan el costo lo mismo, unos 108 miles de USD por mes, pero la degradación evita 105 millones de impresiones nocivas y la fricción 42. Todas las interacciones dobles son positivas en el costo.

# Anexo E. Sensibilidad: costos de las finalistas en cada condición

Tabla E1. Costo y legítimas perdidas de las tres finalistas, sobre 2 moderadores + clasificador, y latencia mediana de hoy, 73 réplicas por condición.

| Condición | Degradación 0,40: costo (miles de USD por mes) | Legítimas perdidas (%) | Degradación 0,3: costo | Legítimas perdidas (%) | Fricción: costo | Legítimas perdidas (%) | Latencia mediana de hoy (min) |
|----------------|--------|--------|--------|--------|--------|--------|--------|
| Base | 5.017 | 14,3 | 5.114 | 11,7 | 5.135 | 10,7 | 144 |
| Volumen bajo (×0,9) | 4.502 | 13,5 | 4.588 | 11,0 | 4.605 | 9,8 | 96 |
| Volumen alto (×1,1) | 5.557 | 16,2 | 5.665 | 13,7 | 5.692 | 12,6 | 1.880 |
| Campañas más fuertes (R 0,99) | 5.113 | 16,2 | 5.212 | 13,7 | 5.250 | 13,0 | 407 |
| Remoción ×0,5 | 5.325 | 15,2 | 5.430 | 12,7 | 5.437 | 11,8 | 207 |
| Remoción ×1,5 | 4.838 | 13,4 | 4.929 | 10,9 | 4.951 | 9,7 | 122 |
| Revisión de 10 s | 4.990 | 13,2 | 5.085 | 10,6 | 5.104 | 9,5 | 90 |
| Revisión de 40 s | 5.923 | 15,8 | 6.039 | 13,3 | 5.924 | 12,5 | 11.905 |
| Demora en mezcla | 5.037 | 14,6 | 5.134 | 12,1 | 5.159 | 11,1 | 169 |

# Anexo F. Cascadas grandes y fricción

Tabla F1. Propagación después del reenvío 20 de cada cascada, donde actúa la fricción.

| | Muestra (4.986 cascadas) | Simulado (hoy, 30 réplicas) |
|------------------------------------------------|----------------|----------------|
| Percentil 99 del tamaño (eventos) | 151 | 64 |
| Eventos que ocurren después del reenvío 20 | 50,1 % | 27,3 % |
| Proporción de nocivas entre esos eventos | 38,8 % (40,1 % en todos) | — |
| Parte de las impresiones que llega después del reenvío 20 | nocivas 39,3 %; legítimas 40,1 % | — |

En la muestra la propagación después del reenvío 20 es 1,83 veces la simulada. Si el modelo subestima esa cola en un mismo factor *k* para el beneficio y la pérdida de la fricción, harían falta *k* = 3,0 para que la fricción empatara con la degradación 0,40, y con ese *k* la fricción estaría muy por encima del tope. La degradación también actúa sobre las cascadas grandes, porque recorta el alcance de las cuentas grandes que las originan, así que la cuenta favorece a la fricción. El supuesto de que la subestimación afecta por igual a nocivas y legítimas es el que muestra la muestra, pero no se verificó con una corrida que agrande la cola.

# Anexo G. Evolución diaria y percentiles

Figura G1. Impresiones nocivas servidas por día, 30 réplicas de un mes, hoy y con la recomendada.

![](figuras/f3_nocivas_por_dia.png){width=88%}

Tabla G1. Percentiles de la latencia, de las cascadas y del peor episodio, 73 réplicas (promedio de las réplicas; entre paréntesis, el máximo).

| Indicador | Hoy | 2 moderadores + clasificador + degradación 0,3 | Recomendada (degradación 0,40) |
|------------------------------------------|------------|------------|------------|
| Latencia mediana (min) | 159 (481) | 91 (91) | 91 (91) |
| Percentil 90 de la latencia (min) | 353 (767) | 97 (99) | 96 (98) |
| Percentil 90 del tamaño de cascada (eventos) | 31 | 27 | 26 |
| Percentil 99 del tamaño de cascada (eventos) | 64 | 59 | 59 |
| Cascada más grande (eventos) | 145 (187) | 142 | 142 |
| Ocupación media | 0,93 (0,98) | 0,61 | 0,59 (0,61) |
| Ocupación en la hora pico | 1,00 | 0,80 | 0,78 |
| Ocupación en la hora valle | 0,75 | 0,33 | 0,32 |
| Cola media (ítems) | 168 (628) | 3 (5) | 2 (4) |
| Peor episodio: cola media (ítems) | 595 (1.311) | 15 (58) | 12 (48) |
| Peor episodio: cola máxima (ítems) | 756 (1.499) | 78 (222) | 69 (191) |
| Peor episodio: ocupación | 1,00 | 0,74 | 0,73 (0,82) |
| Peor episodio: publicaciones vivas, máximo | 288 (334) | 267 | 262 (300) |

En las 30 réplicas de la figura G1, con la recomendada se sirven en promedio 24,8 millones de impresiones nocivas por día contra 32,9 de hoy, y el peor día de las réplicas baja de 46,5 a 35,3 millones. La cola pasa de 500 ítems en el 11,1 % de las horas de hoy y en ninguna con la recomendada.

# Anexo H. La muestra: tamaños, llegadas, generaciones y latencia

Figura H1. (a) Distribución complementaria del tamaño de las cascadas, en escala log-log: el 40 % tiene un solo evento. (b) Publicaciones por hora del día, promedio de 180 días; la línea es la media de 1,16.

![](figuras/p1_tamanos_llegadas.png){width=96%}

Figura H2. (a) Minutos entre un reenvío y su hijo, con el ajuste gamma y la exponencial. (b) Minutos entre la marca y la acción de moderación, con el piso de 90.

![](figuras/p2_generaciones_latencia.png){width=96%}
