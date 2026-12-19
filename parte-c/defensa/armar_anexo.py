"""Arma el anexo de la defensa (A1 a A7), para importarlo en la presentación de Google Slides «Presentacion Final IO2».

Uso, desde parte-c/:
    uv run --no-project --with python-pptx --with pillow --with pandas --with matplotlib python defensa/armar_anexo.py
Sale defensa/26C2-G05-Anexo-RedBaires.pptx, con el mismo tema y estilo que las 12 diapositivas de armar_ejecutiva.py.
En Google Slides: Archivo → Importar diapositivas → subir el .pptx → elegir las siete → «Mantener el tema original».
Lo que explica desde cero va a las notas del orador; la diapositiva es evidencia (KAN-1225).
"""
import os
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.oxml.ns import qn

AQUI = os.path.dirname(os.path.abspath(__file__))
PC = os.path.dirname(AQUI)
RAIZ = os.path.dirname(PC)
TM = os.path.expanduser("~/code/taskmaster/facultad/11.87-investigacion-operaciones-ii")
SALIDA = os.path.join(AQUI, "26C2-G05-Anexo-RedBaires.pptx")
FIG = os.path.join(AQUI, "figuras")
FFIN = os.path.join(RAIZ, "final", "figuras")


def c(h):
    return RGBColor.from_string(h)


NOCHE, CORAL, TEAL, VIOLETA, AMBAR = c("1B1F4B"), c("E5484D"), c("0B8F82"), c("5B4FD6"), c("FFB224")
CORAL_T, TEAL_T, VIOLETA_T, AMBAR_T = c("FDE8E8"), c("DDF3F0"), c("E9E6FC"), c("FFF1D0")
BLANCO, TINTA, GRIS, NIEBLA = c("FFFFFF"), c("1B1F4B"), c("4A5170"), c("C9CDDD")
IZQ, CEN = PP_ALIGN.LEFT, PP_ALIGN.CENTER
MEDIO, ARRIBA = MSO_ANCHOR.MIDDLE, MSO_ANCHOR.TOP

p = Presentation(os.path.join(TM, "Template-Estructura Defensa Simulacion.pptx"))
for sid in list(p.slides._sldIdLst):
    p.part.drop_rel(sid.rId)
    p.slides._sldIdLst.remove(sid)
LAY = {l.name: l for l in p.slide_layouts}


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


def forma(sl, x, y, w, h, relleno, tipo=MSO_SHAPE.ROUNDED_RECTANGLE, radio=0.08):
    s = sl.shapes.add_shape(tipo, Inches(x), Inches(y), Inches(w), Inches(h))
    s.fill.solid()
    s.fill.fore_color.rgb = relleno
    s.line.fill.background()
    s.shadow.inherit = False
    if tipo == MSO_SHAPE.ROUNDED_RECTANGLE:
        s.adjustments[0] = min(0.5, radio / min(w, h))
    return s


def flecha(sl, x1, y1, x2, y2, color, ancho=2.5):
    l = sl.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    l.line.color.rgb, l.line.width = color, Pt(ancho)
    ln = l.line._get_or_add_ln()
    ln.append(ln.makeelement(qn("a:tailEnd"), {"type": "triangle", "w": "med", "len": "med"}))


def diapo(n, titulo, color, fuente, notas):
    sl = p.slides.add_slide(LAY["Title Only"])
    forma(sl, 0, 0, 13.333, 1.25, color, MSO_SHAPE.RECTANGLE)
    t = sl.shapes.title
    sl.shapes._spTree.remove(t._element)
    sl.shapes._spTree.append(t._element)
    t.left, t.top, t.width, t.height = Inches(0.6), Inches(0.1), Inches(11.3), Inches(1.05)
    tf = t.text_frame
    tf.word_wrap, tf.vertical_anchor = True, MEDIO
    tf.paragraphs[0].alignment = IZQ
    r = tf.paragraphs[0].add_run()
    r.text = titulo.replace(" %", "\u00a0%")
    r.font.size, r.font.bold, r.font.name, r.font.color.rgb = Pt(28), True, "Calibri", BLANCO
    forma(sl, 12.1, 0.33, 0.8, 0.6, BLANCO, radio=0.3)
    texto(sl, 12.05, 0.33, 0.9, 0.6, [[(n, {"bold": True, "color": color, "size": 18})]], ancla=MEDIO, alin=CEN, espacio=0)
    if fuente:
        texto(sl, 0.6, 6.93, 12.13, 0.4, [fuente], size=14, color=GRIS, ancla=MEDIO, espacio=0)
    sl.notes_slide.notes_text_frame.text = notas
    return sl


