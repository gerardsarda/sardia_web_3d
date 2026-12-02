"""Stories de Instagram (1080x1920) con las preguntas frecuentes de la web, en ES y CA.

- Logo: el real de la web (assets/logo6_hor.png).
- Acento: bloque amarillo de marca (#E4FD12). Sin cian.
- Respuestas resumidas para story (las completas están en faq.html).

Uso:  python build_faq.py   -> crea los .html y los renderiza a PNG con Edge headless.
"""
import pathlib, subprocess

HERE = pathlib.Path(__file__).parent
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
LOGO = "../../assets/logo6_hor.png"

FAQ = {
    "es": [
        ("¿Esto no es muy caro para una empresa como la mía?",
         "Sin cuota fija ni contrato largo. Precio cerrado por escrito y tú decides si hay un segundo paso."),
        ("Si automatizo, ¿qué pasa con mi equipo?",
         "Nada, salvo las tareas mecánicas. No sobra gente: sobran horas de trabajo repetitivo."),
        ("No tengo conocimientos técnicos, ¿es un problema?",
         "No. Te lo explicamos sin tecnicismos, lo dejamos documentado y ofrecemos formación."),
        ("¿Y si ya lo llevamos con hojas de cálculo?",
         "Si te funcionan, te lo decimos. Y si no, las conectamos para que se actualicen solas, sin copiar y pegar."),
        ("¿Dónde acaban mis datos?",
         "En la infraestructura que acordemos contigo. No se usan para entrenar modelos externos."),
        ("¿Y si al final no funciona?",
         "Paras ahí, sin coste añadido. Por eso el primer paso siempre es pequeño."),
        ("¿Formáis al equipo o solo instaláis la solución?",
         "Las dos cosas, y se contratan por separado. Formación para equipos o individual."),
        ("¿Con qué herramientas trabajáis?",
         "Anthropic, Google, n8n, Claude y Power BI. Elegimos lo que encaja en tu forma de trabajar."),
    ],
    "ca": [
        ("Això no és massa car per a una empresa com la meva?",
         "Sense quota fixa ni contracte llarg. Preu tancat per escrit i tu decideixes si hi ha un segon pas."),
        ("Si automatitzo, què passa amb el meu equip?",
         "Res, tret de les tasques mecàniques. No sobra gent: sobren hores de feina repetitiva."),
        ("No tinc coneixements tècnics, és un problema?",
         "No. T'ho expliquem sense tecnicismes, ho deixem documentat i oferim formació."),
        ("I si ja ho portem amb fulls de càlcul?",
         "Si et funcionen, t'ho diem. I si no, els connectem perquè s'actualitzin sols, sense copiar i enganxar."),
        ("On acaben les meves dades?",
         "A la infraestructura que acordem amb tu. No s'utilitzen per entrenar models externs."),
        ("I si al final no funciona?",
         "Pares aquí, sense cost afegit. Per això el primer pas sempre és petit."),
        ("Formeu l'equip o només instal·leu la solució?",
         "Totes dues coses, i es contracten per separat. Formació per a equips o individual."),
        ("Amb quines eines treballeu?",
         "Anthropic, Google, n8n, Claude i Power BI. Triem el que encaixa amb la teva manera de treballar."),
    ],
}

LANG = {
    "es": dict(eyebrow="Preguntas frecuentes", cover="Preguntas<br>frecuentes",
               place="Consultoría de IA y datos en Valls", prefix="faq"),
    "ca": dict(eyebrow="Preguntes freqüents", cover="Preguntes<br>freqüents",
               place="Consultoria d’IA i dades a Valls", prefix="faq_ca"),
}

