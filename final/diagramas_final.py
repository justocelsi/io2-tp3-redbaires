"""Diagramas nuevos del informe final · 9/12/2026.

g1: diagrama guía de la experimentación (lo pidió el tutor en las devoluciones de A y de C).
g2: lógica de los eventos con el modelo de la entrega C (fracción removida multiplicativa, campañas, degradación,
    fin del calentamiento y de la corrida) y las variables que lee y modifica cada uno.
g3: relaciones entre variables con signo, medidas o supuestas, y las variables de decisión que entran en ellas.
g4: gráfico Q-Q de la demora entre generaciones (cuantiles de la salida de parte-c/simulador.ipynb, celda 8).

Correr desde final/:  ../.venv/bin/python diagramas_final.py
"""
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse, FancyBboxPatch, Polygon

FIG = Path(__file__).parent / "figuras"
FIG.mkdir(exist_ok=True)
plt.rcParams.update({"font.size": 7, "figure.dpi": 220, "savefig.bbox": "tight", "font.family": "DejaVu Sans"})
AZUL, GRIS, ROJO, NARANJA, VERDE = "#2f5d8a", "#555555", "#b8483b", "#c0662b", "#2e7d4f"
TINTE = "#e8eef5"


def flecha(ax, xy1, xy2, color=GRIS, ls="-", lw=0.8):
    ax.annotate("", xy=xy2, xytext=xy1,
                arrowprops=dict(arrowstyle="-|>", color=color, lw=lw, ls=ls, mutation_scale=7, shrinkA=0, shrinkB=0))


def linea(ax, pts, color=GRIS, ls="-", lw=0.8):
    xs, ys = zip(*pts)
    ax.plot(xs, ys, color=color, ls=ls, lw=lw)


# ----------------------------------------------------------------------------- cajas de los diagramas de flujo
FS = 5.7
LH = 1.5


def alto(t, dec=False):
    return (t.count("\n") + 1) * LH + (3.0 if dec else 1.3)


def caja(ax, x, ytop, t, w=23, color="black", fc="white", rounded=False, fs=FS):
    h = alto(t)
    st = "round,pad=0.2" if rounded else "square,pad=0"
    ax.add_patch(FancyBboxPatch((x - w / 2, ytop - h), w, h, boxstyle=st, fc=fc, ec=color, lw=0.8))
    ax.text(x, ytop - h / 2, t, ha="center", va="center", fontsize=fs, linespacing=1.15)
    return ytop - h


def rombo(ax, x, ytop, t, w=23):
    h = alto(t, dec=True)
    y = ytop - h / 2
    ax.add_patch(Polygon([(x, ytop), (x + w / 2, y), (x, ytop - h), (x - w / 2, y)], closed=True, fc="white",
                         ec="black", lw=0.8))
    ax.text(x, y, t, ha="center", va="center", fontsize=FS, linespacing=1.1)
    return ytop - h, y


def etq(ax, x, y, t, ha="left", color=GRIS, fs=FS - 0.3):
    ax.text(x, y, t, fontsize=fs, ha=ha, va="center", color=color, linespacing=1.1)