def ficha(sl, x, y, w, h, grande, chico, color, fondo, size=30, chico_size=16):
    forma(sl, x, y, w, h, fondo)
    forma(sl, x, y, 0.12, h, color, MSO_SHAPE.RECTANGLE)
    texto(sl, x + 0.3, y + 0.06, w - 0.45, h - 0.12,
          [[(grande, {"size": size, "bold": True, "color": color})], [(chico, {"size": chico_size})]], ancla=MEDIO, espacio=1)


def imagen(sl, ruta, x, y, w=None, h=None):
    """Pone la figura dentro de la caja (x, y, w, h) sin deformarla, centrada."""
    from PIL import Image
    iw, ih = Image.open(ruta).size
    escala = min(w / iw, h / ih)
    ww, hh = iw * escala, ih * escala
    sl.shapes.add_picture(ruta, Inches(x + (w - ww) / 2), Inches(y + (h - hh) / 2), width=Inches(ww))


def tabla(sl, x, y, w, filas, anchos, alto=0.42, size=14, cab=NOCHE):
    t = sl.shapes.add_table(len(filas), len(filas[0]), Inches(x), Inches(y), Inches(w), Inches(alto * len(filas))).table
    for j, a in enumerate(anchos):
        t.columns[j].width = Inches(a)
    for i, fila in enumerate(filas):
        for j, val in enumerate(fila):
            celda = t.cell(i, j)
            celda.fill.solid()
            celda.fill.fore_color.rgb = cab if i == 0 else (BLANCO if i % 2 else c("F3F4F9"))
            celda.margin_left = celda.margin_right = Inches(0.08)
            celda.margin_top = celda.margin_bottom = Inches(0.03)
            celda.vertical_anchor = MEDIO
            tf = celda.text_frame
            tf.word_wrap = True
            tf.paragraphs[0].text = ""
            r = tf.paragraphs[0].add_run()
            r.text = str(val).replace(" %", "\u00a0%")
            r.font.name, r.font.size = "Calibri", Pt(size)
            r.font.bold = i == 0 or j == 0
            r.font.color.rgb = BLANCO if i == 0 else TINTA
    return t


# A1. Qué es simular --------------------------------------------------------------------------------------------
sl = diapo("A1", "Simular es recrear un mes muchas veces, saltando de evento en evento", NOCHE,
           "Simulación de eventos discretos (Banks et al., 2013). Los eventos del simulador están en A4.",
           "Para quien no vio nunca una simulación.\n\n"
           "Un evento es algo que pasa en un instante y cambia el estado: alguien publica, un caso llega a la bandeja del "
           "moderador, termina una revisión. Entre un evento y el siguiente no pasa nada que importe, así que el reloj no "
           "avanza minuto a minuto: salta directo al próximo evento agendado.\n\n"
           "La cola es lo que espera a un recurso ocupado: los casos marcados esperan a que se libere un moderador. Es lo "
           "que una fórmula no captura bien cuando la carga sube y baja durante el día.\n\n"
           "Como cada mes sale distinto por azar (cuántas publicaciones, cuáles se viralizan), un solo mes no alcanza para "
           "decidir. Por eso corrimos 73 meses por alternativa, todas con las mismas publicaciones, y comparamos promedios "
           "con su margen.")
