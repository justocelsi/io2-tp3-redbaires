"""Arma la presentación de la defensa del final (martes 22/12/2026) sobre la plantilla de la cátedra.

Uso, desde parte-c/, con un Python que tenga python-pptx y Pillow:
    python defensa/armar_presentacion.py <plantilla.pptx>
La plantilla es «Template-Estructura Defensa Simulacion.pptx» del campus. Sale defensa/26C2-G05-Respaldo-Preguntas.pptx (no se presenta: es el respaldo para las preguntas).
Los números salen de correcciones-final.md, del informe del TP3C y de resultados/final/*.csv.

Orden (9/12/2026, anuncio de la cátedra: «como una presentación de caso de negocio: ¡Resumen ejecutivo! Y luego el
sustento»): portada, resumen ejecutivo, el sustento del proyecto y la recomendación final con la tabla resumen
(defensa del proyecto, 7 a 10 min); después la defensa del simulador (modelo operativo, verificación, validación,
N y longitud de corrida, demo y dificultades, 7 a 10 min); al final, el anexo para las preguntas.
"""
import os, sys, copy
from PIL import Image
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

AQUI = os.path.dirname(os.path.abspath(__file__))
PC = os.path.dirname(AQUI)                                   # parte-c/
TM = os.path.expanduser("~/code/taskmaster/facultad/11.87-investigacion-operaciones-ii")
PLANTILLA = sys.argv[1] if len(sys.argv) > 1 else os.path.join(TM, "Template-Estructura Defensa Simulacion.pptx")
SALIDA = os.path.join(AQUI, "26C2-G05-Respaldo-Preguntas.pptx")

NAVY, AZUL, NARANJA, ROJO = RGBColor(0x1F, 0x2A, 0x44), RGBColor(0x2A, 0x7B, 0xE4), RGBColor(0xE0, 0x62, 0x20), RGBColor(0xB5, 0x40, 0x3A)
GRIS, TINTE, BLANCO, VERDE = RGBColor(0x5B, 0x64, 0x72), RGBColor(0xEE, 0xF3, 0xFB), RGBColor(0xFF, 0xFF, 0xFF), RGBColor(0x2E, 0x7D, 0x4F)
LINEA = RGBColor(0xD5, 0xDB, 0xE3)
FUENTE = "Calibri"

p = Presentation(PLANTILLA)
# Se sacan las siete diapositivas guía de la plantilla; quedan sus patrones y su tema.
for sid in list(p.slides._sldIdLst):
    p.part.drop_rel(sid.rId)
    p.slides._sldIdLst.remove(sid)
LAY = {l.name: l for l in p.slide_layouts}
W, H = p.slide_width, p.slide_height
numero = [0]


def run(par, texto, size=16, bold=False, color=NAVY, italic=False, font=FUENTE):
    r = par.add_run()
    r.text = texto
    f = r.font
    f.size, f.bold, f.italic, f.name = Pt(size), bold, italic, font
    f.color.rgb = color
    return r


def caja(sl, x, y, w, h, parrafos, size=16, color=NAVY, anchor=MSO_ANCHOR.TOP, align=PP_ALIGN.LEFT, margen=0.05, espacio=6):
    """parrafos: lista de str o de listas de (texto, dict de estilo)."""
    tb = sl.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    for lado in ("margin_left", "margin_right", "margin_top", "margin_bottom"):
        setattr(tf, lado, Inches(margen))
    for i, par in enumerate(parrafos):
        pa = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        pa.alignment = align
        pa.space_after = Pt(espacio)
        trozos = [(par, {})] if isinstance(par, str) else par
        for texto, est in trozos:
            run(pa, texto, **{"size": size, "color": color, **est})
    return tb


def rect(sl, x, y, w, h, relleno=TINTE, forma=MSO_SHAPE.ROUNDED_RECTANGLE, linea=None):
    s = sl.shapes.add_shape(forma, Inches(x), Inches(y), Inches(w), Inches(h))
    s.fill.solid()
    s.fill.fore_color.rgb = relleno
    if linea is None:
        s.line.fill.background()
    else:
        s.line.color.rgb = linea
    s.shadow.inherit = False
    if forma == MSO_SHAPE.ROUNDED_RECTANGLE:
        s.adjustments[0] = 0.06
    s.text_frame.text = ""
    return s


def imagen(sl, ruta, x, y, w=None, h=None):
    ancho, alto = Image.open(ruta).size
    if w and h:                                  # entra en la caja sin deformarse, centrada
        r = min(w / ancho, h / alto)
        ww, hh = ancho * r, alto * r
        return sl.shapes.add_picture(ruta, Inches(x + (w - ww) / 2), Inches(y + (h - hh) / 2), Inches(ww), Inches(hh))
    if w:
        return sl.shapes.add_picture(ruta, Inches(x), Inches(y), width=Inches(w))
    return sl.shapes.add_picture(ruta, Inches(x), Inches(y), height=Inches(h))


def diapo(titulo, notas, fuente=None, layout="Title Only", anexo=False):
    sl = p.slides.add_slide(LAY[layout])
    numero[0] += 1
    t = sl.shapes.title
    t.left, t.top, t.width, t.height = Inches(0.6), Inches(0.28), Inches(12.13), Inches(1.05)
    tf = t.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.paragraphs[0].alignment = PP_ALIGN.LEFT
    run(tf.paragraphs[0], titulo, size=26, bold=True)
    pie = "RedBaires · Grupo 05 · 11.87 Investigación de Operaciones II" + (" · Anexo" if anexo else "")
    caja(sl, 0.6, 7.02, 9.0, 0.3, [pie], size=10, color=GRIS)
    caja(sl, 11.73, 7.02, 1.0, 0.3, [str(numero[0])], size=10, color=GRIS, align=PP_ALIGN.RIGHT)
    if fuente:
        caja(sl, 0.6, 6.62, 12.13, 0.36, [fuente], size=11, color=GRIS)
    sl.notes_slide.notes_text_frame.text = notas
    return sl


def tarjeta(sl, x, y, w, h, grande, chica, color=NAVY, size_grande=30, relleno=TINTE):
    rect(sl, x, y, w, h, relleno)
    caja(sl, x + 0.15, y + 0.12, w - 0.3, h - 0.24,
         [[(grande, {"size": size_grande, "bold": True, "color": color})], [(chica, {"size": 14, "color": NAVY})]],
         anchor=MSO_ANCHOR.MIDDLE, espacio=2)


def tabla(sl, x, y, w, filas, anchos, size=13, alto_fila=0.4, resaltar=(), centrar_desde=1, alto_enc=None):
    nf, nc = len(filas), len(filas[0])
    gt = sl.shapes.add_table(nf, nc, Inches(x), Inches(y), Inches(w), Inches(alto_fila * nf))
    tb = gt.table
    tbl_pr = tb._tbl.tblPr
    for atr in ("bandRow", "firstRow"):
        tbl_pr.set(atr, "0")
    total = sum(anchos)
    for j, a in enumerate(anchos):
        tb.columns[j].width = Emu(int(Inches(w) * a / total))
    for i, fila in enumerate(filas):
        tb.rows[i].height = Inches(alto_enc if (i == 0 and alto_enc) else alto_fila)
        for j, texto in enumerate(fila):
            c = tb.cell(i, j)
            c.margin_left = c.margin_right = Inches(0.08)
            c.margin_top = c.margin_bottom = Inches(0.03)
            c.vertical_anchor = MSO_ANCHOR.MIDDLE
            c.fill.solid()
            if i == 0:
                c.fill.fore_color.rgb = NAVY
            elif i in resaltar:
                c.fill.fore_color.rgb = RGBColor(0xD9, 0xE8, 0xFB)
            else:
                c.fill.fore_color.rgb = BLANCO if i % 2 else RGBColor(0xF6, 0xF8, 0xFB)
            tf = c.text_frame
            tf.word_wrap = True
            pa = tf.paragraphs[0]
            pa.alignment = PP_ALIGN.LEFT if j < centrar_desde else PP_ALIGN.CENTER
            run(pa, texto, size=size, bold=(i == 0 or i in resaltar), color=BLANCO if i == 0 else NAVY)
    return gt


def fig(nombre):
    return os.path.join(PC, nombre)


RONDA2 = "73 réplicas de un mes por alternativa, con las mismas semillas; el ± es la semiamplitud del IC del 95 %."