# ============================================================================= g1: guía de la experimentación
def guia():
    fig, ax = plt.subplots(figsize=(7.2, 5.6))
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis("off")
    x, w, G = 38, 50, 2.4
    pasos = [
        ("Calibrar la escala de la situación actual hasta que el simulador\nreproduzca la latencia observada de moderación (139 min)",
         "40 réplicas por escala;\nes la validación del modelo"),
        ("Ronda 1: mover una palanca por vez, con las demás como hoy",
         "14 alternativas × 30 réplicas"),
        None,
        ("Calcular N con la diferencia de costo apareada\nmás exigente entre las finalistas",
         "error admitido: ±7.920 USD por mes\n(medio sueldo de moderador) → N = 73"),
        ("Ronda 2: las 12 combinaciones de las palancas finalistas,\ncada una prendida en su intensidad o apagada",
         "12 × 73 réplicas"),
        ("Comparar contra la más barata dentro del tope:\ndiferencias apareadas con Bonferroni y prueba de Friedman", ""),
        ("Optimizar la intensidad sobre la combinación ganadora:\nmenor costo con el tope como restricción",
         "degradación entre 0,30 y 0,50;\nfricción con reducción 0,45 y 0,60"),
        ("Escenarios del precio de la impresión nociva (sin volver a simular)\ny sensibilidad a 8 condiciones que la empresa no decide",
         "73 réplicas por condición"),
        ("Recomendación y condiciones en que cambia", ""),
    ]
    y = 98
    y_ronda1 = y_fin = None
    for i, p in enumerate(pasos):
        if p is None:
            flecha(ax, (x, y + G), (x, y))
            yb, ym = rombo(ax, x, y, "¿pierde más del 15 % de las\nimpresiones legítimas de hoy?", w=w)
            flecha(ax, (x + w / 2, ym), (x + w / 2 + 6, ym))
            caja(ax, x + w / 2 + 16, ym + alto("a\nb") / 2, "esa intensidad\nse descarta", w=20, color=ROJO)
            etq(ax, x + w / 2 + 1, ym + 1.6, "sí")
            etq(ax, x + 1, yb - 1.0, "no")
            y = yb - G
            continue
        t, nota = p
        if i:
            flecha(ax, (x, y + G), (x, y))
        fc = TINTE if i in (0, len(pasos) - 1) else "white"
        yb = caja(ax, x, y, t, w=w, fc=fc, color=AZUL if fc == TINTE else "black")
        if i == 1:
            y_ronda1 = y
        y_fin = yb
        if nota:
            etq(ax, x + w / 2 + 2, (y + yb) / 2, nota)
        y = yb - G
    # las mismas semillas en todo el recorrido, desde la ronda 1
    xb = x - w / 2 - 2.5
    linea(ax, [(xb + 1.5, y_ronda1), (xb, y_ronda1), (xb, y_fin), (xb + 1.5, y_fin)], color=AZUL)
    ax.text(xb - 2.8, (y_ronda1 + y_fin) / 2, "las mismas semillas en todas las alternativas:\ncada diferencia se mide réplica a réplica",
            rotation=90, ha="center", va="center", fontsize=FS - 0.3, color=AZUL)
    ax.set_ylim(y_fin - 2, 100)
    fig.set_size_inches(7.2, 5.6 * (102 - y_fin) / 100)
    fig.savefig(FIG / "g1_guia_experimentacion.png")
    plt.close(fig)


