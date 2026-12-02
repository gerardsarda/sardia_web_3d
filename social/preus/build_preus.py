"""Stories d'Instagram (1080x1920) amb preus de SardIA, en CA i ES.

Tres stories per idioma:
- preus: serveis amb preu mínim ("des de"), sense complements.
- diagnostic: complement de diagnòstic inicial.
- manteniment: plans mensuals de 50, 100 i 200 EUR (Estàndar amb servidor, Avançat amb servidor i APIs).
Font: Notion, "Catálogo de Servicios y Precios" (nov 2026).
Logo real: assets/logo6_hor.png. Accent: bloc groc #E4FD12. Sense cian.
Ús:  python build_preus.py
"""
import pathlib, subprocess

HERE = pathlib.Path(__file__).parent
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
LOGO = "../../assets/logo6_hor.png"

T = {
    "ca": dict(
        place="Consultoria d’IA i dades a Valls", since="des de", month="/mes",
        preus=dict(out="preus_ca", tag="Preus orientatius", title="Quant<br>costa?",
                   note="Preu tancat per escrit abans de començar.",
                   rows=[("Formació en IA", "70 €"), ("Automatització d'un procés", "200 €"),
                         ("Pàgina web", "500 €"), ("Quadre de comandament financer", "700 €"),
                         ("CRM a mida", "1.000 €"), ("Agent IA a mida", "1.200 €"),
                         ("ERP a mida", "2.000 €")]),
        diag=dict(out="diagnostic_ca", tag="Primer pas", title="Diagnòstic<br>inicial", price="150 €",
                  lines=["Mirem com treballes i on perds hores.",
                         "Et diem què val la pena automatitzar.",
                         "Surts amb un pla per escrit."]),
        mant=dict(out="manteniment_ca", tag="Manteniment", title="Que no<br>s'aturi",
                  note="Al pla Bàsic, servidor i APIs a part, a preu de cost.",
                  plans=[("Bàsic", "Monitorització i 1 h de suport", "50 €", ""),
                         ("Estàndard", "2 h de suport i actualitzacions", "100 €", "Servidor inclòs"),
                         ("Avançat", "4 h de suport i prioritat", "200 €", "Servidor i APIs inclosos")]),
    ),
    "es": dict(
        place="Consultoría de IA y datos en Valls", since="desde", month="/mes",
        preus=dict(out="precios_es", tag="Precios orientativos", title="¿Cuánto<br>cuesta?",
                   note="Precio cerrado por escrito antes de empezar.",
                   rows=[("Formación en IA", "70 €"), ("Automatización de un proceso", "200 €"),
                         ("Página web", "500 €"), ("Cuadro de mando financiero", "700 €"),
                         ("CRM a medida", "1.000 €"), ("Agente IA a medida", "1.200 €"),
                         ("ERP a medida", "2.000 €")]),
        diag=dict(out="diagnostico_es", tag="Primer paso", title="Diagnóstico<br>inicial", price="150 €",
                  lines=["Miramos cómo trabajas y dónde pierdes horas.",
                         "Te decimos qué vale la pena automatizar.",
                         "Sales con un plan por escrito."]),
        mant=dict(out="mantenimiento_es", tag="Mantenimiento", title="Que no<br>se pare",
                  note="En el plan Básico, servidor y APIs aparte, a precio de coste.",
                  plans=[("Básico", "Monitorización y 1 h de soporte", "50 €", ""),
                         ("Estándar", "2 h de soporte y actualizaciones", "100 €", "Servidor incluido"),
                         ("Avanzado", "4 h de soporte y prioridad", "200 €", "Servidor y APIs incluidos")]),
    ),
}

