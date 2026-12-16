"""Arma la presentación ejecutiva de la defensa del final (martes 22/12/2026): 12 diapositivas para la Dirección de RedBaires.

Uso, desde parte-c/:
    uv run --no-project --with python-pptx --with pillow --with pandas --with matplotlib python defensa/armar_ejecutiva.py
Sale defensa/26C2-G05-Defensa-RedBaires.pptx. Las notas del orador salen de defensa-guion.md, así el guion y la
presentación no se separan. Los números salen de resultados/ y de final/tablas-calculadas.md.
La versión anterior, de 28 diapositivas, la arma armar_presentacion.py y queda como respaldo para las preguntas.
"""
import os, random, re
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.font_manager
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.oxml.ns import qn

AQUI = os.path.dirname(os.path.abspath(__file__))
PC = os.path.dirname(AQUI)
TM = os.path.expanduser("~/code/taskmaster/facultad/11.87-investigacion-operaciones-ii")
SALIDA = os.path.join(AQUI, "26C2-G05-Defensa-RedBaires.pptx")
FIG = os.path.join(AQUI, "figuras")


def c(h):
    return RGBColor.from_string(h)


NOCHE, CORAL, TEAL, VIOLETA, AMBAR = c("1B1F4B"), c("E5484D"), c("0B8F82"), c("5B4FD6"), c("FFB224")
CORAL_T, TEAL_T, VIOLETA_T, AMBAR_T = c("FDE8E8"), c("DDF3F0"), c("E9E6FC"), c("FFF1D0")
BLANCO, TINTA, GRIS, NIEBLA = c("FFFFFF"), c("1B1F4B"), c("4A5170"), c("C9CDDD")
IZQ, CEN, DER = PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.RIGHT
MEDIO, ARRIBA, ABAJO = MSO_ANCHOR.MIDDLE, MSO_ANCHOR.TOP, MSO_ANCHOR.BOTTOM

# La plantilla de la cátedra: se usan su tamaño y su tema, sin las diapositivas guía.
p = Presentation(os.path.join(TM, "Template-Estructura Defensa Simulacion.pptx"))
for sid in list(p.slides._sldIdLst):
    p.part.drop_rel(sid.rId)
    p.slides._sldIdLst.remove(sid)
LAY = {l.name: l for l in p.slide_layouts}
numero = [0]

# Guion: lo que dice cada uno sale de defensa-guion.md («### Nombre — N. Título»).
GUION = {}
for bloque in re.split(r"^### ", open(os.path.join(PC, "defensa-guion.md"), encoding="utf8").read().split("## Preguntas probables")[0], flags=re.M)[1:]:
    cab, cuerpo = bloque.split("\n", 1)
    m = re.match(r"(\w+) — (\d+)\.", cab)
    GUION[int(m.group(2))] = f"Presenta: {m.group(1)}.\n\n" + re.sub(r"\*\*|`", "", cuerpo).strip()


def texto(sl, x, y, w, h, parrafos, size=16, color=TINTA, ancla=ARRIBA, alin=IZQ, espacio=4):
    """parrafos: lista de str o de listas de (texto, {size, bold, color, italic})."""
    tb = sl.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap, tf.vertical_anchor = True, ancla
    for lado in ("margin_left", "margin_right", "margin_top", "margin_bottom"):
        setattr(tf, lado, Inches(0.04))
    for i, par in enumerate(parrafos):
        pa = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        pa.alignment, pa.space_after = alin, Pt(espacio)
        for t, est in ([(par, {})] if isinstance(par, str) else par):
            r = pa.add_run()
            r.text = t.replace(" %", "\u00a0%")
            f = r.font
            f.name, f.size, f.bold = "Calibri", Pt(est.get("size", size)), est.get("bold", False)
            f.italic, f.color.rgb = est.get("italic", False), est.get("color", color)
    return tb


def forma(sl, x, y, w, h, relleno, tipo=MSO_SHAPE.ROUNDED_RECTANGLE, linea=None, radio=0.08):
    s = sl.shapes.add_shape(tipo, Inches(x), Inches(y), Inches(w), Inches(h))
    s.fill.solid()
    s.fill.fore_color.rgb = relleno
    if linea is None:
        s.line.fill.background()
    else:
        s.line.color.rgb, s.line.width = linea, Pt(2)
    s.shadow.inherit = False
    if tipo == MSO_SHAPE.ROUNDED_RECTANGLE:
        s.adjustments[0] = min(0.5, radio / min(w, h))
    return s


def linea(sl, x1, y1, x2, y2, color, ancho=2, guion=False, flecha=False):
    l = sl.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    l.line.color.rgb, l.line.width = color, Pt(ancho)
    ln = l.line._get_or_add_ln()
    if guion:
        ln.append(ln.makeelement(qn("a:prstDash"), {"val": "dash"}))
    if flecha:
        ln.append(ln.makeelement(qn("a:tailEnd"), {"type": "triangle", "w": "med", "len": "med"}))
    return l


