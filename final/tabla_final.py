"""Tablas del informe final que no estaban calculadas en parte-c/correcciones-final.md · 9/12/2026.

1. Las alternativas dentro del tope contra la recomendada (2 moderadores + clasificador 95/90 + degradación 0,40),
   con diferencias apareadas por semilla y corrección de Bonferroni, y la prueba de Friedman.
2. El costo total por mes de hoy y de la recomendada, separado en sus términos: la FO armada con las VR.

Lee las corridas de parte-c/resultados (ronda 2 y final/optimizacion); no simula nada.
Uso, desde final/:  ../.venv/bin/python tabla_final.py
Deja el resultado en final/tablas-calculadas.md.
"""
import os, sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "parte-c"))
import analisis_final as af          # carga las celdas «modelo» del simulador y cambia el directorio a parte-c/
import numpy as np, pandas as pd
from scipy import stats

hoy = af.ronda2("hoy")
alts = {
    "Situación actual (1 moderador)": hoy,
    "Degradación 0,3": af.ronda2("dg"),
    "Fricción u20 r0,3": af.ronda2("fr"),
    "2 moderadores": af.ronda2("c2"),
    "2 moderadores + degradación 0,3": af.ronda2("c2+dg"),
    "2 moderadores + fricción": af.ronda2("c2+fr"),
    "2 moderadores + clasificador": af.ronda2("c2+cl"),
    "2 moderadores + clasificador + fricción": af.ronda2("c2+fr+cl"),
    "2 moderadores + clasificador + degradación 0,3": af.ronda2("c2+dg+cl"),
    "2 moderadores + clasificador + degradación 0,42": pd.read_csv("resultados/final/optimizacion/c2+dg42+cl.csv").set_index("semilla").sort_index(),
    "2 moderadores + clasificador + degradación 0,40": pd.read_csv("resultados/final/optimizacion/c2+dg40+cl.csv").set_index("semilla").sort_index(),
}
REC = "2 moderadores + clasificador + degradación 0,40"

def es(x, dec=1, signo=False):
    t = f"{x:+,.{dec}f}" if signo else f"{x:,.{dec}f}"
    return t.replace(",", "X").replace(".", ",").replace("X", ".")

costos, perdidas = {}, {}
for n, a in alts.items():
    c, p = af.por_replica(a, hoy)
    costos[n], perdidas[n] = c, p

comunes = sorted(set.intersection(*[set(c.index) for c in costos.values()]))
k = len(alts) - 1
alfa = 0.05 / k
lineas = [f"# Tablas calculadas para el informe final (tabla_final.py)\n",
          f"Réplicas apareadas por semilla: {len(comunes)} (semillas {comunes[0]} a {comunes[-1]}). "
          f"Bonferroni con k = {k} comparaciones contra la recomendada: cada intervalo al {es(100 * (1 - alfa), 2)} %.\n",
          "| Alternativa | Costo (miles USD/mes) | Legítimas perdidas (%) | Extremo superior IC (%) | Dentro del tope | Diferencia contra la recomendada (miles USD/mes), Bonferroni |",
          "|---|---|---|---|---|---|"]
filas = []
for n in alts:
    c, p = costos[n].loc[comunes], perdidas[n].loc[comunes]
    cm, ch = af.ic(c)
    pm, ph = af.ic(p)
    if n == REC:
        dif = "recomendada"
    else:
        d = (c - costos[REC].loc[comunes])
        m, h = af.ic(d, alfa)
        dif = f"{es(m, 1, True)} ± {es(h)}"
    filas.append((cm, f"| {n} | {es(cm, 0)} ± {es(ch, 0)} | {es(pm)} ± {es(ph)} | {es(pm + ph, 2)} | {'sí' if pm + ph <= 15 else 'no'} | {dif} |"))
for _, f in sorted(filas):
    lineas.append(f)

dentro = [n for n in alts if (af.ic(perdidas[n].loc[comunes])[0] + af.ic(perdidas[n].loc[comunes])[1]) <= 15]
M = np.column_stack([costos[n].loc[comunes].to_numpy() for n in dentro])
fr = stats.friedmanchisquare(*M.T)
rangos = pd.DataFrame(M, columns=dentro).rank(axis=1).mean().sort_values()
lineas += ["", f"Prueba de Friedman sobre las {len(dentro)} alternativas dentro del tope: estadístico {es(fr.statistic)}, p = {fr.pvalue:.2e}.",
           "Rango medio (1 = la más barata en la réplica): " + "; ".join(f"{n}: {es(r, 2)}" for n, r in rangos.items()), ""]

