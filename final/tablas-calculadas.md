# Tablas calculadas para el informe final (tabla_final.py)

Réplicas apareadas por semilla: 73 (semillas 100 a 172). Bonferroni con k = 10 comparaciones contra la recomendada: cada intervalo al 99,50 %.

| Alternativa | Costo (miles USD/mes) | Legítimas perdidas (%) | Extremo superior IC (%) | Dentro del tope | Diferencia contra la recomendada (miles USD/mes), Bonferroni |
|---|---|---|---|---|---|
| 2 moderadores + clasificador + degradación 0,42 | 5.000 ± 18 | 14,7 ± 0,1 | 14,87 | sí | -17,3 ± 1,0 |
| 2 moderadores + clasificador + degradación 0,40 | 5.017 ± 18 | 14,3 ± 0,1 | 14,43 | sí | recomendada |
| 2 moderadores + clasificador + degradación 0,3 | 5.114 ± 18 | 11,7 ± 0,1 | 11,88 | sí | +96,3 ± 2,5 |
| 2 moderadores + clasificador + fricción | 5.135 ± 19 | 10,7 ± 0,1 | 10,79 | sí | +117,5 ± 10,2 |
| 2 moderadores + clasificador | 5.193 ± 20 | -1,8 ± 0,1 | -1,71 | sí | +175,4 ± 10,0 |
| 2 moderadores + fricción | 5.526 ± 20 | 12,4 ± 0,1 | 12,46 | sí | +508,2 ± 12,1 |
| 2 moderadores + degradación 0,3 | 5.548 ± 20 | 14,2 ± 0,1 | 14,32 | sí | +530,8 ± 7,8 |
| Fricción u20 r0,3 | 5.554 ± 21 | 12,1 ± 0,1 | 12,21 | sí | +536,2 ± 12,6 |
| Degradación 0,3 | 5.572 ± 20 | 13,9 ± 0,1 | 14,03 | sí | +555,0 ± 8,5 |
| 2 moderadores | 5.711 ± 22 | 1,3 ± 0,1 | 1,36 | sí | +693,3 ± 13,1 |
| Situación actual (1 moderador) | 5.885 ± 30 | 0,0 ± 0,0 | 0,00 | sí | +867,2 ± 25,7 |

Prueba de Friedman sobre las 11 alternativas dentro del tope: estadístico 714,9, p = 3.89e-147.
Rango medio (1 = la más barata en la réplica): 2 moderadores + clasificador + degradación 0,42: 1,00; 2 moderadores + clasificador + degradación 0,40: 2,00; 2 moderadores + clasificador + degradación 0,3: 3,19; 2 moderadores + clasificador + fricción: 3,81; 2 moderadores + clasificador: 5,00; 2 moderadores + fricción: 6,29; 2 moderadores + degradación 0,3: 7,21; Fricción u20 r0,3: 7,84; Degradación 0,3: 8,67; 2 moderadores: 10,00; Situación actual (1 moderador): 11,00

| Término del costo (miles USD/mes) | Hoy | Recomendada | Diferencia |
|---|---|---|---|
| Impresiones nocivas | 5.822,8 | 4.402,5 | -1.420,2 |
| Impresiones legítimas perdidas | 0,0 | 193,9 | +193,9 |
| Publicaciones legítimas bajadas | 31,5 | 4,8 | -26,8 |
| Ítems revisados | 14,4 | 18,4 | +4,0 |
| Moderadores | 15,8 | 31,7 | +15,8 |
| Días de degradación | 0,0 | 354,5 | +354,5 |
| Clasificador nuevo | 0,0 | 11,6 | +11,6 |
| Total | 5.884,5 | 5.017,3 | -867,2 |

| Salida, promedio de las réplicas | Hoy | Recomendada |
|---|---|---|
| Impresiones nocivas (millones/mes) | 983,6 | 743,7 |
| Publicaciones legítimas bajadas | 21.015,1 | 3.170,8 |
| Ítems revisados (reenvíos marcados) | 119.964,5 | 153.343,4 |
| Días de degradación cobrados | 0,0 | 2.954,1 |
| Latencia mediana (min) | 159,3 | 91,2 |
| Ocupación media | 92,6 | 59,2 |
| Cola media (ítems) | 168,5 | 2,2 |
| Publicaciones vivas, promedio | 194,7 | 165,0 |
| Publicaciones del mes | 47.475,7 | 47.477,7 |

| Alternativa | Conservador: 0,0011 USD | Intermedio (base): 0,0059 USD | Pesimista: 0,0980 USD | Precio desde el cual le gana a hoy (USD) |
|---|---|---|---|---|
| Situación actual (1 moderador) | 1.144 | 5.885 | 96.452 | — |
| Degradación 0,3 | 1.523 | 5.572 | 82.924 | 0,00374 |
| Fricción u20 r0,3 | 1.212 | 5.554 | 88.492 | 0,00193 |
| 2 moderadores | 1.137 | 5.711 | 93.082 | 0,00091 |
| 2 moderadores + degradación 0,3 | 1.535 | 5.548 | 82.222 | 0,00369 |
| 2 moderadores + fricción | 1.222 | 5.526 | 87.735 | 0,00197 |
| 2 moderadores + clasificador | 1.002 | 5.193 | 85.257 | cualquiera |
| 2 moderadores + clasificador + fricción | 1.127 | 5.135 | 81.692 | 0,00099 |
| 2 moderadores + clasificador + degradación 0,3 | 1.423 | 5.114 | 75.615 | 0,00238 |
| 2 moderadores + clasificador + degradación 0,42 | 1.434 | 5.000 | 73.119 | 0,00229 |
| 2 moderadores + clasificador + degradación 0,40 | 1.433 | 5.017 | 73.495 | 0,00231 |