def red(sl, x, y, w, h, n, semilla, nodo, arista, alerta=None, r=0.09):
    """Red de cuentas: puntos unidos con los más cercanos. Es decorativa."""
    az = random.Random(semilla)
    pts = []
    while len(pts) < n:
        q = (x + az.random() * w, y + az.random() * h)
        if all((q[0] - a) ** 2 + (q[1] - b) ** 2 > (0.62 * (w * h / n) ** .5) ** 2 for a, b in pts):
            pts.append(q)
    hechas = set()
    for i, a in enumerate(pts):
        for j in sorted(range(n), key=lambda k: (pts[k][0] - a[0]) ** 2 + (pts[k][1] - a[1]) ** 2)[1:3]:
            if (min(i, j), max(i, j)) not in hechas:
                hechas.add((min(i, j), max(i, j)))
                linea(sl, *a, *pts[j], arista, 1.25)
    for i, (a, b) in enumerate(pts):
        mala = alerta is not None and i % 4 == 0
        rr = r * (1.9 if mala else 1 + (i % 3) * .25)
        forma(sl, a - rr, b - rr, 2 * rr, 2 * rr, alerta if mala else nodo, MSO_SHAPE.OVAL)


def diapo(titulo, color, fuente):
    sl = p.slides.add_slide(LAY["Title Only"])
    numero[0] += 1
    forma(sl, 0, 0, 13.333, 1.25, color, MSO_SHAPE.RECTANGLE)
    t = sl.shapes.title
    sl.shapes._spTree.remove(t._element)                       # el título va arriba de la franja
    sl.shapes._spTree.append(t._element)
    t.left, t.top, t.width, t.height = Inches(0.6), Inches(0.1), Inches(11.3), Inches(1.05)
    tf = t.text_frame
    tf.word_wrap, tf.vertical_anchor = True, MEDIO
    tf.paragraphs[0].alignment = IZQ
    r = tf.paragraphs[0].add_run()
    r.text = titulo.replace(" %", "\u00a0%")
    r.font.size, r.font.bold, r.font.name, r.font.color.rgb = Pt(28), True, "Calibri", BLANCO
    forma(sl, 12.2, 0.33, 0.6, 0.6, BLANCO, MSO_SHAPE.OVAL)
    texto(sl, 12.1, 0.33, 0.8, 0.6, [[(str(numero[0]), {"bold": True, "color": color, "size": 18})]], ancla=MEDIO, alin=CEN, espacio=0)
    if fuente:
        texto(sl, 0.6, 6.93, 12.13, 0.4, [fuente], size=14, color=GRIS, ancla=MEDIO, espacio=0)
    sl.notes_slide.notes_text_frame.text = GUION[numero[0]]
    return sl


def ficha(sl, x, y, w, h, grande, chico, color, fondo, size=34, chico_size=16):
    forma(sl, x, y, w, h, fondo)
    forma(sl, x, y, 0.12, h, color, MSO_SHAPE.RECTANGLE)
    texto(sl, x + 0.3, y + 0.08, w - 0.45, h - 0.16,
          [[(grande, {"size": size, "bold": True, "color": color})], [(chico, {"size": chico_size})]], ancla=MEDIO, espacio=1)


def medalla(sl, x, y, n, color, d=0.62, size=22):
    forma(sl, x, y, d, d, color, MSO_SHAPE.OVAL)
    texto(sl, x - 0.1, y, d + 0.2, d, [[(str(n), {"bold": True, "color": BLANCO, "size": size})]], ancla=MEDIO, alin=CEN, espacio=0)


# 1. Portada -----------------------------------------------------------------------------------------------------
sl = p.slides.add_slide(LAY["Title Only"])
numero[0] += 1
forma(sl, 0, 0, 13.333, 7.5, NOCHE, MSO_SHAPE.RECTANGLE)
red(sl, 8.2, 0.5, 4.7, 6.5, 30, 11, c("7A83D8"), c("3D4590"), CORAL, r=0.1)
forma(sl, 0.6, 1.25, 1.1, 0.14, AMBAR, MSO_SHAPE.RECTANGLE)
t = sl.shapes.title
sl.shapes._spTree.remove(t._element); sl.shapes._spTree.append(t._element)
t.left, t.top, t.width, t.height = Inches(0.55), Inches(1.5), Inches(7.5), Inches(1.95)
t.text_frame.word_wrap, t.text_frame.vertical_anchor = True, MEDIO
t.text_frame.paragraphs[0].alignment = IZQ
r = t.text_frame.paragraphs[0].add_run()
r.text = "RedBaires: menos rumores al menor costo"
r.font.size, r.font.bold, r.font.name, r.font.color.rgb = Pt(50), True, "Calibri", BLANCO
texto(sl, 0.6, 3.6, 7.2, 1.0, [[("Qué medidas tomar contra las publicaciones nocivas, cuánto cuestan y cuánto ahorran", {"size": 22, "color": c("D5D9F5")})]])
texto(sl, 0.6, 5.2, 7.4, 1.6, [
    [("Presentación a la Dirección · 22 de diciembre de 2026", {"bold": True, "color": AMBAR, "size": 18})],
    [("Justo Conrado Celsi (65548) · Ian Erlij (62736) · Gonzalo Ian Haro (65811)", {"color": BLANCO})],
    [("Grupo 05 · 11.87 Investigación de Operaciones II · Tutor: Matías Premio Prado", {"color": c("D5D9F5")})],
], size=16)
sl.notes_slide.notes_text_frame.text = GUION[1]

