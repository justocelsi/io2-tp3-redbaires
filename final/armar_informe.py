"""Arma el informe final del TP3 sobre la plantilla de Word de la cátedra · 9/12/2026.

informe-final.md → pandoc con la plantilla de referencia → retoques con python-docx. Después,
medir_informe.sh lo abre en Word, actualiza el índice, cuenta las páginas y exporta el PDF que se sube.
Correr desde final/: uv run --no-project --with pypandoc_binary --with python-docx python armar_informe.py

La recomendación está en el bloque «Recuadro» del principio de informe-final.md; la intensidad de la
degradación (0,40) aparece además en las tablas 3, 6, 7, 9 y 10 y en el anexo E.
"""
import re
from pathlib import Path

import docx
import docx.text.paragraph
import pypandoc
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt

AQUI = Path(__file__).parent
PLANTILLA = AQUI.parent / "parte-b" / "25C2-GXX-MC-TITULO.docx"   # de la cátedra, fuera del repo
SALIDA = AQUI / "26C2-G05-FINAL-RedBaires.docx"
EPIGRAFE = re.compile(r"^(Tabla|Figura) [A-H]?\d+\. ")

pypandoc.convert_file(str(AQUI / "informe-final.md"), "docx", format="markdown-implicit_figures",
                      outputfile=str(SALIDA),
                      extra_args=["--toc", "--toc-depth=3", "-M", "toc-title=Índice",
                                  f"--reference-doc={PLANTILLA}", f"--resource-path={AQUI}"])
d = docx.Document(SALIDA)

for s in d.sections:                       # encabezado de la plantilla: grupo y cuatrimestre
    for p in s.header.paragraphs:
        for r in p.runs:                   # la plantilla parte «Grupo xx» y «2025 c2» en varios runs
            r.text = {"xx": "05", "5": "6", " c": " C"}.get(r.text, r.text)


def bordes(elemento_pr, etiqueta, lados, sz="4", color="999999", espacio=None):
    b = OxmlElement(etiqueta)
    for lado in lados:
        e = OxmlElement(f"w:{lado}")
        e.set(qn("w:val"), "single")
        e.set(qn("w:sz"), sz)
        e.set(qn("w:color"), color)
        if espacio:
            e.set(qn("w:space"), espacio)
        b.append(e)
    elemento_pr.append(b)


for t in d.tables:
    bordes(t._tbl.tblPr, "w:tblBorders", ["top", "left", "bottom", "right", "insideH", "insideV"])
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, fila in enumerate(t.rows):
        for celda in fila.cells:
            for p in celda.paragraphs:
                p.paragraph_format.space_after = Pt(0)
                p.paragraph_format.space_before = Pt(0)
                for r in p.runs:
                    r.font.size = Pt(9)
                    if i == 0:
                        r.font.bold = True
    for fila in t.rows:                    # la tabla no se parte entre páginas
        trPr = fila._tr.get_or_add_trPr()
        trPr.append(OxmlElement("w:cantSplit"))
    for fila in t.rows[:-1]:
        for celda in fila.cells:
            for p in celda.paragraphs:
                p.paragraph_format.keep_with_next = True
    sig = t._tbl.getnext()                 # aire entre la tabla y el párrafo que sigue
    if sig is not None and sig.tag == qn("w:p"):
        docx.text.paragraph.Paragraph(sig, t._parent).paragraph_format.space_before = Pt(8)

for p in d.paragraphs:                     # la carátula, centrada: todo lo que va antes del primer título
    if p.style.name.startswith("Heading"):
        break
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(6)
    if p.style.name == "Title":
        p.paragraph_format.space_before = Pt(150)
    if p.style.name == "Subtitle":
        p.paragraph_format.space_after = Pt(60)

anexo_a = None
for p in d.paragraphs:
    estilo = p.style.name
    texto = p.text
    if p.alignment == WD_ALIGN_PARAGRAPH.CENTER and not p._p.xpath(".//w:drawing"):
        continue                           # la carátula ya quedó acomodada
    if estilo in ("Body Text", "First Paragraph", "Normal", "Compact"):
        p.paragraph_format.space_after = Pt(4)
        if p._p.xpath(".//w:drawing"):     # las figuras, centradas
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_after = Pt(8)
        elif EPIGRAFE.match(texto):         # epígrafe arriba de su tabla o figura, pegado a ella
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.keep_with_next = True
            p.paragraph_format.space_before = Pt(6)
            for r in p.runs:
                r.font.size = Pt(9)
        else:
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            for r in p.runs:
                r.font.size = Pt(11)
    elif estilo == "Recuadro":             # la recomendación, en un recuadro sombreado
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        pf = p.paragraph_format
        pf.space_after = Pt(0)
        pf.space_before = Pt(0)
        pf.left_indent = Pt(6)
        pf.right_indent = Pt(6)
        pPr = p._p.get_or_add_pPr()
        bordes(pPr, "w:pBdr", ["top", "left", "bottom", "right"], sz="8", color="2F5D8A", espacio="6")
        shd = OxmlElement("w:shd")
        shd.set(qn("w:val"), "clear")
        shd.set(qn("w:color"), "auto")
        shd.set(qn("w:fill"), "E8EEF5")
        pPr.append(shd)
        for r in p.runs:
            r.font.size = Pt(11)
    elif estilo.startswith("Heading 1") and texto.startswith("Anexo"):
        pPr = p._p.get_or_add_pPr()        # los anexos van con letra, sin el número de la plantilla
        numPr = OxmlElement("w:numPr")
        for tag, val in (("w:ilvl", "0"), ("w:numId", "0")):
            e = OxmlElement(tag)
            e.set(qn("w:val"), val)
            numPr.append(e)
        pPr.append(numPr)
        if texto.startswith("Anexo A"):
            p.paragraph_format.page_break_before = True
            anexo_a = p
    elif estilo.startswith("Heading 1") and texto == "Objetivo":
        p.paragraph_format.page_break_before = True   # el cuerpo empieza en una página nueva, después del índice

# el recuadro: un renglón de aire antes y después, dentro del borde
recuadro = [p for p in d.paragraphs if p.style.name == "Recuadro"]
if recuadro:
    recuadro[0].paragraph_format.space_before = Pt(8)
    recuadro[-1].paragraph_format.space_after = Pt(8)
    for p in recuadro[:-1]:
        p.paragraph_format.space_after = Pt(6)

# el índice y el título no llevan número ni entran al índice; el índice empieza en su propia página
for p in d.element.body.iter(qn("w:p")):          # el título del índice está dentro de un sdt
    estilo = p.find(f"{qn('w:pPr')}/{qn('w:pStyle')}")
    if estilo is not None and estilo.get(qn("w:val")) in ("TOCHeading", "Title", "Subtitle"):
        pPr = p.get_or_add_pPr()
        numPr = OxmlElement("w:numPr")
        for tag, val in (("w:ilvl", "0"), ("w:numId", "0")):
            e = OxmlElement(tag)
            e.set(qn("w:val"), val)
            numPr.append(e)
        pPr.append(numPr)
        lvl = OxmlElement("w:outlineLvl")
        lvl.set(qn("w:val"), "9")
        pPr.append(lvl)
        if estilo.get(qn("w:val")) == "TOCHeading":
            salto = OxmlElement("w:pageBreakBefore")
            pPr.insert(0, salto)

d.save(SALIDA)
print("escrito", SALIDA)