# ============================================================================= g2: lógica de los eventos
def logica():
    fig, ax = plt.subplots(figsize=(7.4, 5.9))
    ax.set_xlim(0, 100)
    ax.set_ylim(14, 92)
    ax.axis("off")
    G = 2.2
    c1, c2, c3, c4 = 12.5, 37.5, 62.5, 87.5
    top = 91
    for x, t in [(c1, "Publicar (exógeno)"), (c2, "Saltar de generación"), (c3, "Ítem llega a la bandeja"),
                 (c4, "Fin de revisión")]:
        caja(ax, x, top, t, fc=TINTE, color=AZUL, rounded=True)
    y0 = top - alto("x") - G

    def seq(x, y, textos, w=23):
        for t in textos:
            flecha(ax, (x, y + G), (x, y))
            y = caja(ax, x, y, t, w=w) - G
        return y

    # --- Publicar
    seq(c1, y0, ["sortear una semilla real: tipo\nde cuenta, tema, toxicidad\ny si es de campaña",
                 "si se degrada (VD), la regla la\ndetecta con precisión 0,21 y\nrecall 0,47; si la detecta y la\ncuenta es grande: CD += 1",
                 "frente = 1 cuenta · g = 0\nf = 0 · acum = 0 · V += 1",
                 "programar el próximo publicar:\nt + Exp(λ(hora, día) × volumen)",
                 "ejecutar ya «saltar\nde generación»"])
    # --- Ítem llega a la bandeja (arriba de su columna)
    flecha(ax, (c3, y0 + G), (c3, y0))
    yb, ym = rombo(ax, c3, y0, "¿hay un moderador\nlibre? (B < c)")
    etq(ax, c3 + 1, yb - 1.0, "no")
    y = seq(c3, yb - G, ["Q += 1: espera en la cola FIFO"])
    linea(ax, [(c3 + 11.5, ym), (c3 + 12.2, ym), (c3 + 12.2, y + 0.8), (c3, y + 0.8)])
    etq(ax, c3 + 12.2, ym + 1.4, "sí", ha="right")
    flecha(ax, (c3, y + 0.8), (c3, y - 0.6))
    caja(ax, c3, y - 0.6, "B += 1 · programar el fin de\nrevisión: t + Erlang(k, 20 s)")
    # --- Saltar de generación
    y = seq(c2, y0, ["imp = 0,1525 × Σ seguidores\ndel frente × (1 − d si detectada)",
                     "NOC += imp si es nociva;\nsi no, LEG += imp",
                     "k ~ Binomial(n, p de marca):\np según tema y toxicidad, o la\ndel clasificador nuevo (VD)"])
    flecha(ax, (c2, y + G), (c2, y))
    yb, ym = rombo(ax, c2, y, "¿k > 0?")
    flecha(ax, (c2 + 11.5, ym), (c3 - 12.3, ym))
    etq(ax, c2 + 8.6, ym + 2.4, "sí")
    y_crear = caja(ax, c3, ym + alto("a\nb\nc") / 2, "crear el ítem (k, n, v, t_marca = t)\ny programar «llega a la bandeja»\nen t + 90 min",
                   w=24.6, color=AZUL)
    etq(ax, c2 + 1, yb - 1.0, "no, o después")
    y = seq(c2, yb - G, ["acum += n; si acum ≥ u (VD)\ny es legítima: LF += 0,15 × imp",
                         "hijos ~ Poisson(Λ),\nΛ = Σ nᵢ Rᵢ · δ(g) · m · (1 − f)\n· (1 − r si acum ≥ u)\n· (1 − d si detectada)"])
    flecha(ax, (c2, y + G), (c2, y))
    yb, ym = rombo(ax, c2, y, "¿hijos = 0?")
    linea(ax, [(c2 - 11.5, ym), (c1, ym)])
    etq(ax, c2 - 12, ym + 1.4, "sí", ha="right")
    flecha(ax, (c1, ym), (c1, ym - 2))
    caja(ax, c1, ym - 2, "la publicación se extingue:\nV −= 1, registrar su tamaño", color=ROJO)
    etq(ax, c2 + 1, yb - 1.0, "no")
    seq(c2, yb - G, ["frente ← Multinomial(hijos)\ng ← g + 1",
                     "programar el próximo salto:\nt + Gamma(0,545; 128,5 min)"])
    # --- Fin de revisión
    y = seq(c4, y0, ["latencia = t − t_marca",
                     "removidos ~ Binomial(k, p),\np = tox × (1,5 si es sensible)\n× (1 − 0,5 v)", "f ← 1 − (1 − f)(1 − removidos / n)",
                     "IR += k; si es legítima:\nBB += removidos"], w=24.6)
    flecha(ax, (c4, y + G), (c4, y))
    yb, ym = rombo(ax, c4, y, "¿Q > 0?")
    etq(ax, c4 + 1, yb - 1.0, "no")
    flecha(ax, (c4, yb), (c4, yb - G))
    caja(ax, c4, yb - G, "B −= 1", w=12)
    ytop_si = min(ym - 1.0, y_crear - 3.0)
    linea(ax, [(c4 - 11.5, ym), (c3 + 5.5, ym)])
    flecha(ax, (c3 + 5.5, ym), (c3 + 5.5, ytop_si))
    etq(ax, c3 + 6.2, ym - 1.3, "sí")
    yq = caja(ax, c3, ytop_si, "Q −= 1 y programar el fin de\nrevisión del siguiente ítem:\nt + Erlang(k\u2032, 20 s)", w=23)
    # --- fin del calentamiento y de la corrida
    yf = yq - 3.0
    caja(ax, c3, yf, "Fin del calentamiento (t = 2 días):\nlos acumuladores de las VR\nvuelven a 0", w=24.6, fc=TINTE, color=AZUL, rounded=True)
    caja(ax, c4, yf, "Fin de la corrida (t = 32 días):\nKPIs, peor episodio y controles;\nlo que sigue vivo no se cuenta más", w=24.6,
         fc=TINTE, color=AZUL, rounded=True)
    ax.text(0, 16.2, "Variables de estado (contadores): V publicaciones vivas, Q ítems en la cola, B moderadores ocupados. "
            "Acumuladores de las variables de referencia: NOC y LEG impresiones\nnocivas y legítimas, LF legítimas perdidas por fricción, "
            "IR ítems revisados, BB publicaciones legítimas bajadas, CD días de degradación. Variables de decisión: c, u, r, d y el clasificador.",
            fontsize=FS - 0.4, color=GRIS, va="center", linespacing=1.3)
    fig.savefig(FIG / "g2_logicas.png")
    plt.close(fig)