CSS = """
:root{--bg:#061523;--line:rgba(232,241,247,.18);--text:#E8F1F7;--dim:rgba(232,241,247,.74);
--faint:rgba(232,241,247,.5);--volt:#E4FD12}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1920px}
body{background:var(--bg);color:var(--text);font-family:"Archivo",sans-serif;overflow:hidden;
-webkit-font-smoothing:antialiased}
.wrap{position:absolute;inset:0;padding:230px 96px 250px;display:flex;flex-direction:column}
.brand{width:380px;margin-left:-6px}
.tag{align-self:flex-start;margin-top:80px;background:var(--volt);color:var(--bg);padding:12px 20px 10px;
font-stretch:75%;font-weight:800;font-size:40px;text-transform:uppercase;line-height:1}
h1{margin-top:40px;font-stretch:62%;font-weight:800;text-transform:uppercase;line-height:.92;font-size:130px}
ul{list-style:none;margin-top:48px;border-top:1px solid var(--line)}
li{display:flex;justify-content:space-between;align-items:baseline;gap:24px;padding:20px 0;
border-bottom:1px solid var(--line)}
.n{font-size:42px;color:var(--dim)}
.p{white-space:nowrap;font-stretch:75%;font-weight:800;font-size:54px;text-transform:uppercase}
.p small{font-size:28px;font-weight:600;color:var(--faint);margin:0 10px;text-transform:none;font-stretch:100%}
.p small:first-child{margin-left:0}
.p small.m{margin:0 0 0 6px}
.note{margin-top:28px;margin-bottom:40px;font-size:34px;color:var(--dim)}
.foot{margin-top:auto;display:flex;justify-content:space-between;align-items:center;
border-top:1px solid var(--line);padding-top:34px}
.web{font-stretch:75%;font-weight:800;font-size:42px;text-transform:uppercase}
.place{font-size:30px;color:var(--faint)}
/* diagnòstic */
.big{align-self:flex-start;margin-top:56px;background:var(--volt);color:var(--bg);padding:18px 34px 8px;
font-stretch:62%;font-weight:800;font-size:190px;line-height:1}
.lines{margin-top:60px;list-style:none;border:0}
.lines li{display:block;padding:22px 0;border:0;border-top:1px solid var(--line);font-size:46px;line-height:1.25;color:var(--dim)}
/* manteniment */
.plan{display:flex;justify-content:space-between;align-items:center;gap:24px;padding:30px 0}
.plan b{display:block;font-stretch:75%;font-weight:800;font-size:56px;text-transform:uppercase;line-height:1}
.plan span.d{display:block;margin-top:12px;font-size:34px;color:var(--dim)}
.plan .p{font-size:76px}
.chip{display:inline-block;margin-top:16px;background:var(--volt);color:var(--bg);padding:8px 14px 6px;
font-stretch:75%;font-weight:800;font-size:32px;text-transform:uppercase;line-height:1}
"""
FONTS = ('<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..800'
         '&display=block" rel="stylesheet">')


def chip(t):
    return f'<span class="chip">{t}</span>' if t else ""


def render(out, lang, place, inner):
    html = (f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head>'
            f'<body><div class="wrap"><img class="brand" src="{LOGO}" alt="SardIA">{inner}'
            f'<div class="foot"><span class="web">sardia.es</span><span class="place">{place}</span></div>'
            f'</div></body></html>')
    h = HERE / f"{out}.html"
    h.write_text(html, encoding="utf8")
    png = HERE / f"{out}.png"
    subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                    "--window-size=1080,1920", "--virtual-time-budget=8000", f"--screenshot={png}", h.as_uri()],
                   check=True, capture_output=True)
    print("ok", png.name)


for lang, L in T.items():
    s = L["preus"]
    rows = "".join(f'<li><span class="n">{n}</span><span class="p"><small>{L["since"]}</small>{p}</span></li>'
                   for n, p in s["rows"])
    render(s["out"], lang, L["place"], f'<span class="tag">{s["tag"]}</span><h1>{s["title"]}</h1>'
                                       f'<ul>{rows}</ul><p class="note">{s["note"]}</p>')

    s = L["diag"]
    lines = "".join(f"<li>{x}</li>" for x in s["lines"])
    render(s["out"], lang, L["place"], f'<span class="tag">{s["tag"]}</span><h1>{s["title"]}</h1>'
                                       f'<span class="big">{s["price"]}</span><ul class="lines">{lines}</ul>')

    s = L["mant"]
    plans = "".join(f'<li class="plan"><span><b>{n}</b><span class="d">{d}</span>{chip(i)}</span>'
                    f'<span class="p">{p}<small class="m">{L["month"]}</small></span></li>' for n, d, p, i in s["plans"])
    render(s["out"], lang, L["place"], f'<span class="tag">{s["tag"]}</span><h1>{s["title"]}</h1>'
                                       '<ul>' + plans + '</ul><p class="note">' + s["note"] + '</p>')