# El costo total separado en sus términos, hoy contra la recomendada.
C = af.P["C"]
def terminos(a):
    t = pd.DataFrame({
        "Impresiones nocivas": C["nociva"] * a.nocivas,
        "Impresiones legítimas perdidas": C["engagement"] * np.array([af.legitimas_perdidas(hoy.loc[i], a.loc[i]) for i in a.index]),
        "Publicaciones legítimas bajadas": C["falso_positivo"] * a.buenas_bajadas,
        "Ítems revisados": C["item"] * a["items"],
        "Moderadores": C["moderador_mes"] * a.c,
        "Días de degradación": C["degradar_dia"] * a.cuentas_dia,
        "Clasificador nuevo": C["clasificador_mes"] * a.clasificador_nuevo.astype(float),
    }, index=a.index) / 1e3
    return t.loc[comunes]
th, tr = terminos(hoy), terminos(alts[REC])
lineas += ["| Término del costo (miles USD/mes) | Hoy | Recomendada | Diferencia |", "|---|---|---|---|"]
for col in th.columns:
    lineas.append(f"| {col} | {es(th[col].mean())} | {es(tr[col].mean())} | {es(tr[col].mean() - th[col].mean(), 1, True)} |")
lineas.append(f"| Total | {es(th.sum(axis=1).mean())} | {es(tr.sum(axis=1).mean())} | {es((tr.sum(axis=1) - th.sum(axis=1)).mean(), 1, True)} |")

# Las salidas de la recomendada y de hoy que el informe cita.
lineas += ["", "| Salida, promedio de las réplicas | Hoy | Recomendada |", "|---|---|---|"]
for col, et, esc in [("nocivas", "Impresiones nocivas (millones/mes)", 1e6), ("buenas_bajadas", "Publicaciones legítimas bajadas", 1),
                     ("items", "Ítems revisados (reenvíos marcados)", 1), ("cuentas_dia", "Días de degradación cobrados", 1),
                     ("lat_mediana", "Latencia mediana (min)", 1), ("ocupacion", "Ocupación media", 0.01),
                     ("cola_media", "Cola media (ítems)", 1), ("vivas_media", "Publicaciones vivas, promedio", 1),
                     ("publicaciones", "Publicaciones del mes", 1)]:
    lineas.append(f"| {et} | {es(hoy.loc[comunes, col].mean() / esc)} | {es(alts[REC].loc[comunes, col].mean() / esc)} |")

salida = "\n".join(lineas) + "\n"
(AQUI / "tablas-calculadas.md").write_text(salida)
print(salida)

# Escenarios del precio de la impresión nociva (sin volver a simular) y precio de equilibrio contra hoy.
precios = {"Conservador": 0.0011, "Intermedio (base)": C["nociva"], "Pesimista": 0.098}
lineas2 = ["", "| Alternativa | " + " | ".join(f"{k}: {es(v, 4)} USD" for k, v in precios.items()) + " | Precio desde el cual le gana a hoy (USD) |",
           "|---|---|---|---|---|"]
filas2 = []
for n, a in alts.items():
    if n.startswith("Situación"):
        continue
    cs = []
    for k, v in precios.items():
        C2 = dict(C); C2["nociva"] = v
        cs.append(np.mean([af.costo_mes(a.loc[i], hoy.loc[i], C2) for i in comunes]) / 1e3)
    resto_a = np.mean([af.costo_mes(a.loc[i], hoy.loc[i], C) - C["nociva"] * a.loc[i, "nocivas"] for i in comunes])
    resto_h = np.mean([af.costo_mes(hoy.loc[i], hoy.loc[i], C) - C["nociva"] * hoy.loc[i, "nocivas"] for i in comunes])
    dn = hoy.loc[comunes, "nocivas"].mean() - a.loc[comunes, "nocivas"].mean()
    p_eq = (resto_a - resto_h) / dn
    filas2.append(f"| {n} | " + " | ".join(es(c, 0) for c in cs) + f" | {'cualquiera' if p_eq <= 0 else es(p_eq, 5)} |")
costos_hoy = []
for k, v in precios.items():
    C2 = dict(C); C2["nociva"] = v
    costos_hoy.append(np.mean([af.costo_mes(hoy.loc[i], hoy.loc[i], C2) for i in comunes]) / 1e3)
lineas2.append("| Situación actual (1 moderador) | " + " | ".join(es(c, 0) for c in costos_hoy) + " | — |")
lineas2 += filas2
salida2 = "\n".join(lineas2) + "\n"
with open(AQUI / "tablas-calculadas.md", "a") as fh:
    fh.write(salida2)
print(salida2)
