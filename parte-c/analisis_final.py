"""Análisis de las correcciones del tutor al TP3C (para el final). Lee lo que dejó correcciones_final.py en
resultados/final/ y las rondas de la entrega, imprime las tablas y guarda las figuras en figuras-final/.
Cada parte corre sólo si sus corridas ya están.

Uso, desde parte-c/:  ../.venv/bin/python analisis_final.py [parte ...]
Partes: calibracion, interaccion, factorial, optimizacion, sensibilidad, evolucion, percentiles, cascadas.
"""
import itertools, json, os, sys
import numpy as np, pandas as pd
from scipy import stats
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

os.chdir(os.path.dirname(os.path.abspath(__file__)))
for celda in json.load(open("simulador.ipynb", encoding="utf-8"))["cells"]:
    if "modelo" in celda["metadata"].get("tags", []):
        exec("".join(celda["source"]), globals())

TOPE = 0.15
DIAS_MES = 30
FINAL, FIG = "resultados/final", "figuras-final"
os.makedirs(FIG, exist_ok=True)
DE_RONDA1 = {"hoy": "hoy", "c2": "c2", "fr": "friccion_u20_r3", "dg": "degradacion_3", "c2+cl": "clasificador_95_90_c2"}
COLOR = {"hoy": "#f47230", "rec": "#257de0"}               # orden categórico validado: azul, naranja
plt.rcParams.update({"font.size": 12, "axes.titlesize": 13, "axes.labelsize": 12, "xtick.labelsize": 11,
                     "ytick.labelsize": 11, "legend.fontsize": 11, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.grid": True, "grid.color": "#e3e3e3", "grid.linewidth": 0.6})
pd.set_option("display.width", 220); pd.set_option("display.max_columns", 30)

def ic(x, alfa=0.05):
    x = np.asarray(x, float); h = stats.t.ppf(1 - alfa / 2, len(x) - 1) * x.std(ddof=1) / np.sqrt(len(x))
    return x.mean(), h

def fmt(x, dec=1):
    m, h = ic(x); return f"{m:,.{dec}f} ± {h:,.{dec}f}"

def ronda2(combo):
    """Las 73 réplicas de la ronda 2 (las semillas 100 a 129 de las que vienen de la ronda 1)."""
    df = pd.read_csv(f"resultados/ronda2/{combo}.csv")
    if combo in DE_RONDA1:
        df = pd.concat([pd.read_csv(f"resultados/ronda1/{DE_RONDA1[combo]}.csv"), df])
    return df.set_index("semilla").sort_index()

def por_replica(a, hoy, C=None):
    C = C or P["C"]
    s = hoy.index.intersection(a.index)
    costo = pd.Series([costo_mes(a.loc[i], hoy.loc[i], C) for i in s], index=s) / 1e3
    perd = pd.Series([legitimas_perdidas(hoy.loc[i], a.loc[i]) / hoy.loc[i, "legitimas"] for i in s], index=s) * 100
    return costo, perd

# --------------------------------------------------------------------------- 7. calibración
OBS_MESES = None
def calibracion():
    global OBS_MESES
    d = pd.read_csv(RUTA_MUESTRA).drop_duplicates("event_id")
    m = d[d.moderation_flag == 1].copy()
    m["t"] = pd.to_datetime(m.forward_datetime, errors="coerce")
    m = m[(m.moderation_latency_min > 0) & (m.moderation_latency_min < 1440) & (m.t.dt.year < 2030)]
    bloque = (m.t - m.t.min()).dt.days // 30                   # bloques de 30 días, como un mes simulado
    OBS_MESES = m.groupby(bloque).moderation_latency_min.median()
    sem = m.groupby(m.t.dt.to_period("W")).moderation_latency_min.median()
    print(f"Datos: latencia mediana {m.moderation_latency_min.median():.1f} min, p90 {m.moderation_latency_min.quantile(.9):.1f}")
    print("  por bloque de 30 días:", OBS_MESES.round(1).tolist(), f"  semanas: {sem.min():.1f} a {sem.max():.1f}")
    lo, hi = OBS_MESES.min(), OBS_MESES.max()
    partes = []
    carpeta = f"{FINAL}/calibracion"
    if os.path.isdir(carpeta):
        for f in sorted(os.listdir(carpeta)):
            partes.append(pd.read_csv(f"{carpeta}/{f}"))
    hoy = ronda2("hoy").reset_index().assign(escala=57.3, alternativa="ronda2_hoy")
    filas = []
    for (nombre, x) in [(f"{e:.1f} (40 réplicas nuevas)", p) for p in partes for e in [p.escala.iloc[0]]] + [("57.3 (hoy de la ronda 2)", hoy)]:
        lat = np.sort(x.lat_mediana.to_numpy()); n = len(lat)
        k = int(stats.binom.ppf(0.025, n, 0.5))               # IC 95 % de la mediana por estadísticos de orden
        filas.append({"escala": nombre, "N": n, "mediana de las medianas": round(np.median(lat), 1),
                      "IC 95 % de la mediana": f"{lat[k - 1]:.0f} a {lat[n - k]:.0f}",
                      "media": round(lat.mean(), 1), "desvío": round(lat.std(ddof=1), 1),
                      f"meses en {lo:.0f}-{hi:.0f} (%)": round(100 * ((lat >= lo) & (lat <= hi)).mean()),
                      "meses > 175 (%)": round(100 * (lat > 175).mean()),
                      "p90 de latencia (mediana)": round(x.lat_p90.median(), 0),
                      "ocupación": round(x.ocupacion.mean(), 3), "cola media": round(x.cola_media.median(), 0)})
    t = pd.DataFrame(filas); print(t.to_string(index=False)); t.to_csv(f"{FINAL}/calibracion_resumen.csv", index=False)
    if partes:
        todo = pd.concat(partes + [hoy[hoy.semilla < 140].assign(escala=57.3)])
        fig, ax = plt.subplots(figsize=(9, 5.2))
        esc = sorted(todo.escala.unique())
        datos = [todo[todo.escala == e].lat_mediana for e in esc]
        ax.boxplot(datos, positions=range(len(esc)), widths=.5, showfliers=True,
                   medianprops=dict(color=COLOR["rec"], lw=2), flierprops=dict(marker="o", ms=5, mfc="none", mec="#777"))
        ax.axhspan(lo, hi, color="#cccccc", alpha=.6, lw=0,
                   label=f"latencia mediana de los 6 meses observados: de {lo:.0f} a {hi:.0f} min".replace(".", ","))
        ax.legend(loc="upper left", frameon=False)
        ax.set_xticks(range(len(esc)), [f"{e:.1f}".replace(".", ",") for e in esc])
        ax.set_yscale("log"); ax.set_yticks([90, 100, 125, 150, 200, 300, 500])
        ax.yaxis.set_major_formatter(matplotlib.ticker.ScalarFormatter()); ax.yaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
        ax.set_xlabel("Escala (veces el volumen de la muestra)"); ax.set_ylabel("Latencia mediana del mes (min), escala log.")
        ax.set_title("Latencia mediana de cada mes simulado con 1 moderador, 40 réplicas por escala")
        fig.tight_layout(); fig.savefig(f"{FIG}/f1_calibracion_escala.png", dpi=200); plt.close(fig)

# --------------------------------------------------------------------------- 2. interacción entre palancas
def interaccion():
    hoy, C = ronda2("hoy"), P["C"]
    def comp(combo):
        a = ronda2(combo).loc[hoy.index]
        return pd.DataFrame({"impresiones nocivas": C["nociva"] * a.nocivas,
                             "legítimas perdidas": C["engagement"] * ((hoy.legitimas - a.legitimas) + a.friccion_legit),
                             "buenas bajadas e ítems": C["falso_positivo"] * a.buenas_bajadas + C["item"] * a["items"],
                             "días de degradación cobrados": C["degradar_dia"] * a.cuentas_dia,
                             "nocivas (M)": a.nocivas * 1e3 / 1e6}) / 1e3     # todo en miles de USD; nocivas en millones
    filas = []
    for palanca, sola, sin, con in (("degradación", "dg", "c2+cl", "c2+dg+cl"), ("fricción", "fr", "c2+cl", "c2+fr+cl")):
        for donde, b, a in (("sola, contra hoy", "hoy", sola), ("sumada a 2 moderadores + clasificador", sin, con)):
            dif = comp(a) - (comp(b) if b != "hoy" else comp("hoy"))
            fila = {"palanca": palanca, "dónde": donde}
            for col in dif.columns:
                fila[col] = fmt(dif[col])
            fila["costo total"] = fmt(dif.drop(columns="nocivas (M)").sum(axis=1))
            filas.append(fila)
    t = pd.DataFrame(filas); print(t.to_string(index=False)); t.to_csv(f"{FINAL}/interaccion.csv", index=False)

# --------------------------------------------------------------------------- 10. efectos factoriales
def factorial():
    hoy = ronda2("hoy")
    Y = {}
    for combo in ["hoy", "dg", "fr", "fr+dg", "c2", "c2+dg", "c2+fr", "c2+fr+dg", "c2+cl", "c2+dg+cl", "c2+fr+cl", "c2+fr+dg+cl"]:
        a = ronda2(combo).loc[hoy.index]
        costo, perd = por_replica(a, hoy)
        Y[combo] = pd.DataFrame({"costo (miles USD/mes)": costo, "nocivas (M)": a.nocivas / 1e6, "legítimas perdidas (pp)": perd})
    def nombre(on):
        return "+".join(p for p in ("c2", "fr", "dg", "cl") if p in on) or "hoy"
    salida = []
    for diseno, factores, fijo in (("A: sin clasificador nuevo", ("c2", "fr", "dg"), ()), ("B: con 2 moderadores", ("fr", "dg", "cl"), ("c2",))):
        for k in range(1, 4):
            for ef in itertools.combinations(factores, k):
                fila = {"diseño": diseno, "efecto": " × ".join(ef)}
                for var in Y["hoy"].columns:
                    tot = 0
                    for niv in itertools.product((0, 1), repeat=3):
                        on = [f for f, n in zip(factores, niv) if n] + list(fijo)
                        tot = tot + np.prod([1 if f in on else -1 for f in ef]) * Y[nombre(on)][var]
                    fila[var] = fmt(tot / 4)                 # efecto = contraste / 2^(k-1)
                salida.append(fila)
    t = pd.DataFrame(salida); print(t.to_string(index=False)); t.to_csv(f"{FINAL}/factorial.csv", index=False)

# --------------------------------------------------------------------------- 1 y 10. intensidades intermedias
def optimizacion():
    carpeta = f"{FINAL}/optimizacion"
    if not os.path.isdir(carpeta):
        return
    hoy = ronda2("hoy")
    alts = {"c2+cl": ronda2("c2+cl"), "c2+dg30+cl": ronda2("c2+dg+cl"), "c2+fr20r30+cl": ronda2("c2+fr+cl")}
    for f in sorted(os.listdir(carpeta)):
        if f.endswith(".csv"):
            alts[f[:-4]] = pd.read_csv(f"{carpeta}/{f}").set_index("semilla").sort_index()
    costos, filas = {}, []
    for nombre, a in alts.items():
        costo, perd = por_replica(a, hoy)
        costos[nombre] = costo
        pm, ph = ic(perd)
        filas.append(dict(alternativa=nombre, N=len(costo), costo=fmt(costo), costo_medio=costo.mean(), nocivas=fmt(a.nocivas / 1e6),
                          perdidas=f"{pm:.1f} ± {ph:.1f}", perdidas_media=pm, perdidas_sup=pm + ph, dentro=pm + ph <= TOPE * 100))
    t = pd.DataFrame(filas).sort_values("costo_medio")
    ref = costos["c2+dg30+cl"]
    t["contra la recomendada"] = [fmt((costos[n] - ref).dropna()) if n != "c2+dg30+cl" else "" for n in t.alternativa]
    print(t.drop(columns=["costo_medio", "perdidas_media", "perdidas_sup"]).to_string(index=False))
    t.to_csv(f"{FINAL}/optimizacion_resumen.csv", index=False)
    # La degradación: legítimas perdidas y costo contra la intensidad, y la intensidad que toca el tope.
    dg = t[t.alternativa.str.startswith("c2+dg")].copy()
    dg["d"] = dg.alternativa.str.extract(r"dg(\d+)").astype(float)[0] / 100
    dg = dg.sort_values("d")
    if len(dg) >= 3:
        d_tope = np.interp(TOPE * 100, dg.perdidas_media, dg.d)        # la curva es cóncava: interpolación entre vecinos
        d_sup = np.interp(TOPE * 100, dg.perdidas_sup, dg.d)
        print(f"\nel tope del 15 % se toca en d ≈ {d_tope:.3f} con la media de las legítimas perdidas,"
              f" y en d ≈ {d_sup:.3f} con el extremo superior del IC")
        dif = {n: ic((costos[n] - ref).dropna()) if n != "c2+dg30+cl" else (0.0, 0.0) for n in dg.alternativa}
        dm = np.array([dif[n][0] for n in dg.alternativa]); dh = np.array([dif[n][1] for n in dg.alternativa])
        ph = (dg.perdidas_sup - dg.perdidas_media).to_numpy()
        col = np.where(dg.perdidas_sup <= TOPE * 100, COLOR["rec"], "#9a9a9a")
        fig, ejes = plt.subplots(1, 2, figsize=(11.5, 4.6))
        ejes[0].plot(dg.d, dm, "-", color=COLOR["rec"], lw=2, zorder=1)
        ejes[0].errorbar(dg.d, dm, yerr=dh, fmt="none", ecolor="#555", capsize=4, zorder=2)
        ejes[0].scatter(dg.d, dm, c=col, s=70, zorder=3)
        ejes[0].set_ylabel("Diferencia de costo contra d = 0,30\n(miles de USD por mes, apareada)")
        ejes[1].plot(dg.d, dg.perdidas_media, "-", color=COLOR["rec"], lw=2, zorder=1)
        ejes[1].errorbar(dg.d, dg.perdidas_media, yerr=ph, fmt="none", ecolor="#555", capsize=4, zorder=2)
        ejes[1].scatter(dg.d, dg.perdidas_media, c=col, s=70, zorder=3)
        ejes[1].axhline(15, ls="--", color="#b8483b"); ejes[1].text(dg.d.min(), 15.2, "tope 15 %", color="#b8483b", fontsize=11)
        ejes[1].set_ylabel("Legítimas perdidas (% de las de hoy)")
        for ax in ejes:
            ax.set_xticks(dg.d, [f"{x:.2f}".replace(".", ",") for x in dg.d]); ax.set_xlabel("Intensidad de la degradación d")
        ejes[1].text(0.98, 0.04, "en gris, pasan el tope del 15 %", transform=ejes[1].transAxes, ha="right", fontsize=10, color="#555")
        fig.suptitle("2 moderadores + clasificador 95/90 + degradación, según la intensidad, con IC del 95 %", fontsize=13)
        fig.tight_layout(); fig.savefig(f"{FIG}/f2_intensidad_degradacion.png", dpi=200); plt.close(fig)

# --------------------------------------------------------------------------- 5 y 4. sensibilidad con N = 73
CONDICIONES = {"base": "Base (ronda 2)", "volumen_0.9": "Volumen bajo (×0,9)", "volumen_1.1": "Volumen alto (×1,1)",
               "campanias_R0.99": "Campañas con R 0,99", "remocion_x0.5": "Remoción ×0,5", "remocion_x1.5": "Remoción ×1,5",
               "revision_10s": "Revisión de 10 s", "revision_40s": "Revisión de 40 s", "demora_mezcla": "Demora entre generaciones: mezcla"}
NOMBRES = {"c2+dg40+cl": "2 mod. + degradación 0,40 + clasif.", "c2+dg+cl": "2 mod. + degradación 0,3 + clasif.",
           "c2+fr+cl": "2 mod. + fricción + clasif.", "c2+cl": "2 mod. + clasif."}

def ronda2_o_final(combo):
    if combo == "c2+dg40+cl":
        ruta = f"{FINAL}/optimizacion/c2+dg40+cl.csv"
        return pd.read_csv(ruta).set_index("semilla").sort_index() if os.path.exists(ruta) else None
    return ronda2(combo)

def sensibilidad():
    filas, pares = [], []
    for cond, etiqueta in CONDICIONES.items():
        if cond == "base":
            leer = ronda2_o_final
        else:
            carpeta = f"{FINAL}/sensibilidad/{cond}"
            if not os.path.exists(f"{carpeta}/hoy.csv"):
                continue
            leer = lambda c, carpeta=carpeta: pd.read_csv(f"{carpeta}/{c}.csv").set_index("semilla").sort_index() if os.path.exists(f"{carpeta}/{c}.csv") else None
        hoy = leer("hoy")
        costos, perds = {}, {}
        for combo in NOMBRES:
            a = leer(combo)
            if a is None:
                continue
            costos[combo], perds[combo] = por_replica(a, hoy)
        dentro = {c: perds[c].mean() + ic(perds[c])[1] <= TOPE * 100 for c in costos}
        orden = sorted([c for c in costos if dentro[c]], key=lambda c: costos[c].mean())
        for combo in costos:
            filas.append(dict(condicion=etiqueta, alternativa=NOMBRES[combo], N=len(costos[combo]), costo=fmt(costos[combo], 0),
                              perdidas=fmt(perds[combo]), dentro=dentro[combo], lat_hoy=round(hoy.lat_mediana.median(), 0)))
        par = dict(condicion=etiqueta, gana=NOMBRES[orden[0]] if orden else "")
        for a, b, col in (("c2+fr+cl", "c2+dg+cl", "fricción − degradación 0,3"), ("c2+fr+cl", "c2+dg40+cl", "fricción − degradación 0,40"),
                          ("c2+dg+cl", "c2+dg40+cl", "degradación 0,3 − 0,40")):
            if a in costos and b in costos:
                d = (costos[a] - costos[b]).dropna()
                par[col] = f"{fmt(d)} (N = {len(d)})"
        pares.append(par)
    t = pd.DataFrame(filas); print(t.to_string(index=False)); t.to_csv(f"{FINAL}/sensibilidad_resumen.csv", index=False)
    t2 = pd.DataFrame(pares).fillna(""); print(); print(t2.to_string(index=False)); t2.to_csv(f"{FINAL}/sensibilidad_pares.csv", index=False)

# --------------------------------------------------------------------------- 6. evolución dentro del mes
def evolucion(rec="c2+dg40+cl", etiqueta_rec="2 mod. + clasif. 95/90 + degradación 0,40"):
    base = f"{FINAL}/evolucion"
    if not os.path.exists(f"{base}/hoy_horas.csv") or not os.path.exists(f"{base}/{rec}_horas.csv"):
        return
    H = {k: pd.read_csv(f"{base}/{k}_horas.csv") for k in ("hoy", rec)}
    D = {k: pd.read_csv(f"{base}/{k}_dias.csv") for k in ("hoy", rec)}
    nombres = {"hoy": "Hoy", rec: "Recomendada"}
    colores = {"hoy": COLOR["hoy"], rec: COLOR["rec"]}
    n_rep = H["hoy"].semilla.nunique()
    # La corrida arranca un lunes y descarta 2 días de calentamiento: el día 1 medido es miércoles.
    def findes(ax, en_dias=True):
        for k in range(1, DIAS_MES + 1):
            if (k + 1) % 7 in (5, 6):
                x0 = k - 0.5 if en_dias else k - 1
                ax.axvspan(x0, x0 + 1, color="#efefef", lw=0, zorder=0)
    subt = f"Recomendada = {etiqueta_rec}. En gris, sábados y domingos."

    fig, ax = plt.subplots(figsize=(10, 5.4))
    findes(ax)
    for k in ("hoy", rec):
        g = D[k].groupby("dia").nocivas
        ax.plot(g.mean().index, g.mean() / 1e6, color=colores[k], lw=2, label=f"{nombres[k]}: promedio de las réplicas")
        ax.plot(g.max().index, g.max() / 1e6, color=colores[k], lw=1.2, ls="--", label=f"{nombres[k]}: máximo de las réplicas")
    ax.set_xlabel("Día del mes medido (el día 1 es miércoles)"); ax.set_ylabel("Impresiones nocivas servidas por día (millones)")
    ax.set_ylim(bottom=0); ax.set_xlim(0.5, DIAS_MES + 0.5); ax.legend(loc="lower left", frameon=False, ncol=2)
    ax.set_title(f"Impresiones nocivas por día, {n_rep} réplicas de un mes\n{subt}", fontsize=12)
    fig.tight_layout(); fig.savefig(f"{FIG}/f3_nocivas_por_dia.png", dpi=200); plt.close(fig)

    paneles = [("cola_media", "cola_max", "Ítems en la cola de moderación"), ("ocupacion", None, "Ocupación de los moderadores"),
               ("vivas_media", "vivas_max", "Publicaciones vivas")]
    fig, ejes = plt.subplots(3, 1, figsize=(11, 10.5), sharex=True)
    for ax, (media, maximo, titulo) in zip(ejes, paneles):
        findes(ax, en_dias=False)
        for k in ("hoy", rec):
            g = H[k].groupby("hora")
            ax.plot(g[media].mean().index / 24, g[media].mean(), color=colores[k], lw=1.6, label=f"{nombres[k]}: promedio de las réplicas")
            col = maximo or media
            ax.plot(g[col].max().index / 24, g[col].max(), color=colores[k], lw=0.9, ls="--", alpha=.8,
                    label=f"{nombres[k]}: máximo de las réplicas")
        ax.set_title(titulo, loc="left"); ax.set_ylim(bottom=0)
    ejes[1].set_ylim(0, 1.05); ejes[1].yaxis.set_major_formatter(matplotlib.ticker.PercentFormatter(1.0))
    ejes[-1].set_xlabel("Días transcurridos del mes medido, hora por hora (empieza un miércoles a las 0 h)"); ejes[-1].set_xlim(0, DIAS_MES)
    h, l = ejes[0].get_legend_handles_labels()
    fig.legend(h, l, loc="upper center", ncol=2, frameon=False, bbox_to_anchor=(0.5, 0.945))
    fig.suptitle(f"Variables de estado hora por hora, {n_rep} réplicas de un mes\n{subt}", fontsize=12, y=0.995)
    fig.subplots_adjust(top=0.86, bottom=0.06, left=0.08, right=0.98, hspace=0.28); fig.savefig(f"{FIG}/f4_estado_por_hora.png", dpi=200); plt.close(fig)

    filas = []
    for k in ("hoy", rec):
        g = D[k].groupby("semilla").nocivas
        h = H[k]
        filas.append({"alternativa": nombres[k], "nocivas por día, promedio (M)": round(D[k].nocivas.mean() / 1e6, 1),
                      "peor día (M)": round(D[k].nocivas.max() / 1e6, 1),
                      "cola, máximo de una hora": int(h.cola_max.max()), "horas con la cola > 500 (%)": round(100 * (h.cola_media > 500).mean(), 1),
                      "horas al 100 % de ocupación (%)": round(100 * (h.ocupacion > .999).mean(), 1),
                      "vivas, máximo": int(h.vivas_max.max())})
    t = pd.DataFrame(filas); print(t.to_string(index=False)); t.to_csv(f"{FINAL}/evolucion_resumen.csv", index=False)

# --------------------------------------------------------------------------- 6. peor episodio y percentiles
def percentiles():
    """Peor episodio y percentiles que ya calcula el simulador, para hoy y las dos versiones de la recomendada."""
    filas = []
    for combo in ("hoy", "c2+dg+cl", "c2+dg40+cl"):
        a = ronda2_o_final(combo)
        if a is None:
            continue
        fila = {"alternativa": combo, "N": len(a)}
        for col, nombre in (("lat_mediana", "latencia mediana (min)"), ("lat_p90", "latencia p90 (min)"),
                            ("tam_p90", "cascada p90"), ("tam_p99", "cascada p99"), ("tam_max", "cascada máxima"),
                            ("ocupacion", "ocupación media"), ("ocup_hora_max", "ocupación de la hora pico"),
                            ("ocup_hora_min", "ocupación de la hora valle"), ("cola_media", "cola media"),
                            ("pe_cola_media", "peor episodio: cola media"), ("pe_cola_max", "peor episodio: cola máxima"),
                            ("pe_ocupacion", "peor episodio: ocupación"), ("pe_vivas_max", "peor episodio: vivas máximas")):
            fila[nombre] = f"{a[col].mean():,.2f} (máx. {a[col].max():,.2f})" if a[col].max() < 2 else f"{a[col].mean():,.0f} (máx. {a[col].max():,.0f})"
        filas.append(fila)
    t = pd.DataFrame(filas).set_index("alternativa").T; print(t.to_string()); t.to_csv(f"{FINAL}/percentiles.csv")

# --------------------------------------------------------------------------- 8. cascadas grandes
def cascadas():
    d = pd.read_csv(RUTA_MUESTRA).drop_duplicates("event_id")
    tam = d.groupby("cascade_id").size()
    obs = tam[tam < SUPUESTOS["tam_cascada_cortada"]]
    d = d[d.cascade_id.isin(obs.index)].copy()
    d["nociva"] = d.topic_code.str.upper().str.startswith("DISARM")
    d["t"] = pd.to_datetime(d.forward_datetime, errors="coerce")
    d = d.sort_values(["cascade_id", "seed_flag", "t"], ascending=[True, False, True])
    d["pos"] = d.groupby("cascade_id").cumcount() + 1
    def mas_alla(tamanos, pesos):              # fracción de los eventos que ocurren después del reenvío 20 de su cascada
        return float((np.maximum(tamanos - 20, 0) * pesos).sum() / (tamanos * pesos).sum())
    imp = d.impressions.fillna(0)
    print(f"Datos: {len(obs)} cascadas, p99 {obs.quantile(.99):.0f}; eventos después del reenvío 20: {100 * mas_alla(obs.values, 1):.1f} %")
    print(f"  nocivas entre los eventos después del 20: {100 * d.nociva[d.pos > 20].mean():.1f} % (en todos: {100 * d.nociva.mean():.1f} %)")
    print(f"  impresiones nocivas después del 20: {100 * imp[d.nociva & (d.pos > 20)].sum() / imp[d.nociva].sum():.1f} %;"
          f" legítimas: {100 * imp[~d.nociva & (d.pos > 20)].sum() / imp[~d.nociva].sum():.1f} %")
    ruta = f"{FINAL}/evolucion/hoy_tamanos.csv"
    if os.path.exists(ruta):
        s = pd.read_csv(ruta).groupby("tamano").cascadas.sum()
        x = np.repeat(s.index.values, s.values)
        print(f"Simulado (hoy, {pd.read_csv(ruta).semilla.nunique()} réplicas): p99 {np.percentile(x, 99):.0f};"
              f" eventos después del reenvío 20: {100 * mas_alla(s.index.values, s.values):.1f} %")
        print(f"  cociente datos / simulado: {mas_alla(obs.values, 1) / mas_alla(s.index.values, s.values):.2f}")

PARTES = dict(calibracion=calibracion, interaccion=interaccion, factorial=factorial, optimizacion=optimizacion,
              sensibilidad=sensibilidad, evolucion=evolucion, percentiles=percentiles, cascadas=cascadas)
if __name__ == "__main__":
    for p in sys.argv[1:] or PARTES:
        print(f"\n===== {p} =====")
        PARTES[p]()