CSS = """
:root{--bg:#061523;--line:rgba(232,241,247,.18);--text:#E8F1F7;--dim:rgba(232,241,247,.74);
--faint:rgba(232,241,247,.5);--volt:#E4FD12;--font:"Archivo",sans-serif}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1920px}
body{background:var(--bg);color:var(--text);font-family:var(--font);position:relative;overflow:hidden;
-webkit-font-smoothing:antialiased}
.wrap{position:absolute;inset:0;padding:230px 96px 250px;display:flex;flex-direction:column}
.brand{width:380px;height:auto;margin-left:-6px}
.tag{align-self:flex-start;margin-top:150px;background:var(--volt);color:var(--bg);padding:12px 20px 10px;
font-stretch:75%;font-weight:800;font-size:40px;text-transform:uppercase;letter-spacing:.01em;line-height:1}
h1{margin-top:44px;font-stretch:62%;font-weight:800;text-transform:uppercase;line-height:.95;
letter-spacing:-.005em;font-size:var(--qs,128px);text-wrap:balance}
.ans{margin-top:56px;font-size:54px;line-height:1.32;color:var(--dim);font-weight:400;text-wrap:pretty}
.foot{margin-top:auto;display:flex;justify-content:space-between;align-items:center;
border-top:1px solid var(--line);padding-top:34px}
.foot .web{font-stretch:75%;font-weight:800;font-size:42px;text-transform:uppercase;letter-spacing:.01em}
.foot .place{font-size:30px;color:var(--faint)}
"""

FONTS = ('<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..800'
         '&display=block" rel="stylesheet">')

# reduce la pregunta si no cabe
FIT = """<script>
document.fonts.ready.then(()=>{
 const r=document.documentElement.style,f=document.querySelector('.foot'),a=document.querySelector('.ans');
 let q=128; const over=()=>f.getBoundingClientRect().top < a.getBoundingClientRect().bottom+80;
 while(over() && q>84){ q-=4; r.setProperty('--qs',q+'px'); }
});
</script>"""

def page(body, lang, extra_css=""):
    return (f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><title>SardIA FAQ</title>{FONTS}'
            f'<style>{CSS}{extra_css}</style></head><body>{body}</body></html>')

def story(q, a, L, lang):
    body = (f'<div class="wrap"><img class="brand" src="{LOGO}" alt="SardIA">'
            f'<span class="tag">{L["eyebrow"]}</span>'
            f'<h1>{q}</h1><p class="ans">{a}</p>'
            f'<div class="foot"><span class="web">sardia.es</span><span class="place">{L["place"]}</span></div>'
            f'</div>{FIT}')
    return page(body, lang)

COVER_CSS = """
.cover{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;
text-align:center;padding:0 96px}
.icon{width:300px;height:300px;background:var(--volt);display:grid;place-items:center}
.icon svg{width:220px;height:220px;stroke:var(--bg);fill:none;stroke-width:5;stroke-linecap:square}
.cover h1{margin-top:90px;font-size:150px;line-height:.92}
.cover .brand{position:absolute;bottom:250px;left:50%;transform:translateX(-50%);width:400px;margin:0}
"""

ICON = ('<svg viewBox="0 0 48 48"><path d="M16 17a8 8 0 1 1 12.5 6.6C25.6 25.6 24 27.4 24 31v2"/>'
        '<path d="M24 40.5v1.5"/></svg>')

def cover(L, lang):
    body = (f'<div class="cover"><div class="icon">{ICON}</div><h1>{L["cover"]}</h1>'
            f'<img class="brand" src="{LOGO}" alt="SardIA"></div>')
    return page(body, lang, COVER_CSS)

def render(name, markup):
    h = HERE / f"{name}.html"
    h.write_text(markup, encoding="utf8")
    png = HERE / f"{name}.png"
    subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                    "--force-device-scale-factor=1", "--window-size=1080,1920",
                    "--virtual-time-budget=8000", f"--screenshot={png}", h.as_uri()],
                   check=True, capture_output=True)
    print("ok", png.name)

for lang, L in LANG.items():
    render(f"{L['prefix']}_00_portada", cover(L, lang))
    for i, (q, a) in enumerate(FAQ[lang], 1):
        render(f"{L['prefix']}_{i:02d}", story(q, a, L, lang))
