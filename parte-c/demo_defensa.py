"""Demo para la defensa del final: hoy contra la alternativa recomendada, con la misma semilla.

Uso, desde parte-c/:

    ../.venv/bin/python demo_defensa.py                       # caso base, un mes, semilla 100
    ../.venv/bin/python demo_defensa.py --volumen 1.1         # 10 % más de publicaciones
    ../.venv/bin/python demo_defensa.py --revision 40         # 40 segundos por ítem revisado
    ../.venv/bin/python demo_defensa.py --remocion 0.5        # la moderación remueve la mitad
    ../.venv/bin/python demo_defensa.py --d 0.3               # degradación 0,3 en lugar de 0,40
    ../.venv/bin/python demo_defensa.py --dias 7 --semilla 105

Corre un mes de cada alternativa en paralelo (unos 40 segundos), imprime la tabla de lo que hay que mirar y
guarda en resultados/demo/ la figura de la cola hora por hora. Es una sola réplica: sirve para mostrar cómo se
comporta el sistema y por qué, no para decidir. Los números de la decisión son los de 73 réplicas.
"""
import argparse, json, os, time
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

for celda in json.load(open("simulador.ipynb", encoding="utf-8"))["cells"]:
    if "modelo" in celda["metadata"].get("tags", []):
        exec("".join(celda["source"]), globals())

ap = argparse.ArgumentParser()
ap.add_argument("--dias", type=int, default=30)
ap.add_argument("--semilla", type=int, default=100)
ap.add_argument("--d", type=float, default=0.40, help="intensidad de la degradación de la recomendada")
ap.add_argument("--volumen", type=float, help="multiplica el volumen de publicaciones")
ap.add_argument("--revision", type=float, help="segundos por ítem revisado (base: 20)")
ap.add_argument("--remocion", type=float, help="multiplica la probabilidad de remoción")
args = ap.parse_args()

esc = {}
if args.volumen: esc["volumen"] = args.volumen
if args.revision: esc["tiempo_revision_seg"] = args.revision
if args.remocion: esc["factor_remocion"] = args.remocion

ALT = {"hoy": dict(c=1),
       "recomendada": dict(c=2, clasificador=(.95, .90), degradar=True, d=args.d)}

def una(nombre):
    t0 = time.time()
    r = RedBaires(P, ALT[nombre], semilla=args.semilla, escenario=esc).correr(dias=args.dias, calentamiento=2)
    k = kpis(r)
    cola = promedios_por_hora(r.VE["cola"], r.t_ini, r.env.now)
    return nombre, k, cola, time.time() - t0

res = {n: (k, cola) for n, k, cola, _ in mapear(una, list(ALT), 2)}
hoy, rec = res["hoy"][0], res["recomendada"][0]
hoy_s = pd.Series(hoy); rec_s = pd.Series(rec)
costo_hoy = costo_mes(hoy_s, hoy_s, P["C"]) / 1e3
costo_rec = costo_mes(rec_s, hoy_s, P["C"]) / 1e3
perdidas = legitimas_perdidas(hoy_s, rec_s) / hoy_s["legitimas"] * 100

filas = [
    ("Costo del período (miles de USD)", costo_hoy, costo_rec),
    ("Impresiones nocivas servidas (millones)", hoy["nocivas"] / 1e6, rec["nocivas"] / 1e6),
    ("Legítimas perdidas contra hoy (%)", 0.0, perdidas),
    ("Latencia mediana de moderación (min)", hoy["lat_mediana"], rec["lat_mediana"]),
    ("Ocupación media de los moderadores (%)", hoy["ocupacion"] * 100, rec["ocupacion"] * 100),
    ("Cola media (ítems)", hoy["cola_media"], rec["cola_media"]),
    ("Cola máxima en una hora (ítems)", float(np.max(res["hoy"][1])), float(np.max(res["recomendada"][1]))),
]
cond = ", ".join(f"{k} = {v}" for k, v in esc.items()) or "caso base"
print(f"\n{args.dias} días, semilla {args.semilla}, {cond}. Recomendada = 2 moderadores + clasificador 95/90 + degradación {args.d:.2f}")
print(pd.DataFrame(filas, columns=["", "Hoy", "Recomendada"]).set_index("").round(1).to_string())
if args.dias != 30:
    print("(el costo es del período simulado, no de un mes)")

os.makedirs("resultados/demo", exist_ok=True)
fig, ax = plt.subplots(figsize=(11, 3.6))
for n, color in (("hoy", "#E5484D"), ("recomendada", "#0B8F82")):
    cola = res[n][1]
    ax.plot(np.arange(len(cola)) / 24, cola, color=color, lw=1.6, label=f"{n}: cola máxima {np.max(cola):,.0f}".replace(",", "."))
ax.set_xlabel("Días del período medido"); ax.set_ylabel("Ítems en la cola"); ax.legend(frameon=False)
ax.set_title(f"Cola de moderación hora por hora, semilla {args.semilla}, {cond}")
ax.spines[["top", "right"]].set_visible(False); ax.grid(alpha=.3)
nombre = "demo_" + ("base" if not esc else "_".join(f"{k}{v}" for k, v in esc.items())) + f"_s{args.semilla}.png"
fig.savefig(f"resultados/demo/{nombre}", dpi=150, bbox_inches="tight")
print(f"\nFigura: resultados/demo/{nombre}")
