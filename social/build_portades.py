"""Stories de portada (1080x1920) per als destacats Serveis i Preus, en CA i ES.

Mateix estil que la portada de les FAQ (faq_stories/faq_00_portada): bloc groc amb icona, títol i logo.
Surten a social/serveis i social/preus, amb sufix _00_portada perquè vagin primer.
Ús:  python build_portades.py
"""
import pathlib, subprocess

HERE = pathlib.Path(__file__).parent
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
LOGO = "../../assets/logo6_hor.png"

ICONS = {
    "serveis": '<rect x="8" y="8" width="12" height="12"/><rect x="28" y="8" width="12" height="12"/>'
               '<rect x="8" y="28" width="12" height="12"/><rect x="28" y="28" width="12" height="12"/>',
    "preus": '<path d="M39 12a15 15 0 1 0 0 24"/><path d="M6 19h20M6 29h20"/>',
}
# (carpeta, icona, nom de sortida, idioma, títol)
COVERS = [
    ("serveis", "serveis", "servei_ca_00_portada", "ca", "Serveis"),
    ("serveis", "serveis", "servicio_es_00_portada", "es", "Servicios"),
    ("preus", "preus", "preus_ca_00_portada", "ca", "Preus"),
    ("preus", "preus", "precios_es_00_portada", "es", "Precios"),
]

PAGE = """<!doctype html><html lang="{lang}"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..800&display=block" rel="stylesheet">
<style>
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:1080px;height:1920px}}
body{{background:#061523;color:#E8F1F7;font-family:"Archivo",sans-serif;overflow:hidden;-webkit-font-smoothing:antialiased}}
.cover{{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;
text-align:center;padding:0 96px}}
.icon{{width:300px;height:300px;background:#E4FD12;display:grid;place-items:center}}
.icon svg{{width:220px;height:220px;stroke:#061523;fill:none;stroke-width:5;stroke-linecap:square}}
h1{{margin-top:90px;font-stretch:62%;font-weight:800;text-transform:uppercase;font-size:150px;line-height:.92}}
.brand{{position:absolute;bottom:250px;left:50%;transform:translateX(-50%);width:400px}}
</style></head><body><div class="cover"><div class="icon"><svg viewBox="0 0 48 48">{icon}</svg></div>
<h1>{title}</h1><img class="brand" src="{logo}" alt="SardIA"></div></body></html>"""

for folder, icon, out, lang, title in COVERS:
    d = HERE / folder
    h = d / f"{out}.html"
    h.write_text(PAGE.format(lang=lang, icon=ICONS[icon], title=title, logo=LOGO), encoding="utf8")
    png = d / f"{out}.png"
    subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                    "--window-size=1080,1920", "--virtual-time-budget=8000", f"--screenshot={png}", h.as_uri()],
                   check=True, capture_output=True)
    print("ok", folder, png.name)
