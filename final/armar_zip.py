"""Arma el zip del simulador que se sube a la actividad del final (9/12/2026).

Uso, desde final/:  python armar_zip.py
Sale 26C2-G05-Simulador-RedBaires.zip, que no se versiona (*.zip está en .gitignore) porque lleva los datos de
la cátedra. Adentro mantiene las rutas relativas del repo (simulador/ junto a datos/), así los scripts corren igual.
"""
from pathlib import Path
import zipfile

AQUI = Path(__file__).resolve().parent
REPO = AQUI.parent
C = REPO / "parte-c"
RAIZ = "26C2-G05-Simulador-RedBaires"
SALIDA = AQUI / f"{RAIZ}.zip"

archivos = {
    "LEEME.md": AQUI / "zip-LEEME.md",
    "requirements.txt": REPO / "parte-b" / "requirements.txt",
    "datos/muestra_cascadas_REDBAIRES.csv": REPO / "datos" / "muestra_cascadas_REDBAIRES.csv",
    "datos/parametros_y_costos.csv": REPO / "datos" / "parametros_y_costos.csv",
}
for nombre in ["simulador.ipynb", "experimentos.ipynb", "correcciones_final.py", "analisis_final.py",
               "analisis_ronda2.py", "cuentas_grandes.py", "demo_defensa.py",
               "sensibilidad.py", "analisis_sensibilidad.py"]:
    archivos[f"simulador/{nombre}"] = C / nombre
for csv in sorted((C / "resultados").rglob("*.csv")):
    archivos[f"simulador/{csv.relative_to(C)}"] = csv

faltan = [str(r) for r in archivos.values() if not r.exists()]
assert not faltan, f"faltan: {faltan}"
with zipfile.ZipFile(SALIDA, "w", zipfile.ZIP_DEFLATED) as z:
    for nombre, ruta in archivos.items():
        z.write(ruta, f"{RAIZ}/{nombre}")
print(SALIDA, f"{SALIDA.stat().st_size / 1e6:.1f} MB,", len(archivos), "archivos")