# 2. La respuesta ------------------------------------------------------------------------------------------------
sl = diapo("Con tres medidas, RedBaires ahorra 867 mil dólares por mes", TEAL,
           "Promedio de 73 meses simulados por alternativa. El ahorro tiene un margen de ± 18 mil dólares (confianza del 95 %).")
forma(sl, 0.6, 1.6, 4.9, 3.15, NOCHE)
texto(sl, 0.9, 1.75, 4.4, 2.85, [
    [("Ahorro por mes", {"size": 20, "color": c("D5D9F5")})],
    [("USD 867 mil", {"size": 52, "bold": True, "color": AMBAR})],
    [("El costo total baja de 5,88 a 5,02 millones", {"size": 20, "color": BLANCO})]], ancla=MEDIO)
for i, (tit, sub, col, fon) in enumerate([
        ("Sumar un segundo moderador", "Hoy hay uno solo", VIOLETA, VIOLETA_T),
        ("Cambiar Centinela por el clasificador nuevo", "Acierta el 95 % y encuentra el 90 % de lo nocivo", TEAL, TEAL_T),
        ("Degradar un 40 % el alcance de las campañas", "Sólo lo que el detector marca como campaña coordinada", CORAL, CORAL_T)]):
    y = 1.6 + i * 1.08
    forma(sl, 5.8, y, 6.93, 0.98, fon)
    medalla(sl, 6.0, y + 0.18, i + 1, col)
    texto(sl, 6.85, y + 0.04, 5.8, 0.9, [[(tit, {"bold": True, "size": 20})], [(sub, {"size": 16, "color": GRIS})]], ancla=MEDIO, espacio=0)
for i, (g, ch, col, fon) in enumerate([
        ("−24 %", "de impresiones nocivas: de 984 a 744 millones por mes", TEAL, TEAL_T),
        ("14,3 %", "de impresiones legítimas perdidas; el tope es 15 %", c("9A6200"), AMBAR_T),
        ("91 min", "de demora en moderar; hoy son 144", VIOLETA, VIOLETA_T)]):
    ficha(sl, 0.6 + i * 4.11, 5.05, 3.91, 1.6, g, ch, col, fon, size=36)

# 3. El problema -------------------------------------------------------------------------------------------------
sl = diapo("Hoy casi todo el costo es el daño de los rumores, y la moderación está al límite", CORAL,
           "Figura 1. Costo mensual de hoy y demora mediana de moderación. Fuente: simulador, 73 meses por condición.")
texto(sl, 0.6, 1.42, 12.1, 0.45, [[("Qué le cuesta a RedBaires un mes como el de hoy", {"bold": True, "size": 20})]])
ANCHO = 12.13
forma(sl, 0.6, 1.95, ANCHO * .9895 - 0.04, 1.15, CORAL, MSO_SHAPE.RECTANGLE)
forma(sl, 0.6 + ANCHO * .9895, 1.95, ANCHO * .0105, 1.15, NOCHE, MSO_SHAPE.RECTANGLE)
texto(sl, 0.85, 1.95, 11.0, 1.15, [[("USD 5,82 millones", {"size": 34, "bold": True, "color": BLANCO}),
                                   ("   de daño por impresiones nocivas: el 99 %", {"size": 22, "color": BLANCO})]], ancla=MEDIO, espacio=0)
texto(sl, 5.6, 3.13, 7.13, 0.45, [[("USD 0,06 millones", {"bold": True}), (": moderador, revisión y bajas por error", {})]], size=16, alin=DER)
forma(sl, 0.6, 3.85, 4.3, 2.85, VIOLETA_T)
texto(sl, 0.85, 3.95, 3.8, 2.65, [[("93 %", {"size": 60, "bold": True, "color": VIOLETA})],
                                 [("del tiempo está ocupado el único moderador", {"size": 20})]], ancla=MEDIO)
forma(sl, 5.15, 3.85, 7.58, 2.85, CORAL_T)
texto(sl, 5.4, 3.95, 7.1, 0.5, [[("Cuánto se tarda en moderar un caso marcado", {"bold": True, "size": 18})]])
for i, (lab, val, horas, col) in enumerate([("Hoy", "2,4 horas", 2.4, NOCHE), ("Con 10 % más de publicaciones", "31 horas", 31.3, CORAL)]):
    y = 4.55 + i * 1.02
    texto(sl, 5.4, y - 0.02, 4.5, 0.4, [lab], size=16)
    forma(sl, 5.44, y + 0.4, 5.3 * horas / 31.3, 0.42, col, MSO_SHAPE.RECTANGLE)
    texto(sl, 5.5 + 5.3 * horas / 31.3, y + 0.32, 1.9, 0.6, [[(val, {"bold": True, "size": 22, "color": col})]], ancla=MEDIO, espacio=0)