pasos = [
    ("Evento", "Algo que pasa en un instante y cambia el estado", "Se publica · llega a la bandeja · termina la revisión", VIOLETA, VIOLETA_T),
    ("Reloj", "Salta de un evento al siguiente, no de minuto en minuto", "Un mes entero corre en segundos", TEAL, TEAL_T),
    ("Cola", "Lo que espera a un recurso ocupado", "Los casos marcados esperan a un moderador libre", CORAL, CORAL_T),
    ("Muchos meses", "Cada mes sale distinto por azar", "73 meses por alternativa, con las mismas publicaciones", c("9A6200"), AMBAR_T),
]
for i, (tit, que, ej, col, fon) in enumerate(pasos):
    x = 0.6 + i * 3.08
    forma(sl, x, 1.75, 2.85, 4.6, fon)
    forma(sl, x, 1.75, 2.85, 0.12, col, MSO_SHAPE.RECTANGLE)
    texto(sl, x + 0.2, 2.05, 2.5, 0.7, [[(tit, {"size": 26, "bold": True, "color": col})]])
    texto(sl, x + 0.2, 2.85, 2.5, 1.6, [[(que, {"size": 20, "bold": True})]])
    texto(sl, x + 0.2, 4.55, 2.5, 1.6, [[(ej, {"size": 17, "color": GRIS})]])
    if i < 3:
        flecha(sl, x + 2.88, 4.05, x + 3.05, 4.05, NIEBLA)

# A2. Modelo conceptual (IDEF0) ---------------------------------------------------------------------------------
sl = diapo("A2", "El modelo conceptual: el sistema entero y sus seis actividades", VIOLETA,
           "Figuras 6 y 7 del informe final. Diagrama IDEF0: entradas por la izquierda, controles arriba, mecanismos abajo.",
           "Responde «¿qué hay detrás de la diapositiva 10?».\n\n"
           "A la izquierda, el nivel A-0: todo RedBaires como una sola caja. Entran las publicaciones; lo que la controla son "
           "las reglas y las decisiones (cuántos moderadores, qué clasificador, cuánto degradar, la fricción); lo hacen "
           "funcionar los moderadores y el clasificador; salen las impresiones nocivas y legítimas y los costos.\n\n"
           "A la derecha, el nivel A0: esa caja abierta en seis actividades, publicar, exponer, clasificar, reenviar, "
           "moderar y remover. En azul, la publicación que vuelve a exponerse en la generación siguiente; en rojo punteado, "
           "lo que la moderación remueve, la única vía por la que la moderación cambia la difusión.\n\n"
           "Si preguntan por el lazo azul: no es la misma publicación dando vueltas, es una generación nueva de reenvíos, "
           "hecha por otras cuentas. Por qué se corta está en A3.")
texto(sl, 0.6, 1.45, 4.3, 0.45, [[("A-0: el sistema completo", {"bold": True, "size": 18, "color": VIOLETA})]])
imagen(sl, f"{FFIN}/c1_idef0_a-0.png", 0.5, 1.95, w=4.5, h=4.8)
texto(sl, 5.25, 1.45, 7.5, 0.45, [[("A0: las seis actividades", {"bold": True, "size": 18, "color": VIOLETA})]])
imagen(sl, f"{FFIN}/c2_idef0_a0.png", 5.15, 1.95, w=7.7, h=4.9)

# A3. La vuelta de los reenvíos ---------------------------------------------------------------------------------
muestra = pd.read_csv(os.path.join(RAIZ, "datos", "muestra_cascadas_REDBAIRES.csv")).drop_duplicates("event_id")
tam = muestra.groupby("cascade_id").size()
d = muestra[~muestra.cascade_id.isin(tam[tam >= 500].index)]
hijos_g = d.groupby("cascade_depth").reshare_count_from_actor.agg(["mean", "size"])
delta = hijos_g["mean"] / hijos_g.loc[1, "mean"]
assert delta.iloc[-1] == 0 and delta.index[-1] == 15 and (delta.loc[1:] <= 1.0).all()
R_MEDIO = 0.815                                                  # Σ p_i R_i, informe final, sección del IDEF0
g = delta.loc[1:].index.to_numpy()
fig, ax = plt.subplots(figsize=(7.6, 4.5))
cols = ["#0B8F82" if n >= 30 else "#9AA0B8" for n in hijos_g.loc[1:, "size"]]
ax.bar(g, R_MEDIO * delta.loc[1:], color=cols, width=0.72)
ax.axhline(1, color="#E5484D", lw=2.2, ls="--")
ax.text(17.1, 1.03, "con 1 o más, la cadena no se apagaría", color="#E5484D", ha="right", va="bottom", fontsize=12)
ax.annotate("δ = 0:\nno hay más\nreenvíos", (15, 0.01), (15.45, 0.25), fontsize=12, color="#1B1F4B",
            arrowprops=dict(arrowstyle="->", color="#1B1F4B"))
