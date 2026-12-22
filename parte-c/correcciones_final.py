"""Corridas de las correcciones del tutor al TP3C, para el final (diciembre de 2026).

Uso, desde parte-c/:  ../.venv/bin/python correcciones_final.py <experimento> [procesos]

Experimentos: calibracion, optimizacion, evolucion, volumen, sensibilidad. Cada alternativa se guarda en
resultados/final/<experimento>/<alternativa>.csv. Si el archivo ya tiene algunas semillas, sólo se corren las
que faltan, así que se puede cortar y volver a lanzar. Todas las alternativas usan las mismas semillas que los
experimentos de la entrega (100 a 172), para que cada réplica siga apareada con la misma réplica de hoy.
"""
import json, os, sys, time
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd

for celda in json.load(open("simulador.ipynb", encoding="utf-8"))["cells"]:
    if "modelo" in celda["metadata"].get("tags", []):
        exec("".join(celda["source"]), globals())

DIAS, CALENTAMIENTO = 30, 2
SEMILLAS = list(range(100, 173))               # N = 73, el de la ronda 2
FINAL = "resultados/final"

PALANCAS = {"c2": dict(c=2), "fr": dict(umbral=20, reduccion=.3), "dg": dict(degradar=True, d=.3), "cl": dict(clasificador=(.95, .9))}

def vd(combo, **extra):
    """"c2+dg+cl" usa las intensidades de la ronda 2; "dg40" es degradación 0,40 y "fr20r45", umbral 20 y reducción 0,45."""
    v = dict(c=1)
    if combo != "hoy":
        for p in combo.split("+"):
            if p in PALANCAS:
                v.update(PALANCAS[p])
            elif p.startswith("dg"):
                v.update(degradar=True, d=int(p[2:]) / 100)
            elif p.startswith("fr"):
                u, r = p[2:].split("r")
                v.update(umbral=int(u), reduccion=int(r) / 100)
            else:
                raise ValueError(p)
    return {**v, **extra}

def replica(a):
    """Una réplica de un mes. Devuelve las mismas columnas que los experimentos de la entrega."""
    nombre, vd_, semilla, escenario, escala = a
    t0 = time.time()
    Pe = P if escala is None else con_escala(P, escala)
    r = RedBaires(Pe, vd_, semilla=semilla, escenario=escenario).correr(dias=DIAS, calentamiento=CALENTAMIENTO)
    try:
        controles(r); ok = "ok"
    except AssertionError as e:
        ok = str(e)
    return dict(alternativa=nombre, semilla=semilla, escala=Pe["escala"], **kpis(r), control=ok, segundos=time.time() - t0)

def log(carpeta, texto):
    with open(carpeta + ".log", "a", encoding="utf-8") as f:
        f.write(time.strftime("%Y-%m-%d %H:%M:%S ") + texto + "\n")

def correr(carpeta, alternativas, semillas, procesos, previo=None):
    """alternativas: nombre -> (vd, escenario, escala). previo: carpeta con réplicas ya corridas de la misma
    alternativa y condición, que se copian antes de correr las semillas que faltan."""
    os.makedirs(carpeta, exist_ok=True)
    for nombre, (vd_, esc, escala) in alternativas.items():
        ruta = f"{carpeta}/{nombre}.csv"
        hechas = pd.read_csv(ruta) if os.path.exists(ruta) else None
        if hechas is None and previo and os.path.exists(f"{previo}/{nombre}.csv"):
            hechas = pd.read_csv(f"{previo}/{nombre}.csv")
        faltan = [s for s in semillas if hechas is None or s not in set(hechas.semilla)]
        if not faltan:
            log(carpeta, f"{nombre}: ya estaba"); continue
        t0 = time.time()
        filas = pd.DataFrame(mapear(replica, [(nombre, vd_, s, esc, escala) for s in faltan], procesos))
        todo = filas if hechas is None else pd.concat([hechas, filas], ignore_index=True)
        todo.to_csv(ruta + ".tmp", index=False); os.replace(ruta + ".tmp", ruta)
        malos = int((filas.control != "ok").sum())
        log(carpeta, f"{nombre}: {len(filas)} réplicas nuevas en {time.time() - t0:.0f} s, controles fallidos: {malos}")

# Corrección 7: la situación actual con más réplicas, en la escala elegida y en las vecinas.
ESCALAS = (55.5, 56.0, 56.5, 57.0, 57.3)

# Correcciones 1 y 10: intensidades intermedias y descartadas sobre 2 moderadores + clasificador.
EXTRA_OPT = ["c2+dg42+cl"]                                   # intensidades que se agregan después de ver el primer barrido
def optimizacion():
    alts = {}
    for nombre in ("c2+dg35+cl", "c2+dg40+cl", "c2+dg45+cl", "c2+dg50+cl", "c2+fr20r45+cl", "c2+fr20r60+cl") + tuple(EXTRA_OPT):
        alts[nombre] = (vd(nombre), None, None)
    return alts

# Corrección 5: las condiciones de la tabla 10, con N = 73. Corrección 4: el volumen ×1,1.
CONDICIONES = {
    "volumen_0.9": dict(volumen=0.9), "volumen_1.1": dict(volumen=1.1),
    "campanias_R0.99": dict(m_coord=1.215),
    "remocion_x0.5": dict(factor_remocion=0.5), "remocion_x1.5": dict(factor_remocion=1.5),
    "revision_10s": dict(tiempo_revision_seg=10), "revision_40s": dict(tiempo_revision_seg=40),
    "demora_mezcla": dict(demora="mezcla"),
}
# c2+cl queda con las 30 réplicas de la entrega: nunca estuvo cerca de las dos primeras.
COMBOS_SENS = ["hoy", "c2+dg40+cl", "c2+dg+cl", "c2+fr+cl"]