# 1. Portada ----------------------------------------------------------------------------------------------------
sl = p.slides.add_slide(LAY["1_Title Slide"])
numero[0] += 1
t = sl.shapes.title
t.left, t.top, t.width, t.height = Inches(0.6), Inches(0.9), Inches(7.6), Inches(2.1)
t.text_frame.word_wrap = True
t.text_frame.vertical_anchor = MSO_ANCHOR.BOTTOM
t.text_frame.paragraphs[0].alignment = PP_ALIGN.LEFT
run(t.text_frame.paragraphs[0], "RedBaires: cuánto cuesta frenar los rumores y qué conviene hacer", size=36, bold=True)
sub = sl.placeholders[1]
sub.left, sub.top, sub.width, sub.height = Inches(0.6), Inches(3.15), Inches(7.4), Inches(1.9)
stf = sub.text_frame
stf.word_wrap = True
stf.paragraphs[0].alignment = PP_ALIGN.LEFT
run(stf.paragraphs[0], "Un simulador de eventos discretos de cómo se propagan las publicaciones nocivas, para evaluar cuatro "
    "medidas: más moderadores, un clasificador mejor, fricción a los reenvíos y degradar el alcance de las campañas.", size=17, color=GRIS)
pa = stf.add_paragraph()
pa.alignment = PP_ALIGN.LEFT
pa.space_before = Pt(10)
run(pa, "Objetivo: ", size=17, bold=True)
run(pa, "recomendar la combinación más barata que no pierda más del 15 % de las impresiones legítimas de hoy.", size=17, color=GRIS)
rect(sl, 8.75, 0.9, 3.98, 4.15, NAVY)
caja(sl, 9.05, 1.1, 3.4, 3.75, [
    [("Hoy RedBaires sirve", {"size": 17, "color": BLANCO})],
    [("984 millones", {"size": 40, "bold": True, "color": BLANCO})],
    [("de impresiones nocivas por mes, que le cuestan unos 5,8 millones de USD.", {"size": 17, "color": BLANCO})],
], anchor=MSO_ANCHOR.MIDDLE, espacio=8)
caja(sl, 0.6, 5.45, 12.1, 1.3, [
    [("Integrantes: ", {"bold": True}), ("Justo Conrado Celsi (65548), Ian Erlij (62736) y Gonzalo Ian Haro (65811) · Grupo 05", {})],
    [("Tutor: ", {"bold": True}), ("Matías Premio Prado · 11.87 Investigación de Operaciones II", {})],
    [("Fecha: ", {"bold": True}), ("martes 22 de diciembre de 2026", {})],
], size=15, espacio=4)
sl.notes_slide.notes_text_frame.text = (
    "Presenta: Justo (unos 30 segundos). Somos el grupo 05 y trabajamos para la Dirección de RedBaires. "
    "La pregunta es qué medidas conviene tomar contra la difusión de rumores, en qué intensidad y cuándo cambia la respuesta. "
    "Los 984 millones son el promedio de 73 meses simulados de la situación actual; a 0,00592 USD cada una son unos 5,8 millones de USD por mes.")

# 2. Resumen ejecutivo: el caso de negocio entero, antes del sustento (anuncio de la cátedra del 9/12/2026) --------
sl = diapo("Resumen ejecutivo: con 2 moderadores, el clasificador 95/90 y la degradación 0,40, RedBaires ahorra 867 miles de USD por mes",
           "Presenta: Justo (unos 80 segundos). Es el caso de negocio entero en una diapositiva, como pidió la cátedra: "
           "primero el resumen ejecutivo y después el sustento. "
           "El problema: RedBaires sirve 984 millones de impresiones nocivas por mes, y ese daño es el 99 % de lo que le cuesta. "
           "Recomendamos dos moderadores, el clasificador 95/90 y degradar 0,40 el alcance de lo que el detector marca como "
           "campaña. Baja el costo 867 miles de USD por mes, saca 240 millones de impresiones nocivas y pierde el 14,3 % de las "
           "legítimas, dentro del tope del 15 %. Con dos moderadores la latencia baja al piso de 90 minutos. Y cambia en tres "
           "casos, que son los de abajo. Todo lo que sigue es cómo llegamos a esto.",
           fuente="Hoy: ronda 2. Recomendada: barrido de intensidades. " + RONDA2 + " Las diferencias son apareadas réplica a réplica.")
rect(sl, 0.6, 1.42, 5.2, 1.1, RGBColor(0xF6, 0xF8, 0xFB), linea=LINEA)
caja(sl, 0.75, 1.47, 4.9, 1.0, [
    [("El problema", {"bold": True, "size": 15})],
    [("984 millones de impresiones nocivas por mes: el 99 % de un costo total de 5.885 miles de USD por mes, "
      "con un solo moderador al 93 %.", {"size": 13, "color": GRIS})],
], espacio=2, anchor=MSO_ANCHOR.MIDDLE)
rect(sl, 5.95, 1.42, 6.78, 1.1, NAVY)
caja(sl, 6.1, 1.47, 6.48, 1.0, [
    [("La recomendación", {"bold": True, "size": 15, "color": BLANCO})],
    [("2 moderadores + clasificador 95/90 + degradación 0,40 del alcance de las campañas detectadas",
      {"size": 16, "bold": True, "color": BLANCO})],
], espacio=2, anchor=MSO_ANCHOR.MIDDLE)
cols = [("Costo por mes", "5.885", "5.017", "miles de USD", "−867 ± 18 por mes"),
        ("Impresiones nocivas", "984", "744", "millones por mes", "−240 millones (−24 %)"),
        ("Legítimas perdidas", "0 %", "14,3 %", "de las de hoy", "tope: 15 %"),
        ("Latencia de moderación", "144", "91", "minutos, mediana", "piso: 90 minutos")]
for i, (lab, hoy, rec, uni, delta) in enumerate(cols):
    x = 0.6 + i * 3.08
    rect(sl, x, 2.67, 2.9, 1.72, TINTE)
    caja(sl, x + 0.15, 2.72, 2.6, 1.62, [
        [(lab, {"size": 14, "bold": True})],
        [(hoy, {"size": 20, "color": NARANJA, "bold": True}), ("  →  ", {"size": 20, "color": GRIS}), (rec, {"size": 26, "color": AZUL, "bold": True})],
        [(uni, {"size": 13, "color": GRIS})],
        [(delta, {"size": 14, "bold": True, "color": VERDE if i != 2 else NAVY})],
    ], espacio=2)
caja(sl, 0.6, 4.47, 12.1, 0.38, [[("Hoy", {"color": NARANJA, "bold": True}), ("  →  ", {"color": GRIS}),
                                  ("con la recomendación", {"color": AZUL, "bold": True}),
                                  ("      La recomendación cambia si:", {"bold": True})]], size=14)
casos = [("Cada revisión tarda 40 segundos", "conviene la fricción en lugar de la degradación: es 114,6 ± 8,4 miles de USD por mes más barata"),
         ("Sube la carga (volumen +10 %, campañas más fuertes, remoción a la mitad)", "bajar la degradación a 0,3, que queda dentro del tope en las ocho condiciones"),
         ("La impresión nociva vale el mínimo de su rango, 0,0011 USD", "alcanza con 2 moderadores y el clasificador, sin degradación")]
for i, (si, entonces) in enumerate(casos):
    y = 4.92 + i * 0.57
    rect(sl, 0.6, y, 12.13, 0.5, RGBColor(0xF6, 0xF8, 0xFB))
    caja(sl, 0.75, y + 0.02, 11.9, 0.46, [[(si + ": ", {"bold": True}), (entonces, {"color": GRIS})]], size=13, anchor=MSO_ANCHOR.MIDDLE)

# 3. El problema, primer sustento ------------------------------------------------------------------------------------------------
sl = diapo("Hoy el 99 % del costo es el daño de las impresiones nocivas, y un solo moderador trabaja al 93 %",
           "Presenta: Justo (unos 40 segundos). Arranca el sustento. Hoy cuesta 5.885 miles de USD por mes, y casi todo (983,6 millones de "
           "impresiones nocivas por 0,00592 USD, unos 5.823 miles) es daño de lo nocivo: los sueldos y la revisión son "
           "chicos al lado. Por eso la pregunta es cuántas impresiones nocivas saca cada medida y cuánto contenido legítimo "
           "se lleva puesto. El moderador está casi saturado: la latencia de 144 minutos reproduce los 139 observados. "
           "El tope del 15 % lo pusimos nosotros: sin tope, lo más barato es frenar casi todos los reenvíos y perder el "
           "78 % de las impresiones legítimas, y eso destruye el negocio.",
           fuente="Situación actual (1 moderador y el Centinela de hoy), ronda 2: " + RONDA2 + " La latencia es la mediana de las réplicas.")