ax.set(xlabel="Generación (la publicación original es la 0)", ylabel="Hijos por reenvío, en promedio",
       xticks=range(1, 16), ylim=(0, 1.2), xlim=(0.4, 17.2))
ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"{v:.1f}".replace(".", ",")))
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
ax.grid(axis="y", color="#E3E6F0"); ax.set_axisbelow(True)
fig.savefig(f"{FIG}/a3_generaciones.png", dpi=200, bbox_inches="tight"); plt.close(fig)
print("A3: δ(g) =", delta.loc[1:].round(3).to_dict())

sl = diapo("A3", "La vuelta de los reenvíos siempre se corta: cada reenvío genera menos de uno", TEAL,
           "Figura A3. 0,815 · δ(g), con δ medido en la muestra de 5.000 cascadas; en gris, generaciones con menos de 30 reenvíos.",
           "Lo dice Gonzalo si preguntan por el lazo de A2 o si el simulador puede no terminar.\n\n"
           "«El diagrama tiene una flecha que vuelve, pero no es un loop infinito. Cada vuelta es una generación nueva de "
           "reenvíos, hecha por otras cuentas. En los datos, cada reenvío genera en promedio 0,815 reenvíos nuevos; las "
           "campañas coordinadas, 0,88. Como es menos de uno, cada generación es más chica que la anterior y la cadena se "
           "apaga sola. Además, cuanto más profunda la generación, menos se reenvía: es la caída de las barras. Y en la "
           "generación 15, la más profunda que hay en los datos, no se reenvía nada, así que son como mucho 16 vueltas. El "
           "simulador lo controla: si alguna corrida pasara de la 15, se frena.»\n\n"
           "Si preguntan cómo saben que el número está bien: con esos parámetros, la teoría predice cascadas de 11,9 "
           "eventos en promedio y en los datos son 11,8.\n\n"
           "Para quien no sabe qué es un proceso de ramificación: es lo mismo que el número R de una epidemia. Si cada "
           "contagiado contagia a menos de uno, el brote se apaga (Harris, 1963).\n\n"
           "Detalle: la generación 14 tiene sólo 3 reenvíos y por eso su barra es alta; está en gris.")
imagen(sl, f"{FIG}/a3_generaciones.png", 0.4, 1.45, w=7.9, h=5.4)
for i, (gr, ch, col, fon) in enumerate([
        ("0,815", "hijos por reenvío, en promedio; con campañas, 0,88", TEAL, TEAL_T),
        ("Generación 15", "la más profunda de los datos: ahí no se reenvía nada", CORAL, CORAL_T),
        ("11,9 contra 11,8", "eventos por cascada: lo que predice la teoría y lo que se observa", VIOLETA, VIOLETA_T)]):
    ficha(sl, 8.55, 1.55 + i * 1.75, 4.2, 1.55, gr, ch, col, fon, size=28)

# A4. Lógicas de los eventos ------------------------------------------------------------------------------------
sl = diapo("A4", "Cada evento cambia el estado y agenda el siguiente: ninguna lógica espera", VIOLETA,
           "Figura 8 del informe final. Lógica de los eventos del simulador.",
           "Lo dice Gonzalo si preguntan cómo está programado el simulador.\n\n"
           "«El simulador tiene cuatro eventos que se repiten: publicar, saltar de generación, que un caso llegue a la "
           "bandeja y que termine una revisión. Cada uno pasa en un instante: lee el estado, lo cambia y agenda los eventos "
           "que siguen. Por ejemplo, al saltar de generación se cuentan las impresiones, se sortean los hijos, y si hay "
           "reenvíos marcados se agenda su llegada a la bandeja 90 minutos después. Las demoras no son esperas: son eventos "
           "a futuro. Y no queda nada retenido: la publicación termina cuando no tiene más hijos y el caso, cuando termina "
           "su revisión.»\n\n"
           "Los dos eventos que no se repiten: el fin del calentamiento, a los 2 días, que pone en cero lo medido, y el fin "
           "de la corrida, a los 32 días, que calcula los indicadores y corre los controles.\n\n"
           "Si preguntan por AnyLogic: publicar es el Source; la demora entre generaciones y los 90 minutos, Delay; el "
           "clasificador, SelectOutput; la cola y los moderadores, Queue, Service y ResourcePool.")
