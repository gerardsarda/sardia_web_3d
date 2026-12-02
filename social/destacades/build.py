"""Portades de les històries destacades d'Instagram de SardIA (1080x1920).

Instagram retalla la portada en un cercle centrat; el bloc groc queda al mig.
Uso:  python build.py   -> crea els PNG i previsualitzacio.png (com es veuen al perfil).
"""
import pathlib, subprocess

HERE = pathlib.Path(__file__).parent
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

# icones en traç, viewBox 48x48
ICONS = {
    "preguntes": '<path d="M16 17a8 8 0 1 1 12.5 6.6C25.6 25.6 24 27.4 24 31v2"/><path d="M24 40.5v1.5"/>',
    "serveis": '<rect x="8" y="8" width="13" height="13"/><rect x="27" y="8" width="13" height="13"/>'
               '<rect x="8" y="27" width="13" height="13"/><rect x="27" y="27" width="13" height="13"/>',
    "com-treballem": '<path d="M6 40h11V29h11V18h11V8"/><path d="M34 13l5-5 5 5"/>',
    "casos": '<path d="M6 42h36"/><path d="M12 42V30"/><path d="M21 42V22"/><path d="M30 42V26"/><path d="M39 42V10"/>',
    "formacio": '<path d="M24 9 4 19l20 10 20-10z"/><path d="M12 23v10c0 3.5 5.5 7 12 7s12-3.5 12-7V23"/><path d="M44 19v13"/>',
    "valls": '<path d="M24 43s14-13 14-24a14 14 0 0 0-28 0c0 11 14 24 14 24z"/><rect x="20" y="15" width="8" height="8"/>',
}
LABELS = {"preguntes": "Preguntes", "serveis": "Serveis", "com-treballem": "Com treballem",
          "casos": "Casos", "formacio": "Formació", "valls": "Valls"}

PAGE = """<!doctype html><html lang="ca"><head><meta charset="utf-8"><style>
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;background:#061523}}
body{{display:grid;place-items:center}}
.b{{width:640px;height:640px;background:#E4FD12;display:grid;place-items:center}}
svg{{width:440px;height:440px;fill:none;stroke:#061523;stroke-width:4.4;stroke-linecap:square;stroke-linejoin:miter}}
</style></head><body><div class="b"><svg viewBox="0 0 48 48">{icon}</svg></div></body></html>"""

PREVIEW = """<!doctype html><html lang="ca"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..800&display=block" rel="stylesheet">
<style>*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:420px;background:#000;display:flex;justify-content:center;gap:34px;padding-top:90px;
font-family:Archivo,sans-serif;color:#f5f5f5}}
figure{{display:flex;flex-direction:column;align-items:center;gap:16px;width:140px}}
.c{{width:140px;height:140px;border-radius:50%;padding:5px;border:2px solid #444}}
.c div{{width:100%;height:100%;border-radius:50%;background-size:cover;background-position:center}}
figcaption{{font-size:22px;white-space:nowrap}}</style></head><body>{items}</body></html>"""


def shot(html_path, png, w, h):
    subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                    f"--window-size={w},{h}", "--virtual-time-budget=6000", f"--screenshot={png}",
                    html_path.as_uri()], check=True, capture_output=True)


items = ""
for i, (key, icon) in enumerate(ICONS.items(), 1):
    name = f"destacada_{i}_{key}"
    h = HERE / f"{name}.html"
    h.write_text(PAGE.format(icon=icon), encoding="utf8")
    shot(h, HERE / f"{name}.png", 1080, 1920)
    print("ok", name)
    # retall circular com al perfil (el cercle mostra el centre de la imatge, ~1080px d'alt -> zona quadrada central)
    items += (f'<figure><div class="c"><div style="background-image:url({name}.png);background-size:100% auto">'
              f'</div></div><figcaption>{LABELS[key]}</figcaption></figure>')

p = HERE / "previsualitzacio.html"
p.write_text(PREVIEW.format(items=items), encoding="utf8")
shot(p, HERE / "previsualitzacio.png", 1080, 420)
print("ok previsualitzacio")
