# RedBaires · simulador del TP3 · Grupo 05

11.87 Investigación de Operaciones II, ITBA, 2º cuatrimestre de 2026. Justo Conrado Celsi (65548), Ian Erlij
(62736) y Gonzalo Ian Haro (65811). Tutor: Matías Premio Prado.

Simulador de eventos discretos en Python con SimPy. La equivalencia entre cada bloque de AnyLogic y el código
está en el informe final, sección 2.3.1.

## Qué hay

| Archivo | Qué es |
|---|---|
| `simulador/simulador.ipynb` | el modelo: parámetros desde los datos, la clase del simulador, los pases a mano, la validación, el cálculo de N y el stress test. Ya está ejecutado: se puede leer sin correrlo |
| `simulador/experimentos.ipynb` | las dos rondas de la experimentación (cada palanca sola y las 12 combinaciones), con el análisis |
| `simulador/correcciones_final.py` | las corridas posteriores a la entrega C: calibración de la escala, optimización de la intensidad, evolución hora por hora, volumen ×1,1 y sensibilidad con 73 réplicas |
| `simulador/analisis_final.py` | lee esas corridas e imprime las tablas y las figuras del informe final |
| `simulador/analisis_ronda2.py`, `simulador/cuentas_grandes.py` | la tabla y la figura de la ronda 2, y las pérdidas por tipo de cuenta |
| `simulador/sensibilidad.py`, `simulador/analisis_sensibilidad.py` | la primera sensibilidad, con 30 réplicas (entrega C) |
| `simulador/demo_defensa.py` | la demo de la defensa: un mes de hoy contra la recomendada, con la misma semilla |
| `simulador/resultados/` | las réplicas ya corridas, en CSV, de donde salen todos los números del informe |
| `datos/` | la muestra de cascadas y el archivo de parámetros y costos de la cátedra |

## Cómo se corre

Con Python 3.11 o más nuevo:

```
pip install -r requirements.txt
cd simulador
python demo_defensa.py                  # un mes de hoy contra la recomendada, menos de un minuto
python demo_defensa.py --volumen 1.1    # otras opciones: --revision 40, --remocion 0.5, --d 0.3
python analisis_final.py                # las tablas y figuras del informe, desde resultados/
jupyter notebook simulador.ipynb
```

Los notebooks y los scripts se pueden abrir desde cualquier carpeta: buscan solos el modelo y los datos, siempre que
`simulador/` y `datos/` queden juntas, como vienen en el zip. En Colab alcanza con subir este zip a la sesión, abrir el
notebook y correr antes `%pip install simpy`.
Un mes simulado tarda unos 40 segundos. Las corridas completas son largas (la ronda 2, 12 combinaciones por 73
réplicas, lleva unas 10 horas en un solo proceso), por eso se entregan ya corridas en `resultados/`; los
scripts que corren réplicas retoman donde quedaron. En Linux las
réplicas corren en paralelo (`PROCESOS`, en la primera celda de `simulador.ipynb`); en Windows y en Mac corren en
serie, así que la demo tarda más o menos el doble.
