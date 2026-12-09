#!/usr/bin/env bash
# Abre el informe final en Word de Windows, actualiza el índice, cuenta las páginas (total y cuerpo, de
# «Objetivo» al comienzo del anexo A) y exporta el PDF que se sube.
set -e
T=/mnt/c/Users/justo/AppData/Local/Temp/io2final
mkdir -p "$T"
cp "$(dirname "$0")/26C2-G05-FINAL-RedBaires.docx" "$T/informe.docx"
powershell.exe -NoProfile -Command "
\$w = New-Object -ComObject Word.Application; \$w.Visible = \$false
\$d = \$w.Documents.Open('C:\Users\justo\AppData\Local\Temp\io2final\informe.docx')
foreach (\$t in \$d.TablesOfContents) { \$t.Update() }
\$d.Repaginate()
\$ini = 0; \$fin = 0
foreach (\$p in \$d.Paragraphs) {
  if (\$p.OutlineLevel -eq 1) {
    \$txt = \$p.Range.Text
    if (\$ini -eq 0 -and \$txt -like 'Objetivo*') { \$ini = \$p.Range.Information(3) }
    if (\$txt -like 'Anexo A*') { \$fin = \$p.Range.Information(3); break }
  }
}
'paginas: ' + \$d.ComputeStatistics(2)
'cuerpo: de la pagina ' + \$ini + ' a la ' + (\$fin - 1) + ' = ' + (\$fin - \$ini) + ' paginas'
foreach (\$t in \$d.TablesOfContents) { \$t.Update() }
\$d.Save()
\$d.SaveAs2('C:\Users\justo\AppData\Local\Temp\io2final\informe.pdf', 17)
\$d.Close(0); \$w.Quit()" | tr -d '\r'
cp "$T/informe.docx" "$(dirname "$0")/26C2-G05-FINAL-RedBaires.docx"
cp "$T/informe.pdf" "$(dirname "$0")/26C2-G05-FINAL-RedBaires.pdf"
