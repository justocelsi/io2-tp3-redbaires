"""Cuentas grandes (12/11): impresiones legítimas por tipo de la cuenta que origina la publicación, para 2 moderadores + clasificador 95/90 solo, con degradación y con fricción. 16 réplicas, mismas semillas. Uso, desde parte-c/: ../.venv/bin/python cuentas_grandes.py 16"""
import json, os, sys, time
import multiprocessing as mp
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd
celdas = json.load(open("simulador.ipynb"))["cells"]
viejo = '        self.VR["nocivas" if pub["nociva"] else "legitimas"] += impresiones\n'
viejo2 = '            self.VR["friccion_legit"] += P["C"]["perdida_friccion"] * impresiones\n'
hechos = 0
for c in celdas:
    if "modelo" in c["metadata"].get("tags", []):
        src = "".join(c["source"])
        if viejo in src:
            src = src.replace(viejo, viejo + '        if not pub["nociva"]: self.VR[f"leg_{s.tipo_i}"] += impresiones\n')
            src = src.replace(viejo2, viejo2 + '            self.VR[f"fr_{s.tipo_i}"] += P["C"]["perdida_friccion"] * impresiones\n')
            hechos += 1
        exec(src, globals())
assert hechos == 1
_init = RedBaires.__init__
def init(self, *a, **k):
    _init(self, *a, **k)
    for t in range(5):
        self.VR[f"leg_{t}"] = 0.0; self.VR[f"fr_{t}"] = 0.0
RedBaires.__init__ = init
PAL = {"c2+cl": dict(c=2, clasificador=(.95, .9)),
       "c2+dg+cl": dict(c=2, clasificador=(.95, .9), degradar=True, d=.3),
       "c2+fr+cl": dict(c=2, clasificador=(.95, .9), umbral=20, reduccion=.3)}
def uno(a):
    nombre, s = a
    r = RedBaires(P, PAL[nombre], semilla=s).correr(dias=30, calentamiento=2)
    return dict(alt=nombre, semilla=s, **{k: v for k, v in r.VR.items() if k.startswith(("leg_", "fr_"))}, legitimas=r.VR["legitimas"])
TIPOS_N = ["BROADCASTER", "CREATOR", "AGGREGATOR", "LURKER", "STANDARD"]

def resumen(ruta="resultados/cuentas_grandes.csv"):
    """Legítimas perdidas (%) por tipo de cuenta de origen contra 2 moderadores + clasificador sin la palanca, con IC 95 %."""
    from scipy import stats
    d = pd.read_csv(ruta)
    for t in range(5):
        d[f"neto_{t}"] = d[f"leg_{t}"] - d[f"fr_{t}"]
    d["grandes"] = d.neto_0 + d.neto_1
    d["resto"] = d.neto_2 + d.neto_3 + d.neto_4
    base = d[d.alt == "c2+cl"].set_index("semilla")
    filas = []
    for col, nombre in [("grandes", "Grandes (BROADCASTER y CREATOR)"), ("resto", "Resto")] + [(f"neto_{t}", TIPOS_N[t]) for t in range(5)]:
        fila = {"cuentas": nombre}
        for alt, et in (("c2+dg+cl", "con degradación (%)"), ("c2+fr+cl", "con fricción (%)")):
            p = 100 * (base[col] - d[d.alt == alt].set_index("semilla")[col]) / base[col]
            h = stats.t.ppf(.975, len(p) - 1) * p.std(ddof=1) / np.sqrt(len(p))
            fila[et] = f"{p.mean():.1f} ± {h:.1f}"
        filas.append(fila)
    return pd.DataFrame(filas)

if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 16
    if not os.path.exists("resultados/cuentas_grandes.csv"):
        t0 = time.time()
        with mp.get_context("fork").Pool(8) as pool:
            filas = pool.map(uno, [(a, s) for s in range(100, 100 + n) for a in PAL], chunksize=1)
        pd.DataFrame(filas).to_csv("resultados/cuentas_grandes.csv", index=False)
        print("simulado en", round(time.time() - t0), "s")
    print(resumen().to_string(index=False))
