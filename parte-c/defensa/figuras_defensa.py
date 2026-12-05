"""Figuras de la presentación de la defensa que no estaban en el informe. Uso, desde parte-c/:
    ../.venv/bin/python defensa/figuras_defensa.py
Lee resultados/final/sensibilidad_resumen.csv y sensibilidad_pares.csv (los arma analisis_final.py)."""
import os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import pandas as pd, numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

AZUL, NARANJA, GRIS, ROJO = "#2A7BE4", "#F07030", "#9AA3AE", "#B5403A"
plt.rcParams.update({"font.size": 13, "axes.spines.top": False, "axes.spines.right": False})

r = pd.read_csv("resultados/final/sensibilidad_resumen.csv")
r["media"] = r.perdidas.str.split(" ± ").str[0].astype(float)
r["mas"] = r.perdidas.str.split(" ± ").str[1].astype(float)
orden = ["Base (ronda 2)", "Volumen bajo (×0,9)", "Remoción ×1,5", "Revisión de 10 s", "Demora entre generaciones: mezcla",
         "Volumen alto (×1,1)", "Campañas con R 0,99", "Remoción ×0,5", "Revisión de 40 s"]
etiqueta = {"Base (ronda 2)": "Base", "Demora entre generaciones: mezcla": "Demora entre generaciones en mezcla",
            "Campañas con R 0,99": "Campañas más fuertes (R medio 0,99)"}
gana = {"Base (ronda 2)": "0,40", "Volumen bajo (×0,9)": "0,40", "Remoción ×1,5": "0,40", "Revisión de 10 s": "0,40",
        "Demora entre generaciones: mezcla": "0,40", "Volumen alto (×1,1)": "0,3", "Campañas con R 0,99": "0,3",
        "Remoción ×0,5": "0,3 (empata con fricción)", "Revisión de 40 s": "fricción"}
fig, ax = plt.subplots(figsize=(11, 5.6))
y = np.arange(len(orden))[::-1]
for alt, color, nombre in (("2 mod. + degradación 0,3 + clasif.", GRIS, "degradación 0,3"),
                           ("2 mod. + degradación 0,40 + clasif.", AZUL, "degradación 0,40")):
    d = r[r.alternativa == alt].set_index("condicion").loc[orden]
    ax.errorbar(d.media, y, xerr=d.mas, fmt="o", ms=9, color=color, capsize=3, label=nombre)
ax.axvline(15, color=ROJO, ls="--", lw=1.6)
ax.text(14.92, 7.5, "tope 15 %", color=ROJO, fontsize=12, ha="right", va="center")
ax.text(9.6, 3.25, "condiciones adversas", color="#555", fontsize=11, va="center")
ax.axhspan(-0.5, 3.5, color="#F3F4F6", zorder=0)
ax.set_yticks(y, [etiqueta.get(c, c) for c in orden])
ax.set_xlim(9.5, 17.2)
ax.set_xlabel("Impresiones legítimas perdidas (% de las de hoy en la misma condición)")
for yi, c in zip(y, orden):
    ax.text(17.35, yi, gana[c], va="center", fontsize=12, color="#1F2A44")
ax.text(17.35, y[0] + 0.45, "Más barata\ndentro del tope", fontsize=12, color="#555", va="bottom")
ax.legend(loc="lower left", frameon=False, ncol=2, bbox_to_anchor=(0, -0.28), title="Sobre 2 moderadores + clasificador 95/90, 73 réplicas por condición, IC del 95 %:", title_fontsize=12, alignment="left")

fig.savefig("defensa/figuras/d1_sensibilidad_tope.png", dpi=200, bbox_inches="tight")
print("defensa/figuras/d1_sensibilidad_tope.png")

# d2: los paneles de cola y ocupación de f4 (sin el de publicaciones vivas), para que entren más grandes en la diapositiva 8.
from PIL import Image
f4 = Image.open("figuras-final/f4_estado_por_hora.png")
arriba, abajo = f4.crop((0, 125, f4.width, 1395)), f4.crop((0, 1995, f4.width, f4.height))
d2 = Image.new("RGB", (f4.width, arriba.height + abajo.height), "white")
d2.paste(arriba, (0, 0)); d2.paste(abajo, (0, arriba.height))
d2.save("defensa/figuras/d2_cola_ocupacion.png")
print("defensa/figuras/d2_cola_ocupacion.png")