# 4. Medidas y regla ---------------------------------------------------------------------------------------------
sl = diapo("Evaluamos cuatro medidas con una sola regla de decisión", VIOLETA,
           "Costos: archivo de parámetros de RedBaires. La fricción se evaluó desde 5, 10 y 20 reenvíos.")
for i, (tit, que, costo, uni, col, fon) in enumerate([
        ("Más moderadores", "Revisan antes lo marcado y lo bajan", "USD 15.840", "por mes cada uno", VIOLETA, VIOLETA_T),
        ("Clasificador nuevo", "Marca más publicaciones nocivas y se equivoca menos", "USD 11.572", "por mes", TEAL, TEAL_T),
        ("Degradar campañas", "Muestra menos lo que el detector marca como campaña", "USD 120", "por día y cuenta grande", CORAL, CORAL_T),
        ("Fricción al reenvío", "Frena lo que ya se reenvió muchas veces", "Sin pago", "pero frena también lo legítimo", c("9A6200"), AMBAR_T)]):
    x = 0.6 + i * 3.08
    forma(sl, x, 1.6, 2.9, 3.6, fon)
    forma(sl, x, 1.6, 2.9, 0.8, col)
    forma(sl, x, 2.1, 2.9, 0.3, col, MSO_SHAPE.RECTANGLE)
    texto(sl, x + 0.05, 1.6, 2.8, 0.8, [[(tit, {"bold": True, "size": 21, "color": BLANCO})]], ancla=MEDIO, alin=CEN, espacio=0)
    texto(sl, x + 0.15, 2.5, 2.6, 1.35, [que], size=18, ancla=MEDIO, alin=CEN)
    texto(sl, x + 0.1, 3.9, 2.7, 1.2, [[(costo, {"bold": True, "size": 26, "color": col})], [(uni, {"size": 16})]], ancla=MEDIO, alin=CEN, espacio=0)
forma(sl, 0.6, 5.45, 12.13, 1.3, NOCHE)
texto(sl, 0.9, 5.5, 11.6, 1.2, [
    [("La regla: ", {"bold": True, "color": AMBAR, "size": 22}),
     ("el menor costo por mes sin perder más del 15 % de las impresiones legítimas", {"bold": True, "color": BLANCO, "size": 22})],
    [("Sin ese tope, lo más barato es frenar casi todos los reenvíos y perder el 78 % de lo legítimo", {"color": c("D5D9F5"), "size": 18})]], ancla=MEDIO)

# 5. Comparación -------------------------------------------------------------------------------------------------
sl = diapo("Las tres medidas juntas son lo que más ahorra sin pasar el tope", TEAL,
           "Figura 2. Ahorro contra hoy y legítimas perdidas de cada alternativa. Fuente: simulador, 73 meses por alternativa.")
texto(sl, 0.6, 1.4, 4.4, 0.4, [[("Alternativa", {"bold": True, "color": GRIS})]])
texto(sl, 5.0, 1.4, 5.0, 0.4, [[("Ahorro por mes, en miles de dólares", {"bold": True, "color": GRIS})]])
texto(sl, 10.6, 1.4, 2.13, 0.4, [[("Legítimas perdidas", {"bold": True, "color": GRIS})]], alin=CEN)
filas = [("2 moderadores", 174, "1,3 %", "c"), ("Degradar 30 %", 312, "13,9 %", "c"), ("Fricción", 331, "12,1 %", "c"),
         ("2 moderadores + clasificador", 692, "gana 1,8 %", "c"), ("2 moderadores + clasificador + fricción", 750, "10,7 %", "c"),
         ("2 moderadores + clasificador + degradar 30 %", 771, "11,7 %", "c"),
         ("2 moderadores + clasificador + degradar 40 %", 867, "14,3 %", "si"),
         ("Las cuatro medidas juntas", 813, "21,5 %", "no")]
for i, (lab, ah, per, est) in enumerate(filas):
    y = 1.85 + i * 0.625
    if est == "si":
        forma(sl, 0.45, y - 0.02, 12.43, 0.6, TEAL_T)
    col = {"c": c("8E96B8"), "si": TEAL, "no": c("F3B4B6")}[est]
    neg = est == "si"
    texto(sl, 0.6, y, 4.4, 0.56, [[(lab, {"bold": neg, "size": 16})]], ancla=MEDIO, espacio=0)
    forma(sl, 5.04, y + 0.09, 4.6 * ah / 867, 0.38, col, MSO_SHAPE.RECTANGLE)
    texto(sl, 5.1 + 4.6 * ah / 867, y, 0.9, 0.56, [[(str(ah), {"bold": True, "size": 20 if neg else 17})]], ancla=MEDIO, espacio=0)
    texto(sl, 10.6, y, 2.13, 0.56, [[(per + (" · no entra" if est == "no" else ""), {"bold": est != "c", "size": 16, "color": c("B42329") if est == "no" else TINTA})]],
          ancla=MEDIO, alin=CEN, espacio=0)

# 6. Intensidad --------------------------------------------------------------------------------------------------
sl = diapo("Degradamos un 40 %: ahorra más que un 30 % y deja margen hasta el tope", VIOLETA,
           "Figura 3. Con 2 moderadores y clasificador nuevo. Fuente: simulador; 30, 40 y 42 % con 73 meses, el resto con 30.")