imagen(sl, f"{FFIN}/g2_logicas.png", 0.4, 1.4, w=8.3, h=5.5)
for i, (gr, ch, col, fon) in enumerate([
        ("Instantánea", "cada lógica empieza y termina en el mismo momento", VIOLETA, VIOLETA_T),
        ("Agenda a futuro", "las demoras son eventos programados: 90 min, revisión, generación", TEAL, TEAL_T),
        ("Nada retenido", "la publicación termina sin hijos; el caso, al revisarse", CORAL, CORAL_T)]):
    ficha(sl, 8.95, 1.55 + i * 1.75, 3.8, 1.55, gr, ch, col, fon, size=26)

# A5. De dónde salen los números --------------------------------------------------------------------------------
sl = diapo("A5", "Cada número del simulador sale de los datos de RedBaires o es un supuesto declarado", TEAL,
           "Tabla 13 y anexo H del informe final. Muestra de la cátedra: 66.153 eventos de 5.000 cascadas en 180 días.",
           "Para quien pregunte «¿y eso de dónde lo sacaron?».\n\n"
           "Casi todo sale de la muestra de RedBaires. Las publicaciones llegan al azar, más a la tarde y un 17,8 % más los "
           "fines de semana (gráfico de abajo a la izquierda). Cuántos reenvíos genera cada uno depende del tipo de cuenta: "
           "un BROADCASTER genera 4,34 y una cuenta estándar 0,55. La demora entre un reenvío y el siguiente sigue una "
           "gamma, con media de 70 minutos. Entre que algo se marca y se modera hay un piso de 90 minutos.\n\n"
           "Dos cosas son supuestos nuestros, declarados: que revisar lleva 20 segundos por reenvío marcado y cuánto se "
           "remueve de lo revisado. Las dos están en la sensibilidad: con revisión de 40 segundos cambia la recomendación "
           "(diapositiva 9).\n\n"
           "La escala, 57,3, es lo único calibrado: la muestra es un recorte y se agrandó hasta que la demora de moderación "
           "simulada diera la real (A6).")
tabla(sl, 0.6, 1.5, 7.1, [
    ["Qué se sortea", "Cómo", "De dónde"],
    ["Llegada de publicaciones", "Exponencial por hora", "Muestra · KS D = 0,014"],
    ["Hijos de cada reenvío", "Poisson, según el tipo de cuenta", "Muestra · 11,9 contra 11,8"],
    ["Demora entre generaciones", "Gamma, media 70 min", "Muestra · KS D = 0,080"],
    ["Qué se marca", "Binomial, según toxicidad", "Muestra, por quintil"],
    ["Piso de moderación", "Fijo, 90 min", "Muestra"],
    ["Revisión", "Erlang, 20 s por reenvío", "Supuesto"],
    ["Qué se remueve", "Binomial, según toxicidad", "Supuesto"],
    ["Escala", "× 57,3", "Calibrada con la demora"],
], [2.45, 2.55, 2.1], alto=0.58, size=14)
texto(sl, 8.0, 1.45, 4.8, 0.4, [[("La muestra, de un vistazo", {"bold": True, "size": 18, "color": TEAL})]])
imagen(sl, f"{FFIN}/p1_tamanos_llegadas.png", 7.95, 1.9, w=4.9, h=2.4)
imagen(sl, f"{FFIN}/p2_generaciones_latencia.png", 7.95, 4.4, w=4.9, h=2.4)