for i, (g, c) in enumerate([("5.885 ± 30", "miles de USD por mes de costo total"),
                            ("984 millones", "de impresiones nocivas servidas por mes"),
                            ("144 min", "de latencia mediana de moderación (observada: 139)"),
                            ("93 %", "de ocupación media del único moderador")]):
    tarjeta(sl, 0.6 + (i % 2) * 3.35, 1.6 + (i // 2) * 2.45, 3.15, 2.25, g, c, color=NARANJA if i else NAVY, size_grande=32)
rect(sl, 7.55, 1.6, 5.18, 4.7, RGBColor(0xF6, 0xF8, 0xFB), linea=LINEA)
caja(sl, 7.8, 1.75, 4.7, 4.45, [
    [("Lo que pide la Dirección", {"bold": True, "size": 16})],
    [("«¿Conviene adoptar cada una de estas medidas? ¿En qué intensidad? ¿Cuál es el costo-beneficio de cada una?» "
      "y «bajo qué condiciones una medida que hoy parece cara se vuelve imprescindible».", {"italic": True, "size": 15, "color": GRIS})],
    [("Nuestro criterio", {"bold": True, "size": 16})],
    [("El menor costo total por mes, siempre que no se pierda más del 15 % de las impresiones legítimas de hoy.", {"size": 15})],
], espacio=8)

# 4. Cuadros finales: VD y VR -------------------------------------------------------------------------------------
sl = diapo("Cuatro palancas, dos variables de referencia y un criterio: el menor costo dentro del tope",
           "Presenta: Ian (unos 50 segundos). Las variables de decisión son las cuatro palancas que la Dirección puede mover. "
           "La fricción frena la descendencia de una publicación cuando pasa un umbral de reenvíos; la degradación baja el "
           "alcance de lo que el detector marca como campaña. Las variables de referencia son dos: las impresiones nocivas "
           "servidas y las legítimas perdidas, medidas contra la misma réplica de hoy. El costo no es variable de referencia: "
           "es el criterio, y se calcula después de simular, así que los escenarios de precio no piden correr de nuevo.",
           fuente="Precios del archivo de parámetros de la cátedra. La impresión nociva: costo social más abandono por exposición por valor de marca.")
tabla(sl, 0.6, 1.55, 7.55, [
    ["Palanca (variable de decisión)", "Hoy", "Valores probados", "Elegido"],
    ["Moderadores", "1", "1, 2 y 3", "2"],
    ["Clasificador (precisión / recall)", "Centinela", "0,85 / 0,75 y 0,95 / 0,90, con 2 moderadores", "0,95 / 0,90"],
    ["Fricción a los reenvíos (umbral; reducción)", "no", "umbral 5, 10 y 20; reducción 0,3, 0,45 y 0,6", "no entra"],
    ["Degradación del alcance", "no", "0,3, 0,5 y 0,8; sobre la combinación, de 0,35 a 0,50", "0,40"],
], [2.3, 1.0, 3.0, 1.15], size=14, alto_fila=0.78, alto_enc=0.5)
tarjeta(sl, 8.45, 1.55, 4.28, 1.25, "Impresiones nocivas", "servidas, en millones por mes", color=AZUL, size_grande=22)
tarjeta(sl, 8.45, 2.95, 4.28, 1.25, "Legítimas perdidas", "en % de las de hoy, en la misma réplica", color=AZUL, size_grande=22)
caja(sl, 8.45, 4.35, 4.28, 2.2, [
    [("Costo total por mes (el criterio)", {"bold": True, "size": 15})],
    [("0,00592 USD por impresión nociva + 0,0009 por legítima perdida + 1,50 por publicación legítima bajada "
      "+ 0,12 por ítem revisado + 15.840 por moderador + 120 por día de cuenta degradada + 11.572 del clasificador nuevo.",
      {"size": 14, "color": GRIS})],
], espacio=4)

# 5. Experimentación --------------------------------------------------------------------------------------------
sl = diapo("Fricción y degradación juntas pasan el tope; con el clasificador, la degradación es la que más nocivas saca",
           "Presenta: Ian (unos 60 segundos). Primero cada palanca sola con 30 réplicas, para descartar lo que pasaba el tope. "
           "Con lo que quedó, las 12 combinaciones con 73 réplicas: N sale de pedir un error de ±7.920 USD por mes, medio "
           "sueldo de moderador, que es la decisión más chica. En el gráfico, cada punto es una combinación: abajo y a la "
           "izquierda es mejor. Las tres que juntan fricción y degradación pierden más del 21 % de las legítimas. "
           "La más baja dentro del tope es 2 moderadores + degradación + clasificador.",
           fuente="Ronda 2: las 12 combinaciones, " + RONDA2)
imagen(sl, fig("figuras/c4_nocivas_vs_legitimas.png"), 0.6, 1.45, w=7.9, h=5.1)
pasos = [("1", "Ronda 1", "cada palanca sola: 14 alternativas por 30 réplicas; se descarta lo que pasa el tope"),
         ("2", "Ronda 2", "las 12 combinaciones por 73 réplicas (error de ±7.920 USD por mes, medio sueldo)"),
         ("3", "Intensidad", "sobre la combinación finalista, con el tope como restricción"),
         ("4", "Sensibilidad", "8 condiciones que la empresa no decide, por 73 réplicas")]
for i, (n, tit, txt) in enumerate(pasos):
    y = 1.55 + i * 1.22
    c = sl.shapes.add_shape(MSO_SHAPE.OVAL, Inches(8.8), Inches(y + 0.1), Inches(0.55), Inches(0.55))
    c.fill.solid(); c.fill.fore_color.rgb = AZUL; c.line.fill.background(); c.shadow.inherit = False
    c.text_frame.text = ""
    run(c.text_frame.paragraphs[0], n, size=16, bold=True, color=BLANCO)
    c.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
    caja(sl, 9.5, y, 3.25, 1.15, [[(tit, {"bold": True, "size": 15})], [(txt, {"size": 14, "color": GRIS})]], espacio=2)

# 6. Intensidad -------------------------------------------------------------------------------------------------
sl = diapo("La intensidad óptima de la degradación es la que toca el tope: elegimos 0,40",
           "Presenta: Ian (unos 60 segundos). El tutor nos marcó que filtramos "
           "las intensidades con cada palanca sola, y que combinada con el clasificador la degradación podía subir. Hicimos "
           "el barrido. A la izquierda, cuánto se ahorra contra la 0,3; a la derecha, cuánto se pierde de legítimas. "
           "El costo baja siempre y las pérdidas suben siempre, así que el óptimo es el borde: 0,42 con el extremo superior "
           "del intervalo. Elegimos 0,40 para dejar margen, porque en la sensibilidad las legítimas perdidas se mueven más "
           "que 0,3 puntos. La degradación se cobra 120 USD por día de cuenta grande detectada, igual con cualquier intensidad: "
           "subirla sólo agrega legítimas perdidas, y por eso cada punto de tope rinde tanto.",
           fuente="2 moderadores + clasificador 95/90 + degradación: 0,40 y 0,42 con 73 réplicas; 0,35, 0,45 y 0,50 con 30. Diferencias apareadas contra la 0,3.")
imagen(sl, fig("figuras-final/f2_intensidad_degradacion.png"), 0.6, 1.4, w=12.13, h=4.3)
rect(sl, 0.6, 5.8, 12.13, 0.75, TINTE)
caja(sl, 0.75, 5.8, 11.9, 0.75, [[("Cada 0,05 más de intensidad: ", {"bold": True}),
                                   ("entre 37 y 52 miles de USD menos por mes y entre 0,9 y 1,4 puntos más de legítimas perdidas. ", {}),
                                   ("0,40 deja 0,7 puntos de margen; 0,42 ahorra 17 miles más con 0,3.", {"bold": True})]],
     size=15, anchor=MSO_ANCHOR.MIDDLE)

# 7. Nocivas por día --------------------------------------------------------------------------------------------
sl = diapo("La recomendada sirve menos nocivas todos los días, y su peor día queda debajo de un fin de semana de hoy",
           "Presenta: Ian (unos 40 segundos). Es lo que nos pidió el tutor: cómo evolucionan las variables dentro del mes. "
           "La línea llena es el promedio de 30 réplicas y la punteada, el máximo. Los fines de semana suben las dos porque "
           "se publica un 18 % más. El peor día de la recomendada, 35,3 millones, queda por debajo de un sábado promedio de hoy.",
           fuente="30 réplicas de un mes (semillas 100 a 129), hoy contra 2 moderadores + clasificador 95/90 + degradación 0,40.")
imagen(sl, fig("figuras-final/f3_nocivas_por_dia.png"), 0.6, 1.45, w=8.4, h=5.05)
tarjeta(sl, 9.25, 1.6, 3.48, 2.3, "32,9 → 24,8", "millones de impresiones nocivas por día, promedio", color=AZUL, size_grande=30)
tarjeta(sl, 9.25, 4.1, 3.48, 2.3, "46,5 → 35,3", "millones el peor día de todas las réplicas", color=AZUL, size_grande=30)

# 8. Recursos ---------------------------------------------------------------------------------------------------
sl = diapo("Con dos moderadores la cola queda acotada: 151 ítems como máximo, contra 1.499 hoy",
           "Presenta: Ian (unos 50 segundos). Arriba la cola, abajo la ocupación, hora por hora. Con un moderador la cola se arma el fin de semana y tarda días en bajar; el moderador está al 100 % en "
           "tres de cada cuatro horas. Con dos, la cola casi no existe y la ocupación oscila con el día entre 32 % y 78 %. "
           "Las publicaciones vivas, que no están en el gráfico, quedan acotadas en las dos (máximo 360 hoy y 296 con la "
           "recomendada): el consumo de recursos no crece sin límite.",
           fuente="30 réplicas de un mes; promedio de las réplicas y, en punteado, el máximo. Peor episodio: las 24 horas con más cola del mes.")
imagen(sl, fig("defensa/figuras/d2_cola_ocupacion.png"), 0.6, 1.45, w=7.75, h=5.1)
for i, (g, c) in enumerate([("1.499 → 151", "ítems: la cola máxima en una hora"),
                            ("73,6 % → 2,5 %", "de las horas con los moderadores al 100 %"),
                            ("93 % → 59 %", "de ocupación media de los moderadores"),
                            ("595 → 12", "ítems en cola, promedio del peor episodio de 24 horas")]):
    tarjeta(sl, 8.6, 1.5 + i * 1.27, 4.13, 1.15, g, c, color=AZUL, size_grande=22)

# 9. Sensibilidad -----------------------------------------------------------------------------------------------
sl = diapo("La degradación 0,40 aguanta las condiciones favorables; si la carga sube, hay que bajarla a 0,3",
           "Presenta: Ian (unos 60 segundos). Movimos ocho cosas que la empresa no decide y los datos no confirman. "
           "En gris la degradación 0,3, en azul la 0,40. Arriba, con menos volumen, más remoción o revisión más rápida, la "
           "0,40 entra en el tope y es la más barata. En las cuatro de abajo la pasa por entre 0,2 y 1,2 puntos, y la 0,3 "
           "queda adentro. Ojo: buena parte de esa suba viene de la base, porque hoy colapsa y sirve más contenido legítimo, "
           "y las pérdidas se miden contra hoy. Con 40 segundos por ítem gana la fricción. Por eso decimos que la intensidad "
           "es una perilla: 0,40 con la carga de hoy, 0,3 si sube.",
           fuente="73 réplicas por condición y alternativa, con las mismas semillas. Lo que gana es lo más barato dentro del tope.")
imagen(sl, fig("defensa/figuras/d1_sensibilidad_tope.png"), 0.6, 1.4, w=12.13, h=4.55)
caja(sl, 0.6, 6.0, 12.13, 0.6, [[("Con 40 segundos por ítem revisado ", {"bold": True}),
                                   ("gana la fricción, por 114,6 ± 8,4 miles de USD por mes. Con la remoción a la mitad, la degradación 0,3 y la fricción empatan (7,2 ± 7,4).", {"color": GRIS})]],
     size=15)

# 10. Alcance y modelo ------------------------------------------------------------------------------------------
sl = diapo("El modelo sigue cada publicación generación por generación, y la moderación la alcanza sólo por la fracción removida",
           "Presenta: Gonzalo (unos 60 segundos). El diagrama es el IDEF0 de las seis actividades. La publicación da vueltas "
           "por exponer, clasificar y reenviar una vez por generación. La moderación corre en paralelo sobre otra entidad, el "
           "ítem, y vuelve a la publicación sólo por la fracción removida, la flecha roja. Si la publicación hiciera la cola "
           "ella misma dejaría de propagarse mientras espera, y en los datos eso no pasa. La escala: la muestra es un recorte "
           "de 28 publicaciones por día; la subimos hasta que la cola reprodujera la latencia observada.",
           fuente="IDEF0, nivel A0, del informe del TP3C.")
imagen(sl, fig("figuras/c2_idef0_a0.png"), 0.6, 1.45, w=7.6, h=5.1)
caja(sl, 8.5, 1.5, 4.23, 5.1, [
    [("Alcance", {"bold": True})],
    [("Un mes de la plataforma, a 57,3 veces el volumen de la muestra: unas 1.600 publicaciones por día. Las cuentas son atributos del frente de reenvíos, no entidades.", {"color": GRIS})],
    [("Entidades", {"bold": True})],
    [("La publicación, de que se publica hasta que su frente se queda sin reenvíos, y el ítem de moderación, que nace cuando Centinela marca k reenvíos.", {"color": GRIS})],
    [("Eventos", {"bold": True})],
    [("Publicar, saltar de generación, el ítem llega a la bandeja (90 minutos después de la marca) y fin de revisión. Recurso: los moderadores, con una cola FIFO.", {"color": GRIS})],
], size=14, espacio=4)

# 11. Lógica del bucle (KAN-1008) -------------------------------------------------------------------------------
sl = diapo("El bucle de cada generación siempre termina: a lo sumo 16 vueltas, de la generación 0 a la 15, y cada reenvío genera menos de uno",
           "Presenta: Gonzalo (unos 50 segundos). Es la lógica principal. Cada vuelta es una generación nueva de reenvíos, "
           "hecha por otras cuentas. Se marcan k de los n reenvíos vivos, esos k se moderan una sola vez, y si se baja alguno "
           "sube f, la fracción removida, que achica a todos los hijos que vienen. El lazo no es infinito por dos razones: "
           "el decaimiento por generación vale cero en la 15, la más profunda observada (la publicación original es la 0), y desde la primera generación cada "
           "reenvío orgánico genera 0,815 en promedio, menos de uno. Un control del simulador frena la corrida si alguna "
           "publicación pasara la generación 15.",
           fuente="Hijos medidos en la muestra de la cátedra, sin las 14 cascadas cortadas en 500 eventos.")
imagen(sl, os.path.join(TM, "figuras-defensa/logica-del-bucle.png"), 0.6, 1.45, w=7.2, h=5.1)
caja(sl, 8.2, 1.5, 4.53, 5.1, [
    [("Principales variables", {"bold": True})],
    [("g: ", {"bold": True}), ("generación de la publicación", {"color": GRIS})],
    [("n: ", {"bold": True}), ("reenvíos vivos del frente", {"color": GRIS})],
    [("k: ", {"bold": True}), ("reenvíos que marca Centinela, k ≤ n", {"color": GRIS})],
    [("f: ", {"bold": True}), ("fracción removida; sólo puede subir", {"color": GRIS})],
    [("λ: ", {"bold": True}), ("hijos esperados del frente: Rᵢ de cada tipo de cuenta × δ(g) × (1 − f) × degradación × fricción", {"color": GRIS})],
    [("Por qué termina", {"bold": True})],
    [("δ(16) = 0, y un reenvío orgánico genera 0,815 hijos en promedio (las campañas, 0,88).", {"color": GRIS})],
    [("Variables de estado: ", {"bold": True}), ("cola, ocupación y publicaciones vivas.", {"color": GRIS})],
], size=14, espacio=4)

# 12. Cuantificaciones a priori ---------------------------------------------------------------------------------
sl = diapo("Lo que se esperaba antes de simular se cumplió: todo el valor de la moderación está en el segundo moderador",
           "Presenta: Justo (unos 60 segundos). A la izquierda, de dónde sale cada variable aleatoria. Con tantos datos "
           "ninguna distribución pasa Kolmogorov-Smirnov para la demora entre generaciones; la gamma es la que más se acerca, "
           "y la mezcla de dos canales entra en la sensibilidad. A la derecha, la evaluación a priori: una fila M/M/1 decía que "
           "el segundo moderador lleva la latencia al piso y el tercero no agrega nada, y la simulación dio eso. El segundo "
           "moderador evita más de lo esperado porque la carga sube a la tarde y una publicación se modera en cada generación.",
           fuente="Muestra de 5.000 publicaciones en 180 días. A priori: proceso de ramificación y fila M/M/c de la parte A.")
tabla(sl, 0.6, 1.5, 7.35, [
    ["Variable", "Distribución o valor", "De dónde sale"],
    ["Llegada de publicaciones", "exponencial, tasa por hora; fin de semana +17,8 %", "KS: D = 0,014"],
    ["Hijos de cada reenvío", "Poisson, media Rᵢ por tipo de cuenta × δ(g)", "BROADCASTER 4,44; estándar 0,59"],
    ["Demora entre generaciones", "gamma, forma 0,55 y escala 128 min", "D = 0,080, la mejor de 4"],
    ["Latencia de moderación", "90 min fijos + espera en la cola", "mediana observada 139 min"],
    ["Revisión de un ítem", "Erlang de k fases de 20 s", "0,12 USD por ítem / 22 por hora"],
    ["Impresiones de un reenvío", "0,15 × seguidores de quien reenvía", "mediana del cociente"],
], [2.0, 3.1, 2.25], size=13, alto_fila=0.66, alto_enc=0.45)
tabla(sl, 8.25, 1.5, 4.48, [
    ["", "A priori", "Simulado"],
    ["Latencia, 1 moderador", "161 min", "144 (mediana)"],
    ["Latencia, 2 moderadores", "90 min", "90,5 min"],
    ["Tercer moderador", "no cambia nada", "90,4 min"],
    ["Nocivas que evita el segundo", "≈ 2 %", "3,5 %"],
], [1.9, 1.25, 1.33], size=13, alto_fila=0.66, alto_enc=0.45)
caja(sl, 8.25, 5.0, 4.48, 1.5, [[("Lo que ninguna moderación resuelve: ", {"bold": True}),
                                   ("el 26 % de las impresiones nocivas es de la publicación original, antes de cualquier marca.", {"color": GRIS})]],
     size=14)

# 13. Recomendación final con tabla resumen: cierra la defensa del proyecto ---------------------------------------------------------------------
sl = diapo("Recomendación: pasar a 2 moderadores, sumar el clasificador 95/90 y degradar 0,40 las campañas detectadas",
           "Presenta: Justo (unos 60 segundos). La tabla resume las finalistas. "
           "La columna que decide es la diferencia apareada contra la recomendada: ninguna toca el cero. Lo que haríamos en "
           "el lugar de la Dirección: el segundo moderador y el clasificador ya, porque le ganan a hoy con cualquier precio de "
           "la impresión nociva; la degradación en 0,40, y bajarla a 0,3 si sube el volumen o se refuerzan las campañas. "
           "Cerrar con: ¿preguntas?",
           fuente="Ronda 2 y barrido de intensidades: " + RONDA2 + " Diferencias apareadas réplica a réplica; la de la fricción, 117,5 ± 8,7 con Bonferroni para tres comparaciones.")
tabla(sl, 0.6, 1.5, 12.13, [
    ["Alternativa", "Costo (miles de USD por mes)", "Cuánto más cuesta por mes que la recomendada", "Nocivas (millones por mes)", "Legítimas perdidas", "Dentro del tope"],
    ["Situación actual: 1 moderador", "5.885 ± 30", "+867 ± 18", "984", "0 %", "sí"],
    ["2 moderadores + clasificador", "5.193 ± 20", "+175 ± 7", "870", "−1,8 %", "sí"],
    ["2 moderadores + clasificador + fricción", "5.135 ± 19", "+118 ± 7", "831", "10,7 %", "sí"],
    ["2 moderadores + clasificador + degradación 0,3", "5.114 ± 18", "+96 ± 2", "766", "11,7 %", "sí"],
    ["2 moderadores + clasificador + degradación 0,40", "5.017 ± 18", "recomendada", "744", "14,3 %", "sí, 0,7 puntos de margen"],
], [3.5, 1.7, 2.2, 1.55, 1.35, 1.85], size=14, alto_fila=0.55, resaltar=(5,), alto_enc=0.75)
rect(sl, 0.6, 5.15, 12.13, 1.35, TINTE)
caja(sl, 0.8, 5.2, 11.75, 1.25, [
    [("Lo que haríamos en lugar de la Dirección: ", {"bold": True}),
     ("el segundo moderador y el clasificador ya, porque le ganan a la situación actual con cualquier precio de la impresión nociva; "
      "la degradación en 0,40, bajándola a 0,3 si sube el volumen o se refuerzan las campañas; y si la revisión pasa a tardar 40 segundos por ítem, fricción en lugar de degradación.", {"color": GRIS})],
], size=15, anchor=MSO_ANCHOR.MIDDLE)

# S1. El simulador: portadilla de la segunda instancia de la defensa (7 a 10 minutos) ------------------------------
sl = p.slides.add_slide(LAY["Section Header"])
numero[0] += 1
t = sl.shapes.title
t.left, t.top, t.width, t.height = Inches(0.6), Inches(2.3), Inches(12.1), Inches(1.3)
t.text_frame.paragraphs[0].alignment = PP_ALIGN.LEFT
run(t.text_frame.paragraphs[0], "El simulador", size=40, bold=True)
body = sl.placeholders[1]
body.left, body.top, body.width, body.height = Inches(0.6), Inches(3.7), Inches(12.1), Inches(2.4)
bt = body.text_frame
bt.word_wrap = True
run(bt.paragraphs[0], " · ".join(["Cómo está hecho", "Cómo se sabe que anda", "Cuántas corridas y de qué largo",
                                  "Demo con las preguntas de la Dirección", "Dificultades"]), size=18, color=GRIS)
sl.notes_slide.notes_text_frame.text = (
    "Arranca la defensa del simulador, de 7 a 10 minutos contando el simulador andando. Lo anterior fue el proyecto. "
    "Acá va cómo está construido el modelo operativo, cómo se verificó y validó, de dónde salen N y la longitud de corrida, "
    "la demo y las dificultades.")

# S2. Modelo operativo: cómo está hecho ------------------------------------------------------------------------------
sl = diapo("Cómo está hecho: cada bloque del modelo es una pieza de SimPy, y la moderación toca la propagación por una sola vía",
           "Presenta: Gonzalo (unos 90 segundos). El simulador está en Python con SimPy; el tutor lo aceptó con la condición "
           "de mostrar a qué bloque de AnyLogic equivale cada parte, que es la tabla de abajo. Arriba, el lazo de la "
           "publicación: una vuelta por generación, con exponer, clasificar y reenviar. Abajo, el ítem de moderación, que es "
           "el que hace la cola. La flecha roja es la única vía por la que la moderación cambia la propagación: la fracción "
           "removida, que achica a todos los hijos que vienen. Las variables de decisión entran como parámetros del "
           "experimento, así que una alternativa nueva no toca el código.",
           fuente="Simulador: parte-c/simulador.ipynb, en Python 3 con SimPy. La figura y las equivalencias son las de la parte B; la escala, la calibrada después.")
imagen(sl, os.path.join(os.path.dirname(PC), "parte-b", "figuras", "b1_bloques.png"), 0.6, 1.4, w=12.13, h=3.05)
tabla(sl, 0.6, 4.55, 12.13, [
    ["Bloque de AnyLogic", "En el simulador"],
    ["Source", "proceso llegadas: tiempos exponenciales con la tasa de cada hora, por la escala 57,3"],
    ["Delay", "env.timeout: la demora entre generaciones (gamma) y los 90 minutos hasta la bandeja"],
    ["SelectOutput", "un sorteo y un if: si Centinela marca k reenvíos, nace un ítem de moderación"],
    ["Queue + Service + ResourcePool", "simpy.Resource con c moderadores y moderadores.request(); la cola es FIFO"],
    ["Parámetros del experimento", "c, clasificador, umbral y reducción de la fricción, intensidad de la degradación y volumen"],
], [3.3, 8.83], size=12, alto_fila=0.33, centrar_desde=9, alto_enc=0.36)

# S3. Verificación: stress test y controles (era A1 del anexo)
sl = diapo("Verificación: moviendo una cosa por vez, el simulador responde para el lado esperado",
           "Presenta: Ian (unos 60 segundos). Contesta «¿cómo saben que el simulador anda?». Una semana por escenario, misma semilla, moviendo una cosa "
           "por vez. Lo inesperado fue el clasificador nuevo con un moderador: marca el doble, la cola llega a 9.026 y las "
           "remociones llegan casi dos días tarde, cuando la cascada ya terminó. Por eso el clasificador 95/90 sólo se probó "
           "con 2 moderadores. Abajo, los controles que corren solos y frenan la corrida si algo no cierra.", fuente="Parte B: una semana por escenario, con dos días de calentamiento y la misma semilla.")
tabla(sl, 0.6, 1.5, 12.13, [
    ["Escenario", "Nocivas servidas en la semana (millones)", "Latencia mediana (min)", "Cola máxima (ítems)", "Publicaciones vivas, máximo"],
    ["Hoy, 1 moderador", "218,1", "114", "306", "271"],
    ["2 moderadores", "212,2", "91", "16", "261"],
    ["Volumen +50 %, 1 moderador", "360,1", "2.506", "11.020", "427"],
    ["Volumen +50 %, 2 moderadores", "320,4", "91", "36", "378"],
    ["Volumen ×2, 4 moderadores", "421,5", "90", "21", "513"],
    ["Fricción, umbral 5 y reducción 0,3", "171,3", "92", "39", "228"],
    ["Degradación", "175,9", "93", "134", "229"],
    ["Clasificador 0,85 / 0,75 con 1 moderador", "241,0", "2.639", "9.026", "293"],
], [3.6, 2.6, 1.9, 1.9, 2.1], size=14, alto_fila=0.44, resaltar=(8,), alto_enc=0.55)
rect(sl, 0.6, 5.72, 12.13, 0.82, TINTE)
caja(sl, 0.8, 5.75, 11.75, 0.76, [
    [("Controles automáticos, que frenan la corrida si algo no cierra: ", {"bold": True}),
     ("ninguna latencia por debajo del piso de 90 min · ley de Little en la cola, L = 0,352 contra λ·W = 0,343 · "
      "ocupación de 0,443 contra λ·E[servicio]/c = 0,448 (2 moderadores, una semana).", {"color": GRIS})],
], size=13, anchor=MSO_ANCHOR.MIDDLE)

# S4. Validación: la escala contra la latencia observada (era A2 del anexo)
sl = diapo("Validación: con la escala 57,3, la latencia de hoy reproduce los 139 minutos observados",
           "Presenta: Ian (unos 60 segundos). La muestra de la cátedra es un recorte de unas 28 publicaciones por día, así que el "
           "volumen se escaló hasta que la cola de hoy reprodujera la latencia observada: 139 minutos es el dato de validación, "
           "no un input. Calibramos con 40 réplicas en cinco escalas. Con 57,3 la mediana de los meses es 146, con IC de 138 a 153 que contiene 139, y el p90 da 347 contra 353. "
           "Las escalas bajas son estables pero subestiman la cola. Ninguna reproduce a la vez el nivel y la estabilidad: el "
           "modelo tiene una cola FIFO sin ningún mecanismo de descompresión, y la operación real seguramente lo tiene "
           "(horas extra, triage). Los meses desbordados inflan el ahorro contra hoy un 2 % y no cambian la comparación entre "
           "finalistas, que tienen dos moderadores y no forman cola.",
           fuente="Hoy (1 moderador), 40 réplicas por escala; franja gris: latencia mediana de cada bloque de 30 días de la muestra.")
imagen(sl, fig("figuras-final/f1_calibracion_escala.png"), 0.6, 1.45, w=7.9, h=5.1)
caja(sl, 8.8, 1.6, 3.93, 4.9, [
    [("57,3", {"bold": True, "size": 26, "color": AZUL})],
    [("mediana de los meses: 146 min, IC del 95 % de 138 a 153 (observada: 139)", {"color": GRIS})],
    [("p90: 347 min contra 353 observados", {"color": GRIS})],
    [("Limitación declarada", {"bold": True})],
    [("12 % de los meses pasa de 175 min; en los datos ningún bloque de 30 días pasa de 142. Infla el ahorro contra hoy en un 2 % y no cambia la comparación entre finalistas (21,1 contra 21,3 miles de USD).", {"color": GRIS})],
], size=14, espacio=6)

# S5. N y longitud de corrida (era A10 del anexo)
sl = diapo("N y longitud de corrida: 73 meses por alternativa, con un error admitido de medio sueldo de moderador",
           "Presenta: Justo (unos 50 segundos). Cada réplica es un mes, después de dos días de calentamiento que se "
           "descartan porque la corrida arranca vacía. N se calculó con la diferencia apareada de costo entre finalistas de la ronda 1, y se tomó el par más exigente. "
           "Las diferencias contra hoy no se usaron: con un moderador la cola se desborda en algunos meses y habría pedido "
           "unas 400 réplicas, y contra hoy las diferencias son de cientos de miles, mucho más que el error admitido.",
           fuente="Informe del TP3C, tabla 2: 30 réplicas de la ronda 1.")
tabla(sl, 0.6, 1.6, 7.2, [
    ["", "Valor"],
    ["Par más exigente", "degradación 0,3 contra clasificador 95/90 con 2 moderadores"],
    ["Desvío de la diferencia de costo, s", "32.947 USD por mes"],
    ["t de Student, 29 grados de libertad", "2,045"],
    ["Error admitido, ε", "7.920 USD por mes"],
    ["N", "73 meses por combinación"],
], [3.2, 4.0], size=14, alto_fila=0.62, resaltar=(5,))
rect(sl, 8.2, 1.6, 4.53, 2.0, NAVY)
caja(sl, 8.4, 1.7, 4.13, 1.8, [[("N ≥ (s · t₀,₀₂₅; ₂₉ / ε)²", {"color": BLANCO, "size": 22, "bold": True})],
                                [("= (32.947 × 2,045 / 7.920)² ≈ 73", {"color": BLANCO, "size": 18})]],
     anchor=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.CENTER)
caja(sl, 8.2, 3.85, 4.53, 2.65, [
    [("Longitud de corrida", {"bold": True, "size": 15})],
    [("Un mes de la plataforma por réplica. La corrida arranca un lunes, vacía, y descarta dos días de calentamiento.", {"color": GRIS})],
    [("Semillas comunes", {"bold": True, "size": 15})],
    [("Las semillas 100 a 172 son las mismas en todas las alternativas: cada diferencia se mide réplica a réplica.", {"color": GRIS})],
], size=14, espacio=4)

# S6. Vistas del simulador: demo -------------------------------------------------------------------------------
sl = diapo("Demo: un mes de hoy contra la recomendada, con las mismas publicaciones",
           "Presenta: Gonzalo, con la compu ya abierta en parte-c/ (unos 3 minutos; cada corrida tarda menos de un minuto). "
           "Antes de correr, decir qué pregunta de la Dirección contesta cada una: la base, cuánto saca la recomendada; "
           "--volumen 1.1, qué pasa si la plataforma crece; --revision 40, qué cambia si la moderación se vuelve más lenta. "
           "Comando: ../.venv/bin/python demo_defensa.py. Qué decir: las dos corridas ven exactamente las mismas "
           "publicaciones, así que la diferencia es sólo la decisión. Mirar la cola naranja: se arma el fin de semana y "
           "tarda días en bajar. La azul no pasa de unas decenas de ítems. Si el tribunal pide cambiar un supuesto: "
           "--volumen 1.1 (hoy colapsa, latencia de un día y medio), --revision 40 (ahí conviene la fricción), --remocion 0.5, "
           "o --d 0.3 para la intensidad. Aclarar que es una sola réplica: los números de la decisión son los de 73.",
           fuente="Una réplica (semilla 100), corrida con parte-c/demo_defensa.py. Muestra el comportamiento, no decide: la decisión usa 73 réplicas.")
imagen(sl, fig("resultados/demo/demo_base_s100.png"), 0.6, 1.45, w=7.6, h=3.0)
tabla(sl, 0.6, 4.6, 7.6, [
    ["Semilla 100, un mes", "Hoy", "Recomendada"],
    ["Impresiones nocivas (millones)", "982,9", "733,5"],
    ["Latencia mediana (min)", "204,8", "91,1"],
    ["Cola máxima en una hora (ítems)", "963", "43"],
], [3.6, 2.0, 2.0], size=14, alto_fila=0.46)
caja(sl, 8.5, 1.5, 4.23, 3.4, [
    [("Qué mirar", {"bold": True, "size": 16})],
    [("1. ", {"bold": True}), ("Las dos corridas ven las mismas publicaciones: la diferencia es sólo la decisión.", {"color": GRIS})],
    [("2. ", {"bold": True}), ("La cola de hoy se arma el fin de semana y tarda días en vaciarse; con dos moderadores no pasa de 43 ítems.", {"color": GRIS})],
    [("3. ", {"bold": True}), ("Cualquier supuesto se cambia en vivo, sin tocar el código.", {"color": GRIS})],
], size=14, espacio=6)
rect(sl, 8.5, 5.0, 4.23, 1.45, NAVY)
caja(sl, 8.65, 5.08, 3.95, 1.3, [[("python demo_defensa.py", {"color": BLANCO, "font": "Courier New", "size": 14})],
                                  [("--volumen 1.1  --revision 40", {"color": BLANCO, "font": "Courier New", "size": 14})],
                                  [("--remocion 0.5  --d 0.3", {"color": BLANCO, "font": "Courier New", "size": 14})]],
     anchor=MSO_ANCHOR.MIDDLE, espacio=2)

# S7. Dificultades (era A11 del anexo)
sl = diapo("Dificultades: lo que obligó a cambiar el modelo o el experimento, y cómo se resolvió",
           "Presenta: Justo (unos 50 segundos). Cierra la defensa del simulador. La plantilla de la cátedra anticipa esta pregunta. Contarlas como decisiones, no como historia.",
           fuente="Informe del TP3C, tabla 3, y corrección 9 del tutor.")
tabla(sl, 0.6, 1.5, 12.13, [
    ["Problema", "Solución"],
    ["Con el menor costo como único criterio, lo más barato frenaba casi todos los reenvíos y perdía el 78 % de las legítimas", "menor costo con un tope del 15 % de legítimas perdidas"],
    ["Medidos con todas las publicaciones, los hijos por tipo de cuenta contaban dos veces el efecto de las campañas; al corregirlo, la latencia simulada dejó de coincidir con la observada", "se midieron sólo con las orgánicas y se recalibró la escala de 53 a 57,3"],
    ["La escala está cerca de la saturación de un moderador: con 60, la cola crece sin límite", "se probaron escalas vecinas con 40 réplicas y se declara como limitación"],
    ["Una publicación aprobada vuelve a la cola en la generación siguiente, y parecía un error", "cada vuelta es una generación nueva y está acotada; un control frena la corrida si se pasa"],
    ["Un mes simulado tarda 40 s: con el N de la segunda entrega, 238 réplicas, cada alternativa llevaba unas dos horas y media", "dos rondas, procesos en paralelo y corridas que retoman donde quedaron"],
    ["El código usaba un modo de paralelismo que no existe en Windows", "un parámetro de procesos; con 1 corre en serie"],
], [6.6, 5.53], size=14, alto_fila=0.64, centrar_desde=9, alto_enc=0.45)

# Anexo ---------------------------------------------------------------------------------------------------------
sl = p.slides.add_slide(LAY["Section Header"])
numero[0] += 1
t = sl.shapes.title
t.left, t.top, t.width, t.height = Inches(0.6), Inches(2.3), Inches(12.1), Inches(1.3)
t.text_frame.paragraphs[0].alignment = PP_ALIGN.LEFT
run(t.text_frame.paragraphs[0], "Anexo: para las preguntas", size=40, bold=True)
body = sl.placeholders[1]
body.left, body.top, body.width, body.height = Inches(0.6), Inches(3.7), Inches(12.1), Inches(2.4)
bt = body.text_frame
bt.word_wrap = True
items = ["Por qué las palancas no se suman", "A priori contra simulación", "Degradación contra fricción",
         "Sensibilidad completa", "Cascadas grandes", "Efectos del diseño factorial", "Precio de la impresión nociva"]
run(bt.paragraphs[0], " · ".join(items), size=18, color=GRIS)
sl.notes_slide.notes_text_frame.text = "No se presenta. Son slides preparadas para responder preguntas del tribunal."

# A3. Interacción
sl = diapo("Las palancas no se suman: atacan las mismas impresiones nocivas, y lo que cuestan no baja",
           "Si preguntan por qué la degradación sola ahorra 312 y en la combinación 79. El costo de la palanca es el mismo, "
           "354,5 miles en días de degradación y unos 185 en legítimas, esté sola o acompañada. Lo que baja es cuántas nocivas "
           "evita, porque el clasificador ya sacó muchas cascadas antes. Por eso las intensidades se eligen dentro de la "
           "combinación y no en la ronda 1.",
           fuente="73 réplicas apareadas de la ronda 2; diferencia contra la misma alternativa sin la palanca, en miles de USD por mes (nocivas en millones).", anexo=True)
tabla(sl, 0.6, 1.5, 12.13, [
    ["Palanca", "Dónde", "Nocivas evitadas (millones)", "Valor de lo evitado", "Legítimas perdidas", "Días de degradación", "Ahorro neto"],
    ["Degradación 0,3", "sola, contra hoy", "143,5", "849,7", "188,8", "354,5", "312,2 ± 15,0"],
    ["Degradación 0,3", "sobre 2 moderadores + clasificador", "103,8", "614,8", "183,8", "354,5", "79,2 ± 6,1"],
    ["Fricción, umbral 20 y reducción 0,3", "sola, contra hoy", "82,9", "490,5", "164,4", "0", "331,0 ± 14,0"],
    ["Fricción, umbral 20 y reducción 0,3", "sobre 2 moderadores + clasificador", "38,1", "225,5", "169,4", "0", "57,9 ± 4,0"],
], [2.5, 2.4, 1.6, 1.45, 1.45, 1.4, 1.5], size=14, alto_fila=0.62, alto_enc=0.75)
caja(sl, 0.6, 5.0, 12.13, 1.4, [[("Por qué: ", {"bold": True}),
                                   ("los hijos de cada generación se multiplican por lo que no se removió, por el alcance que deja la degradación y por la "
                                    "reducción de la fricción, así que cada palanca actúa sobre lo que dejaron las otras. El clasificador 95/90 casi no baja "
                                    "contenido legítimo, así que las legítimas que pierden la fricción y la degradación son las mismas que solas.", {"color": GRIS})]],
     size=15)

# A4. A priori contra simulación
sl = diapo("A priori contra simulación: la moderación se comportó como se esperaba; la tensión de la fricción apareció",
           "Para la pregunta de la corrección 3. Lo único que salió distinto en número es la latencia con un moderador y cuánto "
           "evita el segundo: la fila M/M/1 suponía volumen constante, y el simulador tiene la carga que sube a la tarde y "
           "la moderación en cada generación.", fuente="Predicciones de la sección «Evaluación a priori» de la parte A; resultados de la ronda 2 (73 réplicas).", anexo=True)
tabla(sl, 0.6, 1.5, 12.13, [
    ["Lo que se esperaba en la parte A", "Lo que dio la simulación"],
    ["Con un moderador, latencia media de 161 min (M/M/1 al 99,5 %)", "194 min de media y 144 de mediana de las réplicas, con el moderador al 92,6 %"],
    ["Con el segundo moderador la latencia queda en el piso de 90 min; el tercero no cambia nada", "90,5 min con 2 y 90,4 con 3; el tercero cuesta un sueldo más y da lo mismo"],
    ["El segundo moderador evita del orden del 2 % de las nocivas", "evita el 3,5 % (de 983,6 a 948,9 millones); el costo total baja 174 miles de USD"],
    ["El 26 % de las nocivas es de la publicación original: ninguna moderación lo resuelve", "2 moderadores + clasificador bajan las nocivas sólo un 11,6 %"],
    ["La fricción rinde sobre las campañas (R ≈ 0,977) pero frena también a las legítimas grandes", "con umbral 5 baja las nocivas entre 22 % y 33 %, pero pierde entre 29 % y 40 % de las legítimas"],
    ["Los BROADCASTER generan el 69 % de las nocivas", "la degradación 0,3 sola evita el 14,6 % de las nocivas; la fricción, el 8,4 %"],
], [6.0, 6.13], size=14, alto_fila=0.66, centrar_desde=9, alto_enc=0.45)

# A5. Degradación contra fricción
sl = diapo("Por qué degradación y no fricción: cada punto del tope rinde casi el doble",
           "Si preguntan por qué no la fricción, que en la entrega estaba a 21 miles. Con el tope como restricción, lo que "
           "decide es cuánto ahorra cada palanca por punto de legítimas que gasta. La degradación se cobra igual con cualquier "
           "intensidad, así que subirla sólo agrega legítimas perdidas. Y la degradación le quita menos alcance a las cuentas "
           "grandes, aunque reparte más pérdida entre las demás.",
           fuente="Barrido de intensidades sobre 2 moderadores + clasificador (30 réplicas por intensidad); por tipo de cuenta, 16 réplicas con las mismas semillas.", anexo=True)
tarjeta(sl, 0.6, 1.6, 3.9, 2.2, "36 a 40", "miles de USD por mes que ahorra la degradación por cada punto de legítimas perdidas", color=AZUL, size_grande=34)
tarjeta(sl, 4.75, 1.6, 3.9, 2.2, "22 a 23", "miles de USD por mes que ahorra la fricción por cada punto", color=NARANJA, size_grande=34)
tarjeta(sl, 8.9, 1.6, 3.83, 2.2, "117,5 ± 8,7", "miles de USD por mes más barata la degradación 0,40 que la fricción, con Bonferroni", color=AZUL, size_grande=30)
tabla(sl, 0.6, 4.1, 12.13, [
    ["Legítimas perdidas por tipo de cuenta que publica", "Con degradación", "Con fricción"],
    ["Cuentas grandes (BROADCASTER y CREATOR)", "12,7 % ± 0,2", "14,3 % ± 0,2"],
    ["Las demás cuentas", "15,5 % ± 0,4", "4,3 % ± 0,2"],
], [6.0, 3.0, 3.13], size=14, alto_fila=0.55)
caja(sl, 0.6, 5.85, 12.13, 0.7, [[("La fricción frena las cascadas que pasan los 20 reenvíos, que arrancan sobre todo en cuentas grandes; la degradación actúa sólo sobre lo que el detector marca como campaña.", {"color": GRIS})]], size=14)

# A6. Sensibilidad completa
sl = diapo("Sensibilidad completa: diferencias apareadas de costo en cada condición",
           "La tabla de la corrección 5. Diferencias apareadas, en miles de USD por mes, IC del 95 % sin corrección. "
           "Positivo quiere decir que la primera cuesta más.",
           fuente="73 réplicas por condición y alternativa, mismas semillas. Legítimas perdidas de la degradación 0,40, contra hoy en la misma condición.", anexo=True)
tabla(sl, 0.6, 1.45, 12.13, [
    ["Condición", "Fricción − degradación 0,3", "Degradación 0,3 − 0,40", "Legítimas perdidas con 0,40", "Más barata dentro del tope"],
    ["Base", "21,3 ± 6,3", "96,3 ± 1,7", "14,3 %", "degradación 0,40"],
    ["Volumen bajo (×0,9)", "17,1 ± 5,8", "86,2 ± 1,6", "13,5 %", "degradación 0,40"],
    ["Remoción ×1,5", "22,6 ± 5,8", "90,9 ± 1,7", "13,4 %", "degradación 0,40"],
    ["Revisión de 10 s", "19,6 ± 6,1", "94,8 ± 1,7", "13,2 %", "degradación 0,40"],
    ["Demora entre generaciones en mezcla", "25,2 ± 6,2", "97,1 ± 1,7", "14,6 %", "degradación 0,40"],
    ["Volumen alto (×1,1)", "26,3 ± 6,8", "108,7 ± 1,9", "16,2 %, fuera", "degradación 0,3"],
    ["Campañas más fuertes (R medio 0,99)", "37,4 ± 6,6", "99,4 ± 2,1", "16,2 %, fuera", "degradación 0,3"],
    ["Remoción ×0,5", "7,2 ± 7,4", "105,2 ± 1,8", "15,2 %, fuera", "degradación 0,3 o fricción (empatan)"],
    ["Revisión de 40 s", "−114,6 ± 8,4", "115,8 ± 1,9", "15,8 %, fuera", "fricción"],
], [3.4, 2.15, 2.15, 2.0, 2.43], size=14, alto_fila=0.5, alto_enc=0.6)

# A7. Cascadas grandes
sl = diapo("El modelo genera menos cascadas grandes que la realidad, pero eso no da vuelta la elección",
           "Corrección 8. El simulador pone el 27 % de la propagación después del reenvío 20 y los datos, el 50 %. Eso "
           "subestima la fricción, pero de los dos lados: la cola grande tiene la misma proporción de nocivo que el total, así "
           "que la fricción evitaría más nocivas y también perdería más legítimas, en la misma proporción. Lo que decide con "
           "el tope es el ahorro por punto, y eso no cambia. Supuesto no verificado con una corrida: que la subestimación "
           "afecta por igual a nocivas y legítimas.",
           fuente="Datos: 4.986 cascadas sin las cortadas en 500. Simulado: hoy, 30 réplicas.", anexo=True)
tabla(sl, 0.6, 1.5, 12.13, [
    ["", "Datos", "Simulado"],
    ["Tamaño de cascada, percentil 99", "151 eventos", "64 eventos"],
    ["Propagación después del reenvío 20 de su cascada", "50,1 %", "27,3 %"],
    ["Proporción de nocivas después del reenvío 20", "38,8 % (40,1 % en todos los eventos)", "el tema no cambia la propagación en el modelo"],
], [5.0, 3.6, 3.53], size=14, alto_fila=0.6)
caja(sl, 0.6, 4.2, 12.13, 2.2, [
    [("Con un factor k de subestimación igual para nocivas y legítimas: ", {"bold": True}),
     ("la fricción empataría a la degradación 0,3 con k = 1,37 pero ya pasaría el tope con k = 1,34; contra la degradación 0,40 haría falta k = 3,0. El k medido es 1,83.", {"color": GRIS})],
    [("Y la degradación también actúa sobre las cascadas grandes, ", {"bold": True}),
     ("porque recorta el alcance de BROADCASTER y CREATOR, que originan las más grandes: si la cola está subestimada, la degradación también rinde más.", {"color": GRIS})],
], size=15, espacio=10)

# A8. Factorial
sl = diapo("Diseño factorial: el clasificador es la palanca de mayor efecto, y todas las interacciones achican el ahorro",
           "Corrección 10. Como el clasificador nuevo no se probó con un moderador, se usaron dos diseños 2³ completos. Este es "
           "el de 2 moderadores. Una interacción positiva en el costo quiere decir que el ahorro de una palanca se achica cuando "
           "la otra está prendida. Con el clasificador puesto, la fricción ahorra 50 miles por mes en promedio en lugar de 167.",
           fuente="Diseño 2³ con 2 moderadores (fricción, degradación y clasificador), 73 réplicas apareadas de la ronda 2; IC del 95 %.", anexo=True)
tabla(sl, 0.6, 1.5, 12.13, [
    ["Efecto", "Costo (miles de USD por mes)", "Nocivas (millones por mes)", "Legítimas perdidas (puntos)"],
    ["Clasificador 95/90", "−417,7 ± 4,6", "−64,9 ± 0,8", "−2,1"],
    ["Fricción", "−108,7 ± 3,9", "−42,0 ± 0,6", "10,5"],
    ["Degradación", "−108,0 ± 5,9", "−105,0 ± 1,0", "12,0"],
    ["Fricción × clasificador", "58,5 ± 1,6", "8,3 ± 0,3", "0,6"],
    ["Degradación × clasificador", "36,6 ± 0,9", "5,5 ± 0,2", "0,2"],
    ["Fricción × degradación", "12,8 ± 0,9", "5,0 ± 0,2", "−1,3"],
    ["Las tres", "−5,1 ± 0,5", "−0,7 ± 0,1", "−0,1"],
], [3.4, 2.9, 2.9, 2.93], size=14, alto_fila=0.52, alto_enc=0.6)
caja(sl, 0.6, 5.85, 12.13, 0.7, [[("La fricción y la degradación bajan el costo lo mismo, unos 108 miles cada una, pero la degradación evita más del doble de nocivas.", {"color": GRIS})]], size=15)

# A9. Precio de la impresión nociva
sl = diapo("El precio de la impresión nociva cambia la recomendación sólo en el extremo más barato del rango",
           "La consigna pide escenarios conservador, intermedio y pesimista: los usamos para el precio de la impresión nociva, "
           "el supuesto más incierto del archivo de costos (de 0,0011 a 0,098 USD). Estos números son los de la entrega, con "
           "la degradación 0,3; el costo se recalcula sin volver a simular. 2 moderadores + clasificador le gana a hoy con "
           "cualquier precio, aun cero.", fuente="Informe del TP3C, tablas 8 y 9, con la degradación 0,3 de la entrega.", anexo=True)
tabla(sl, 0.6, 1.5, 12.13, [
    ["Escenario", "Impresión nociva (USD)", "Más barata dentro del tope (miles de USD por mes)", "Segunda"],
    ["Conservador", "0,0011", "2 moderadores + clasificador: 1.002", "+ fricción: 1.127"],
    ["Intermedio (base)", "0,0059", "2 moderadores + clasificador + degradación: 5.114", "+ fricción: 5.135"],
    ["Pesimista", "0,098", "2 moderadores + clasificador + degradación: 75.615", "+ fricción: 81.692"],
], [2.3, 2.0, 4.8, 3.03], size=14, alto_fila=0.6)
tabla(sl, 0.6, 4.2, 12.13, [
    ["Alternativa", "Precio de la impresión nociva desde el cual le gana a hoy (USD)"],
    ["2 moderadores + clasificador", "cualquiera, aun cero"],
    ["2 moderadores + clasificador + fricción", "0,00099"],
    ["2 moderadores + clasificador + degradación", "0,00238"],
], [5.0, 7.13], size=14, alto_fila=0.5)

p.save(SALIDA)
print(SALIDA, numero[0], "diapositivas")