texto(sl, 0.6, 1.4, 8.6, 0.4, [[("Impresiones legítimas perdidas, según cuánto se degrada el alcance", {"bold": True, "size": 18})]])
datos = [("30 %", 11.7, "—"), ("35 %", 13.2, "+52"), ("40 %", 14.3, "+96"), ("42 %", 14.7, "+114"), ("45 %", 15.4, "+138"), ("50 %", 16.3, "+175")]
BASE, ESC = 5.45, 3.15 / 17
for i, (d, per, ah) in enumerate(datos):
    x = 0.95 + i * 1.38
    col = TEAL if d == "40 %" else (CORAL if per > 15 else c("A9A2EA"))
    forma(sl, x, BASE - per * ESC, 0.95, per * ESC, col, MSO_SHAPE.RECTANGLE)
    texto(sl, x - 0.1, BASE - per * ESC + (0.3 if per > 15 else 0.08), 1.15, 0.4,
          [[(f"{per:.1f} %".replace(".", ","), {"bold": True, "size": 18, "color": TINTA if col == c("A9A2EA") else BLANCO})]], alin=CEN, espacio=0)
    texto(sl, x - 0.2, BASE + 0.02, 1.35, 0.42, [[(d, {"bold": d == "40 %", "size": 18})]], alin=CEN, espacio=0)
    texto(sl, x - 0.2, 6.3, 1.35, 0.45, [[(ah, {"bold": True, "size": 18, "color": TEAL if d == "40 %" else TINTA})]], alin=CEN, espacio=0)
linea(sl, 0.7, BASE - 15 * ESC, 9.0, BASE - 15 * ESC, c("B42329"), 2.5, guion=True)
texto(sl, 0.62, BASE - 15 * ESC - 0.45, 1.6, 0.4, [[("Tope: 15 %", {"bold": True, "color": c("B42329"), "size": 16})]])
texto(sl, 0.6, 5.92, 8.6, 0.4, [[("Ahorro extra por mes contra degradar un 30 %, en miles de dólares", {"size": 16, "color": GRIS})]])
forma(sl, 9.5, 1.6, 3.23, 2.45, TEAL)
texto(sl, 9.7, 1.65, 2.85, 2.35, [[("40 %", {"size": 44, "bold": True, "color": BLANCO})],
                                 [("ahorra 96 mil más por mes que un 30 % y deja 0,7 puntos de margen", {"size": 18, "color": BLANCO})]], ancla=MEDIO)
forma(sl, 9.5, 4.3, 3.23, 2.45, VIOLETA_T)
texto(sl, 9.7, 4.35, 2.85, 2.35, [[("42 %", {"size": 36, "bold": True, "color": VIOLETA})],
                                 [("ahorra otros 17 mil, pero deja sólo 0,3 puntos", {"size": 18})]], ancla=MEDIO)

# 7. De dónde sale el ahorro -------------------------------------------------------------------------------------
sl = diapo("Cada dólar que cuesta el plan evita 2,5 dólares de daño", TEAL,
           "Figura 4. Diferencia entre el plan y hoy, en miles de dólares por mes. Fuente: simulador, 73 meses por alternativa.")
K = 7.0 / 1447
texto(sl, 0.6, 1.5, 4, 0.5, [[("Lo que se evita", {"bold": True, "size": 22, "color": TEAL})]])
forma(sl, 0.6, 2.05, 1420 * K - 0.03, 1.15, TEAL, MSO_SHAPE.RECTANGLE)
forma(sl, 0.6 + 1420 * K, 2.05, 27 * K, 1.15, c("7CCFC6"), MSO_SHAPE.RECTANGLE)
texto(sl, 0.8, 2.05, 6.4, 1.15, [[("1.420", {"bold": True, "size": 34, "color": BLANCO}), ("   daño de impresiones nocivas", {"size": 20, "color": BLANCO})]], ancla=MEDIO, espacio=0)
texto(sl, 2.6, 3.22, 5.05, 0.4, [[("27", {"bold": True}), (" publicaciones legítimas bajadas por error", {})]], size=16, alin=DER)
texto(sl, 0.6, 3.85, 4, 0.5, [[("Lo que cuesta", {"bold": True, "size": 22, "color": c("B42329")})]])
x = 0.6
for val, col in [(354, CORAL), (194, VIOLETA), (32, AMBAR)]:
    forma(sl, x, 4.4, val * K - 0.03, 1.15, col, MSO_SHAPE.RECTANGLE)
    if val > 100:
        texto(sl, x, 4.4, val * K, 1.15, [[(str(val), {"bold": True, "size": 28, "color": BLANCO})]], ancla=MEDIO, alin=CEN, espacio=0)
    x += val * K
for i, (val, lab, col) in enumerate([("354", "degradar las campañas", CORAL), ("194", "alcance legítimo que se pierde", VIOLETA), ("32", "moderador, clasificador y revisión", AMBAR)]):
    y = 4.35 + i * 0.43
    forma(sl, 3.75, y + 0.11, 0.22, 0.22, col, MSO_SHAPE.RECTANGLE)
    texto(sl, 4.05, y, 4.3, 0.42, [[(val, {"bold": True}), ("  " + lab, {})]], size=17, ancla=MEDIO, espacio=0)