# A6. Cómo se probó ---------------------------------------------------------------------------------------------
sl = diapo("A6", "Se probó contra la realidad antes de decidir, con 73 meses por alternativa", CORAL,
           "Figura 10 y figura 1 del informe final. Fuente: muestra de RedBaires y simulador.",
           "Para quien pregunte «¿por qué le creen?» con más detalle que la diapositiva 11.\n\n"
           "A la izquierda, el gráfico Q-Q de la demora entre generaciones: si la gamma fuera perfecta, los puntos caerían "
           "sobre la diagonal. Ajusta bien el cuerpo y se queda corta en la cola más extrema, el 0,1 % de los casos. La "
           "mezcla de dos canales ajusta mejor y no cambia la decisión: está en la sensibilidad.\n\n"
           "A la derecha, el camino de la experimentación: primero cada medida sola con 30 meses, después las finalistas "
           "combinadas con 73, después la sensibilidad.\n\n"
           "Por qué 73: es la cantidad de meses que hace falta para distinguir diferencias de 7.920 dólares por mes, medio "
           "sueldo de moderador, con la diferencia apareada más variable.\n\n"
           "La validación: la mitad de los casos se modera antes de 139 minutos en los datos y de 144 en el simulador.")
texto(sl, 0.6, 1.45, 4.4, 0.4, [[("Demora entre generaciones: datos contra gamma", {"bold": True, "size": 17, "color": CORAL})]])
imagen(sl, f"{FFIN}/g4_qq_demora.png", 0.6, 1.9, w=4.4, h=4.0)
texto(sl, 5.4, 1.45, 7.4, 0.4, [[("Cómo se experimentó", {"bold": True, "size": 17, "color": CORAL})]])
imagen(sl, f"{FFIN}/g1_guia_experimentacion.png", 5.3, 1.9, w=7.5, h=3.4)
for i, (gr, ch, col, fon) in enumerate([
        ("139 → 144 min", "mediana de moderación: real y simulada", TEAL, TEAL_T),
        ("N = 73", "meses por alternativa: separa 7.920 USD por mes", VIOLETA, VIOLETA_T)]):
    ficha(sl, 5.4 + i * 3.75, 5.5, 3.55, 1.3, gr, ch, col, fon, size=26, chico_size=15)
ficha(sl, 0.6, 6.0, 4.4, 0.8, "Gamma: D = 0,080", "ajusta el cuerpo, no la cola extrema", CORAL, CORAL_T, size=18, chico_size=14)

# A7. Etapas, tiempos y aportes ---------------------------------------------------------------------------------
sl = diapo("A7", "Cómo trabajamos: cinco etapas en catorce semanas", NOCHE,
           "Fechas de las entregas y del historial del repositorio del grupo.",
           "Contesta la pregunta de la plantilla de la cátedra: cuánto llevó cada etapa y qué hizo cada uno.\n\n"
           "Lo que más costó, contado como decisiones: fijar el tope del 15 % (sin él, lo más barato era frenar casi "
           "todo), no contar dos veces las campañas, calibrar la escala con el moderador cerca de la saturación, y el "
           "tiempo de corrida, que obligó a correr en paralelo.\n\n"
           "Hay que acordar entre los tres, antes del martes, qué se dice de cada uno.")
tabla(sl, 0.6, 1.5, 12.13, [
    ["Etapa", "Cuándo", "Qué salió", "Quién"],
    ["Datos y modelo conceptual", "15/9 – 2/10 · 2,5 semanas", "Limpieza de la muestra, entidad, variables de referencia, IDEF0", "Justo: datos e informe · Gonzalo: publicaciones bajadas como variable, revisión y entrega"],
    ["Simulador", "12/10 – 17/10 · 1 semana", "Simulador en Python con SimPy, verificación y stress test", "Justo: simulador · Ian: fórmula de Λ, tablas y portada · Gonzalo: seis escenarios de stress"],
    ["Experimentación", "2/11 – 13/11 · 2 semanas", "Dos rondas, 12 combinaciones con 73 meses, sensibilidad", "Los tres: decisiones del 9/11 · Justo: corridas y análisis · Ian: revisión final"],
    ["Correcciones e informe final", "23/11 – 9/12 · 2,5 semanas", "Las 11 correcciones del tutor, informe final y resumen ejecutivo", "Justo"],
    ["Defensa", "5/12 – 22/12 · 2,5 semanas", "Presentación, guion y demo", "Los tres · Gonzalo: demo · Ian: alternativas"],
], [2.35, 2.2, 3.6, 3.98], alto=0.85, size=14)

p.save(SALIDA)
print(SALIDA)