# ============================================================================= g3: relaciones entre variables
def influencias():
    fig, ax = plt.subplots(figsize=(7.3, 5.0))
    ax.set_xlim(-2, 142)
    ax.set_ylim(-15, 57)
    ax.axis("off")
    nodos = {
        "campania": (8, 52, "campaña\ncoordinada"), "g": (31, 52, "generación g"), "tipo": (64, 52, "tipo de cuenta"),
        "ver": (87, 52, "verificadas\ndel frente v"), "temtox": (110, 52, "tema sensible\ny toxicidad"),
        "nuevas": (8, 37, "cuentas nuevas\nen 2 horas"), "hijos": (31, 30, "hijos por\nevento"), "seg": (64, 37, "seguidores"),
        "rem": (87, 37, "probabilidad\nde remoción"), "k": (110, 37, "reenvíos\nmarcados k"), "hora": (133, 37, "hora del día y\ndía de semana"),
        "det": (8, 22, "detectada\ncomo campaña"), "f": (87, 22, "fracción\nremovida f"), "espera": (110, 22, "espera en\nla bandeja"),
        "tasa": (133, 22, "tasa de\npublicar"), "formato": (44, 16, "formato y\nsuperficie"),
        "alcance": (8, 8, "alcance de la\npublicación"), "imp": (64, 8, "impresiones\ndel evento"),
    }
    vd = {"cl": (133, 52, "clasificador\nnuevo"), "c": (110, 6, "moderadores c"), "d": (8, -6, "degradación d"),
          "fr": (31, -4, "fricción u, r")}
    A, B, RW, RH = 9.2, 4.1, 8.4, 3.0
    for k, (x, y, t) in nodos.items():
        ax.add_patch(Ellipse((x, y), 2 * A, 2 * B, fc=TINTE, ec=AZUL, lw=0.8))
        ax.text(x, y, t, ha="center", va="center", fontsize=5.8, linespacing=1.1)
    for k, (x, y, t) in vd.items():
        ax.add_patch(FancyBboxPatch((x - RW, y - RH), 2 * RW, 2 * RH, boxstyle="round,pad=0.2", fc="#fbeee4", ec=NARANJA, lw=0.8))
        ax.text(x, y, t, ha="center", va="center", fontsize=5.8, linespacing=1.1)
    pos = {**{k: v[:2] for k, v in nodos.items()}, **{k: v[:2] for k, v in vd.items()}}

    def borde(a, dx, dy):
        if a in vd:
            t = min((RW + 0.4) / abs(dx) if dx else 1e9, (RH + 0.4) / abs(dy) if dy else 1e9)
        else:
            t = 1 / math.sqrt((dx / A) ** 2 + (dy / B) ** 2)
        return dx * t, dy * t

    def ar(a, b, signo, tipo="medida"):
        (x1, y1), (x2, y2) = pos[a], pos[b]
        ddx, ddy = x2 - x1, y2 - y1
        o1, o2 = borde(a, ddx, ddy), borde(b, ddx, ddy)
        p1, p2 = (x1 + o1[0], y1 + o1[1]), (x2 - o2[0], y2 - o2[1])
        c, ls = {"medida": (GRIS, "-"), "supuesto": (NARANJA, (0, (3, 2))), "fuera": ("#9a9a9a", (0, (1, 1.5)))}[tipo]
        flecha(ax, p1, p2, color=c, ls=ls)
        L = math.hypot(p2[0] - p1[0], p2[1] - p1[1])
        nx, ny = -(p2[1] - p1[1]) / L, (p2[0] - p1[0]) / L
        xs, ys = p1[0] + (p2[0] - p1[0]) * 0.6 + 1.6 * nx, p1[1] + (p2[1] - p1[1]) * 0.6 + 1.6 * ny
        ax.text(xs, ys, signo, fontsize=6.8, color=c, ha="center", va="center", fontweight="bold")

    ar("hora", "tasa", "+"); ar("tasa", "espera", "+", "supuesto")
    ar("tipo", "seg", "+"); ar("tipo", "ver", "+"); ar("tipo", "hijos", "+"); ar("seg", "imp", "+")
    ar("g", "hijos", "−"); ar("campania", "hijos", "+"); ar("campania", "nuevas", "+")
    ar("formato", "hijos", "±", "fuera")
    ar("nuevas", "det", "+", "supuesto"); ar("det", "alcance", "−", "supuesto"); ar("d", "alcance", "−", "supuesto")
    ar("alcance", "imp", "+", "supuesto"); ar("alcance", "hijos", "+", "supuesto")
    ar("fr", "hijos", "−", "supuesto"); ar("f", "hijos", "−", "supuesto")
    ar("temtox", "k", "+"); ar("cl", "k", "+", "supuesto"); ar("k", "espera", "+", "supuesto"); ar("c", "espera", "−", "supuesto")
    ar("espera", "f", "−", "supuesto"); ar("temtox", "rem", "+", "supuesto"); ar("ver", "rem", "−", "supuesto")
    ar("rem", "f", "+", "supuesto"); ar("k", "f", "+", "supuesto")
    # referencias
    y = -13
    ax.plot([-1, 5], [y, y], color=GRIS, lw=0.8)
    ax.text(6, y, "medida en la muestra", fontsize=5.6, va="center", color=GRIS)
    ax.plot([34, 40], [y, y], color=NARANJA, lw=0.8, ls=(0, (3, 2)))
    ax.text(41, y, "supuesto del modelo", fontsize=5.6, va="center", color=NARANJA)
    ax.plot([68, 74], [y, y], color="#9a9a9a", lw=0.8, ls=(0, (1, 1.5)))
    ax.text(75, y, "medida, fuera del modelo", fontsize=5.6, va="center", color="#777777")
    ax.text(142, y, "rectángulo: variable de decisión", fontsize=5.6, va="center", ha="right", color=GRIS)
    fig.savefig(FIG / "g3_influencias.png")
    plt.close(fig)