for i, (tit, val, col, tam) in enumerate([("Se evitan", "1.447", TEAL, 34), ("Cuesta", "−580", c("B42329"), 34)]):
    texto(sl, 8.75, 1.75 + i * 1.0, 1.9, 0.8, [tit], size=22, ancla=MEDIO)
    texto(sl, 10.4, 1.75 + i * 1.0, 2.2, 0.8, [[(val, {"bold": True, "size": tam, "color": col})]], ancla=MEDIO, alin=DER, espacio=0)
linea(sl, 8.75, 3.85, 12.65, 3.85, NOCHE, 2.5)
forma(sl, 8.6, 4.1, 4.13, 2.4, NOCHE)
texto(sl, 8.75, 4.15, 3.85, 2.3, [[("Ahorro neto", {"size": 22, "color": c("D5D9F5")})], [("867", {"size": 66, "bold": True, "color": AMBAR})],
                                 [("mil dólares por mes", {"size": 20, "color": BLANCO})]], ancla=MEDIO, alin=CEN, espacio=0)

# 8. Operación ---------------------------------------------------------------------------------------------------
EV = os.path.join(PC, "resultados", "final", "evolucion")
H = {k: pd.read_csv(f"{EV}/{k}_horas.csv") for k in ("hoy", "c2+dg40+cl")}
COL = {"hoy": "#E5484D", "c2+dg40+cl": "#0B8F82"}
for ttf in ("calibri.ttf", "calibrib.ttf"):                      # la letra de las diapositivas, si está Windows a mano
    if os.path.exists(f"/mnt/c/Windows/Fonts/{ttf}"):
        matplotlib.font_manager.fontManager.addfont(f"/mnt/c/Windows/Fonts/{ttf}")
plt.rcParams.update({"font.family": "sans-serif", "font.sans-serif": ["Calibri", "Carlito", "DejaVu Sans"], "font.size": 19,
                     "axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": "#4A5170", "text.color": "#1B1F4B",
                     "axes.labelcolor": "#1B1F4B", "xtick.color": "#1B1F4B", "ytick.color": "#1B1F4B"})


def findes(ax):                                                # la corrida arranca un lunes y descarta 2 días: el día 1 es miércoles
    for k in range(1, 31):
        if (k + 1) % 7 in (5, 6):
            ax.axvspan(k - 1, k, color="#FFF1D0", lw=0, zorder=0)


fig, ax = plt.subplots(figsize=(8.5, 4.7))
findes(ax)
for k, nom in (("hoy", "Hoy, 1 moderador"), ("c2+dg40+cl", "Con el plan, 2 moderadores")):
    s = H[k].groupby("hora").cola_media.mean()
    ax.fill_between(s.index / 24, s, color=COL[k], alpha=.16, lw=0)
    ax.plot(s.index / 24, s, color=COL[k], lw=2.6, label=nom)
ax.set(xlim=(0, 30), xlabel="Día del mes (en amarillo, sábados y domingos)", ylabel="Casos en espera")
ax.set_ylim(0); ax.grid(axis="y", color="#E3E6F0"); ax.set_axisbelow(True)
ax.legend(frameon=False, loc="upper center", ncol=2, bbox_to_anchor=(.5, 1.14))
fig.savefig(f"{FIG}/e8_cola.png", dpi=200, bbox_inches="tight"); plt.close(fig)
sl = diapo("Con el plan, la cola de moderación deja de acumularse los fines de semana", VIOLETA,
           "Figura 5. Cola de moderación hora por hora, promedio de 30 meses simulados. Fuente: simulador.")
sl.shapes.add_picture(f"{FIG}/e8_cola.png", Inches(0.5), Inches(1.5), width=Inches(8.5))
texto(sl, 9.3, 1.45, 3.43, 0.45, [[("Peor hora de todos los meses", {"bold": True, "size": 18})]])
ficha(sl, 9.3, 1.95, 3.43, 1.95, "1.499 → 151", "casos en espera", TEAL, TEAL_T, size=32, chico_size=18)
texto(sl, 9.3, 4.2, 3.43, 0.45, [[("Moderadores sin respiro", {"bold": True, "size": 18})]])
ficha(sl, 9.3, 4.7, 3.43, 1.95, "74 % → 2,5 %", "de las horas, ocupados al 100 %", VIOLETA, VIOLETA_T, size=32, chico_size=18)

# 9. Plan --------------------------------------------------------------------------------------------------------
sl = diapo("Qué le pedimos a la Dirección, y cuándo habría que cambiar el plan", NOCHE,
           "Fuente: simulador, 73 meses por condición. La pérdida es de impresiones legítimas, contra hoy en la misma condición.")