# Corrección 6: la evolución dentro del mes, hora por hora y día por día.
def maximos_por_hora(serie, t_ini, t_fin):
    """Lo mismo que maximo_en(serie, h, h + 60) para cada hora, en una sola pasada."""
    t, v = map(np.array, zip(*serie))
    bordes = np.arange(t_ini, t_fin + 1, 60.0)
    i0 = np.maximum(np.searchsorted(t, bordes, side="right") - 1, 0)     # el valor vigente al empezar cada hora
    fin = np.searchsorted(t, bordes[1:], side="right")                    # hasta el último cambio dentro de la hora
    return np.array([v[a:b].max() for a, b in zip(i0[:-1], fin)])
def evolucion_una(a):
    nombre, vd_, semilla = a
    r = RedBaires(P, vd_, semilla=semilla)
    t_ini, t_fin = CALENTAMIENTO * 1440, (CALENTAMIENTO + DIAS) * 1440
    acum = []
    def muestrear():                                   # nocivas acumuladas al final de cada día medido
        for k in range(1, DIAS + 1):
            yield r.env.timeout(t_ini + 1440 * k - 1e-6 - r.env.now)
            acum.append(r.VR["nocivas"])
    r.env.process(muestrear())
    r.correr(dias=DIAS, calentamiento=CALENTAMIENTO)
    horas = np.arange(t_ini, t_fin, 60.0)
    filas = pd.DataFrame(dict(alternativa=nombre, semilla=semilla, hora=np.arange(len(horas)),
                              cola_media=promedios_por_hora(r.VE["cola"], t_ini, t_fin),
                              cola_max=maximos_por_hora(r.VE["cola"], t_ini, t_fin),
                              ocupacion=promedios_por_hora(r.VE["ocupados"], t_ini, t_fin) / r.VD["c"],
                              vivas_media=promedios_por_hora(r.VE["vivas"], t_ini, t_fin),
                              vivas_max=maximos_por_hora(r.VE["vivas"], t_ini, t_fin)))
    dias = pd.DataFrame(dict(alternativa=nombre, semilla=semilla, dia=np.arange(1, DIAS + 1), nocivas=np.diff([0.0] + acum)))
    tam = np.bincount(r.tamanos)                       # tamaños de las cascadas terminadas, para la corrección 8
    tamanos = pd.DataFrame(dict(alternativa=nombre, semilla=semilla, tamano=np.nonzero(tam)[0], cascadas=tam[tam > 0]))
    return filas, dias, tamanos

def evolucion(procesos, combos=("hoy", "c2+dg+cl", "c2+dg40+cl"), semillas=range(100, 130), extra=None):
    os.makedirs(f"{FINAL}/evolucion", exist_ok=True)
    tareas = {c: vd(c) for c in combos}
    tareas.update(extra or {})
    for nombre, v in tareas.items():
        ruta = f"{FINAL}/evolucion/{nombre}"
        if os.path.exists(ruta + "_horas.csv"):
            log(f"{FINAL}/evolucion", f"{nombre}: ya estaba"); continue
        t0 = time.time()
        res = mapear(evolucion_una, [(nombre, v, s) for s in semillas], procesos)
        pd.concat([h for h, _, _ in res]).to_csv(ruta + "_horas.csv", index=False)
        pd.concat([d for _, d, _ in res]).to_csv(ruta + "_dias.csv", index=False)
        pd.concat([t for _, _, t in res]).to_csv(ruta + "_tamanos.csv", index=False)
        log(f"{FINAL}/evolucion", f"{nombre}: {len(res)} réplicas en {time.time() - t0:.0f} s")

if __name__ == "__main__":
    que = sys.argv[1]
    procesos = int(sys.argv[2]) if len(sys.argv) > 2 else PROCESOS
    if que == "calibracion":
        correr(f"{FINAL}/calibracion", {f"escala_{e}": (dict(c=1), None, e) for e in ESCALAS}, list(range(100, 140)), procesos)
    elif que == "optimizacion":                    # [procesos] [réplicas] [alternativas...]
        semillas = SEMILLAS[:int(sys.argv[3])] if len(sys.argv) > 3 else SEMILLAS
        alts = optimizacion()
        if len(sys.argv) > 4:
            alts = {k: alts[k] for k in sys.argv[4:]}
        correr(f"{FINAL}/optimizacion", alts, semillas, procesos)
    elif que == "evolucion":
        evolucion(procesos)
    elif que in ("volumen", "sensibilidad"):
        # Primero las condiciones que pueden mover la decisión: el empate, el cambio de ganadora y la que más
        # sube las legítimas perdidas.
        orden = ["remocion_x0.5", "revision_40s", "campanias_R0.99", "volumen_0.9", "remocion_x1.5", "revision_10s", "demora_mezcla"]
        conds = ["volumen_1.1"] if que == "volumen" else orden
        for cond in conds:
            correr(f"{FINAL}/sensibilidad/{cond}", {c: (vd(c), CONDICIONES[cond], None) for c in COMBOS_SENS}, SEMILLAS,
                   procesos, previo=f"resultados/sensibilidad/{cond}")
    else:
        sys.exit(__doc__)
