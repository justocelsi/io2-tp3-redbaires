#!/usr/bin/env bash
# Abre el resumen ejecutivo en Word de Windows, cuenta las páginas y exporta el PDF que se sube.
set -e
T=/mnt/c/Users/justo/AppData/Local/Temp/io2resumen
mkdir -p "$T"
cp "$(dirname "$0")/26C2-G05-RE-RedBaires.docx" "$T/resumen.docx"
powershell.exe -NoProfile -Command "
\$w = New-Object -ComObject Word.Application; \$w.Visible = \$false
\$d = \$w.Documents.Open('C:\Users\justo\AppData\Local\Temp\io2resumen\resumen.docx')
\$d.Repaginate()
'paginas: ' + \$d.ComputeStatistics(2)
\$d.Save()
\$d.SaveAs2('C:\Users\justo\AppData\Local\Temp\io2resumen\resumen.pdf', 17)
\$d.Close(0); \$w.Quit()" | tr -d '\r'
cp "$T/resumen.docx" "$(dirname "$0")/26C2-G05-RE-RedBaires.docx"
cp "$T/resumen.pdf" "$(dirname "$0")/26C2-G05-RE-RedBaires.pdf"