forma(sl, 0.6, 1.55, 4.9, 5.2, TEAL)
texto(sl, 0.85, 1.65, 4.4, 0.6, [[("Aprobar ahora", {"bold": True, "size": 26, "color": BLANCO})]])
for i, (tit, sub) in enumerate([("Segundo moderador y clasificador nuevo", "Le ganan a hoy con cualquier valor que se le dé a una impresión nociva"),
                                ("Degradación de campañas en 40 %", "Es una perilla: se puede bajar si cambia la carga")]):
    y = 2.45 + i * 2.1
    forma(sl, 0.85, y, 4.4, 1.9, BLANCO)
    texto(sl, 1.0, y + 0.05, 4.1, 1.8, [[(tit, {"bold": True, "size": 21, "color": TEAL})], [(sub, {"size": 17})]], ancla=MEDIO)
texto(sl, 5.8, 1.5, 3.3, 0.5, [[("Si pasa esto…", {"bold": True, "size": 22, "color": c("B42329")})]])
texto(sl, 9.55, 1.5, 3.2, 0.5, [[("…hacemos esto", {"bold": True, "size": 22, "color": TEAL})]])
for i, (si, det, ent, por) in enumerate([
        ("Suben la carga o las campañas", "10 % más de publicaciones, o campañas más fuertes", "Degradar 30 %", "Con 40 % se pierde el 16,2 %; con 30 %, el 13,7 %"),
        ("Revisar lleva el doble", "40 segundos por reenvío marcado, no 20", "Fricción en lugar de degradar", "Cuesta 115 mil dólares menos por mes"),
        ("El daño vale el mínimo estimado", "USD 0,0011 por impresión, no 0,0059", "No degradar", "Alcanza con el moderador y el clasificador")]):
    y = 2.05 + i * 1.6
    forma(sl, 5.8, y, 3.3, 1.48, CORAL_T)
    texto(sl, 5.92, y, 3.08, 1.48, [[(si, {"bold": True, "size": 18})], [(det, {"size": 15})]], ancla=MEDIO, espacio=1)
    forma(sl, 9.17, y + 0.54, 0.34, 0.4, AMBAR, MSO_SHAPE.RIGHT_ARROW)
    forma(sl, 9.58, y, 3.15, 1.48, TEAL_T)
    texto(sl, 9.7, y, 2.93, 1.48, [[(ent, {"bold": True, "size": 18})], [(por, {"size": 15})]], ancla=MEDIO, espacio=1)

# 10. El simulador -----------------------------------------------------------------------------------------------
sl = diapo("El simulador recrea un mes de RedBaires, publicación por publicación", NOCHE,
           "Figura 6. Recorrido de una publicación en el simulador, hecho en Python con SimPy.")


def paso(x, y, tit, sub, col, w=2.5, h=1.25):
    forma(sl, x, y, w, h, col)
    texto(sl, x + 0.08, y, w - 0.16, h, [[(tit, {"bold": True, "size": 20, "color": BLANCO})], [(sub, {"size": 15, "color": BLANCO})]], ancla=MEDIO, alin=CEN, espacio=0)


texto(sl, 0.6, 1.4, 8, 0.4, [[("La difusión", {"bold": True, "size": 18, "color": VIOLETA})]])
for i, (tit, sub) in enumerate([("Se publica", "una cuenta y un tema"), ("La ven", "según sus seguidores"), ("Se clasifica", "¿nociva? ¿campaña?"), ("Se reenvía", "a cuentas nuevas")]):
    paso(0.6 + i * 3.21, 1.95, tit, sub, VIOLETA)
    if i < 3:
        linea(sl, 3.12 + i * 3.21, 2.57, 3.79 + i * 3.21, 2.57, NOCHE, 3, flecha=True)
linea(sl, 11.48, 1.95, 11.48, 1.62, NOCHE, 3); linea(sl, 11.48, 1.62, 5.06, 1.62, NOCHE, 3); linea(sl, 5.06, 1.62, 5.06, 1.93, NOCHE, 3, flecha=True)
texto(sl, 6.6, 1.27, 3.4, 0.36, [[("cada reenvío vuelve a empezar", {"size": 15, "bold": True})]], alin=CEN)
texto(sl, 0.6, 3.6, 5, 0.4, [[("La moderación, en paralelo", {"bold": True, "size": 18, "color": TEAL})]])
for x, tit, sub in [(7.02, "Espera en la cola", "lo marcado, en orden"), (3.81, "La revisan", "1 o 2 moderadores"), (0.6, "Se baja", "o se aprueba")]:
    paso(x, 4.1, tit, sub, TEAL)
linea(sl, 8.27, 3.22, 8.27, 4.07, NOCHE, 3, flecha=True)
linea(sl, 7.0, 4.72, 6.33, 4.72, NOCHE, 3, flecha=True); linea(sl, 3.79, 4.72, 3.12, 4.72, NOCHE, 3, flecha=True)
forma(sl, 9.95, 4.1, 2.78, 1.25, CORAL_T)
texto(sl, 10.05, 4.1, 2.6, 1.25, [[("Lo que se baja deja de reenviarse", {"bold": True, "size": 17, "color": c("B42329")})]], ancla=MEDIO, alin=CEN)
for i, (g, ch, col, fon) in enumerate([("5.000", "publicaciones reales, de 180 días, para medir cómo se difunden", VIOLETA, VIOLETA_T),
                                       ("47 mil", "publicaciones por mes simulado", TEAL, TEAL_T),
                                       ("1 mes", "por corrida, después de 2 días de arranque que no se cuentan", c("9A6200"), AMBAR_T)]):
    ficha(sl, 0.6 + i * 4.11, 5.6, 3.91, 1.2, g, ch, col, fon, size=26, chico_size=15)