# ============================================================================= g4: Q-Q de la demora entre generaciones
def qq():
    # cuantiles de parte-c/simulador.ipynb, celda 8: datos, gamma (forma 0,545, escala 128,5) y mezcla de dos canales
    p = ["5 %", "10 %", "25 %", "50 %", "75 %", "90 %", "95 %", "99 %", "99,9 %"]
    datos = [0.4, 1.3, 7.6, 43.4, 84.0, 150.7, 223.5, 475.0, 1520.7]
    gamma = [0.4, 1.5, 8.5, 34.2, 93.8, 185.9, 260.7, 443.1, 715.2]
    mezcla = [0.4, 1.4, 7.7, 44.7, 78.6, 146.0, 203.4, 345.0, 556.4]
    fig, ax = plt.subplots(figsize=(3.6, 3.4))
    ax.loglog([0.3, 2000], [0.3, 2000], "--", color="#888", lw=0.8)
    ax.loglog(gamma, datos, "o", color="#257de0", ms=4.5, label="gamma (modelo base)")
    ax.loglog(mezcla, datos, "s", color="#f47230", ms=4, label="mezcla de dos canales (sensibilidad)")
    for q, xg, yd in zip(p, gamma, datos):
        if q in ("50 %", "90 %", "99 %", "99,9 %"):
            ax.annotate(q, (xg, yd), xytext=(-4, 5), textcoords="offset points", fontsize=6, ha="right", color=GRIS)
    ax.set_xlabel("cuantil del modelo (minutos)", fontsize=7)
    ax.set_ylabel("cuantil de los datos (minutos)", fontsize=7)
    ax.tick_params(labelsize=6.5)
    ax.legend(fontsize=6, frameon=False, loc="upper left")
    ax.grid(True, which="major", color="#e3e3e3", lw=0.5)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    fig.savefig(FIG / "g4_qq_demora.png")
    plt.close(fig)


guia()
logica()
influencias()
qq()
print("listo:", sorted(p.name for p in FIG.glob("g*.png")))
