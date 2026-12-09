"""Arma el resumen ejecutivo del final (una carilla) sobre la plantilla de Word de la cátedra · 9/12/2026.

resumen-ejecutivo.md → pandoc con la plantilla de referencia → retoques con python-docx. Después,
medir_resumen.sh lo abre en Word, cuenta las páginas y exporta el PDF que se sube.
Correr desde final/: uv run --no-project --with pypandoc_binary --with python-docx python armar_resumen.py
"""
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
SALIDA = AQUI / "26C2-G05-RE-RedBaires.docx"

pypandoc.convert_file(str(AQUI / "resumen-ejecutivo.md"), "docx", outputfile=str(SALIDA),
                      extra_args=[f"--reference-doc={PLANTILLA}"])
d = docx.Document(SALIDA)

for s in d.sections:                       # encabezado de la plantilla: grupo y cuatrimestre
    for p in s.header.paragraphs:
        for r in p.runs:
            r.text = {"xx": "05", "5": "6", " c": " C"}.get(r.text, r.text)

for t in d.tables:
    tblPr = t._tbl.tblPr
    b = OxmlElement("w:tblBorders")
    for lado in ["top", "left", "bottom", "right", "insideH", "insideV"]:
        e = OxmlElement(f"w:{lado}")
        e.set(qn("w:val"), "single")
        e.set(qn("w:sz"), "4")
        e.set(qn("w:color"), "999999")
        b.append(e)
    tblPr.append(b)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, fila in enumerate(t.rows):
        for j, celda in enumerate(fila.cells):
            for p in celda.paragraphs:
                p.paragraph_format.space_after = Pt(0)
                p.paragraph_format.space_before = Pt(0)
                if j > 0:
                    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                for r in p.runs:
                    r.font.size = Pt(10)
                    if i == 0:
                        r.font.bold = True

for p in d.paragraphs:
    if p.style.name in ("Body Text", "First Paragraph", "Normal", "Compact"):
        p.paragraph_format.space_after = Pt(5)
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        for r in p.runs:
            r.font.size = Pt(11)
        if p.text.startswith("Tabla "):
            for r in p.runs:
                r.font.size = Pt(9)
    if p.style.name in ("Title",):
        for r in p.runs:
            r.font.size = Pt(20)
    if p.style.name in ("Subtitle",):
        for r in p.runs:
            r.font.size = Pt(13)

for t in d.tables:                         # aire entre la tabla y el párrafo que sigue
    sig = t._tbl.getnext()
    if sig is not None and sig.tag == qn("w:p"):
        docx.text.paragraph.Paragraph(sig, t._parent).paragraph_format.space_before = Pt(8)

d.paragraphs[2].alignment = WD_ALIGN_PARAGRAPH.LEFT     # la línea de integrantes, sin justificar
for r in d.paragraphs[2].runs:
    r.font.size = Pt(9.5)

d.save(SALIDA)
print("escrito", SALIDA)