# 11. Confianza --------------------------------------------------------------------------------------------------
sl = diapo("Le creemos al simulador porque reproduce lo que pasa hoy", NOCHE,
           "Figura 7. Demora de moderación real y simulada. Fuente: muestra de RedBaires y 73 meses simulados.")
forma(sl, 0.6, 1.55, 6.1, 5.2, NIEBLA if False else c("F3F4FB"))
texto(sl, 0.85, 1.65, 5.6, 0.5, [[("Demora en moderar, en minutos", {"bold": True, "size": 20})]])
for g, (lab, vals) in enumerate([("La mitad de los casos se modera antes de", (139, 144)), ("9 de cada 10 se moderan antes de", (353, 340))]):
    y = 2.3 + g * 2.2
    texto(sl, 0.85, y, 5.6, 0.4, [lab], size=17)
    for j, (v, col, nom) in enumerate(zip(vals, (NOCHE, VIOLETA), ("Real", "Simulado"))):
        yy = y + 0.48 + j * 0.68
        texto(sl, 0.85, yy, 1.15, 0.58, [[(nom, {"size": 16})]], ancla=MEDIO, espacio=0)
        forma(sl, 2.0, yy, 3.6 * v / 353, 0.58, col, MSO_SHAPE.RECTANGLE)
        texto(sl, 2.05 + 3.6 * v / 353, yy, 0.9, 0.58, [[(str(v), {"bold": True, "size": 22})]], ancla=MEDIO, espacio=0)
for i, (tit, sub, col, fon) in enumerate([
        ("73 meses por alternativa", "Todas con las mismas publicaciones. Alcanza para distinguir diferencias de 7.920 dólares, medio sueldo de moderador", VIOLETA, VIOLETA_T),
        ("Responde bien cuando se lo exige", "Con 50 % más de publicaciones, la cola llega a 11.020 con un moderador y a 36 con dos", TEAL, TEAL_T),
        ("Su límite", "El 12 % de los meses de hoy se desborda más que en la realidad; eso agranda el ahorro un 2 %", c("B42329"), CORAL_T)]):
    y = 1.55 + i * 1.77
    forma(sl, 6.95, y, 5.78, 1.66, fon); forma(sl, 6.95, y, 0.12, 1.66, col, MSO_SHAPE.RECTANGLE)
    texto(sl, 7.25, y + 0.03, 5.35, 1.6, [[(tit, {"bold": True, "size": 21, "color": col})], [(sub, {"size": 17})]], ancla=MEDIO, espacio=1)

# 12. Demo -------------------------------------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(7.4, 4.7))
findes(ax)
for k, nom in (("hoy", "Hoy"), ("c2+dg40+cl", "Con el plan")):
    s = H[k][H[k].semilla == 100].set_index("hora").cola_media
    ax.plot(s.index / 24, s, color=COL[k], lw=2.4, label=f"{nom}: hasta {s.max():.0f}")
    print("demo", nom, round(s.max(), 1))
ax.set(xlim=(0, 30), xlabel="Día del mes", ylabel="Casos en espera"); ax.set_ylim(0)
ax.grid(axis="y", color="#E3E6F0"); ax.set_axisbelow(True)
ax.legend(frameon=False, loc="upper center", ncol=2, bbox_to_anchor=(.5, 1.14))
fig.savefig(f"{FIG}/e12_demo.png", dpi=200, bbox_inches="tight"); plt.close(fig)
sl = diapo("El simulador en vivo: el mismo mes, hoy y con el plan", NOCHE,
           "Figura 8. Cola de moderación en un mes simulado. Un mes muestra cómo se comporta; la decisión se tomó con 73.")
for i, (preg, com, col, fon) in enumerate([
        ("¿Qué cambia con el plan?", "python demo_defensa.py", TEAL, TEAL_T),
        ("¿Y si hay 10 % más de publicaciones?", "python demo_defensa.py --volumen 1.1", CORAL, CORAL_T),
        ("¿Y si revisar lleva el doble?", "python demo_defensa.py --revision 40", VIOLETA, VIOLETA_T)]):
    y = 1.55 + i * 1.77
    forma(sl, 0.6, y, 5.3, 1.66, fon)
    medalla(sl, 0.8, y + 0.2, i + 1, col)
    texto(sl, 1.55, y + 0.08, 4.3, 0.9, [[(preg, {"bold": True, "size": 21})]], ancla=MEDIO, espacio=0)
    tb = texto(sl, 0.8, y + 1.05, 5.0, 0.5, [com], size=14, color=GRIS, ancla=MEDIO, espacio=0)
    for r in tb.text_frame.paragraphs[0].runs:
        r.font.name = "Consolas"
sl.shapes.add_picture(f"{FIG}/e12_demo.png", Inches(6.1), Inches(1.6), width=Inches(6.75))

assert numero[0] == 12
p.save(SALIDA)
print(SALIDA)
