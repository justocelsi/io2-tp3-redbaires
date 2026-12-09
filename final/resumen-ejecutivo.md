---
title: "RedBaires: qué hacer contra la difusión de rumores"
subtitle: "Resumen ejecutivo"
---

Grupo 05 · 11.87 Investigación de Operaciones II · ITBA · 22 de diciembre de 2026. Justo Conrado Celsi (65548), Ian Erlij (62736) y Gonzalo Ian Haro (65811). Tutor: Matías Premio Prado.

La Dirección de RedBaires pidió evaluar cuatro medidas contra la difusión de publicaciones nocivas: sumar moderadores, reemplazar el clasificador Centinela por uno de precisión 0,95 y recall 0,90, agregar fricción a los reenvíos de las cascadas grandes y degradar el alcance de las publicaciones que el detector marca como parte de una campaña coordinada. El objetivo fue recomendar la combinación de menor costo total mensual que no haga perder más del 15 % de las impresiones legítimas que la plataforma sirve hoy. El costo total incluye el daño de cada impresión nociva servida, el valor de las impresiones legítimas perdidas y de las publicaciones legítimas bajadas por error, la revisión, los sueldos de los moderadores, el clasificador y la degradación.

Hoy la plataforma sirve unos 984 millones de impresiones nocivas por mes. Su daño explica el 99 % de un costo total de 5.885 miles de USD por mes, y el único moderador trabaja al 93 % de su capacidad, tan cerca de la saturación que un 10 % más de volumen lo desborda.

**Se recomienda operar con 2 moderadores, adoptar el clasificador 95/90 y degradar en 0,40 el alcance de las publicaciones detectadas como parte de una campaña.**

Tabla 1. La recomendación contra la situación actual, en promedio de 73 meses simulados por alternativa. El ± es el intervalo de confianza del 95 % de la diferencia.

| | Hoy | Con la recomendación | Diferencia |
|--------------------------------------------|----------|----------------|--------------|
| Costo total (miles de USD por mes) | 5.885 | 5.017 | −867 ± 18 |
| Impresiones nocivas servidas (millones por mes) | 984 | 744 | −240 (−24 %) |
| Impresiones legítimas perdidas (% de las de hoy) | — | 14,3 % | tope: 15 % |
| Latencia mediana de moderación (minutos) | 144 | 91 | piso: 90 |

Las demás combinaciones que respetan el tope cuestan más por mes: la misma con una degradación de 0,3, 96 miles de USD más; con fricción en lugar de degradación, 118 miles más; y los 2 moderadores con el clasificador, sin una tercera medida, 175 miles más. Aplicar a la vez fricción y degradación hace perder más del 21 % de las impresiones legítimas.

La recomendación depende de tres condiciones que la empresa no controla. Si la carga crece, sea por un 10 % más de volumen, por campañas coordinadas más fuertes o porque la moderación remueve la mitad de lo que remueve hoy, la degradación de 0,40 supera el tope y conviene bajarla a 0,3, que lo respeta en las ocho condiciones evaluadas. Si cada revisión pasa a tardar 40 segundos, conviene la fricción, que en esa condición cuesta 115 miles de USD menos por mes que la degradación. Y si el daño de una impresión nociva fuera el mínimo de su rango, 0,0011 USD, alcanzaría con los 2 moderadores y el clasificador.

El segundo moderador y el clasificador conviene adoptarlos ya, porque le ganan a la situación actual con cualquier precio de la impresión nociva. La degradación puede manejarse como una perilla: 0,40 con la carga de hoy y 0,3 si sube el volumen o se refuerzan las campañas.
