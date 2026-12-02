"""Stories de Instagram (1080x1920): como trabajamos (destacada "Com treballem"), en ES y CA.

- Pasos reales de servicios.html (auditoria, express, arquitectura, acompanamiento) + llamada inicial de contacto.html (30 min).
- Mismo estilo que faq_stories: logo real, bloque amarillo de marca, sin cian, texto corto.
- Sin "PASO 01" ni puntos medios; solo numero grande en Archivo condensado.

Uso:  python build_proces.py   -> crea los .html y los renderiza a PNG con Edge headless.
"""
import pathlib, subprocess

HERE = pathlib.Path(__file__).parent
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
LOGO = "../../assets/logo6_hor.png"

STEPS = {
    "es": [
        ("¿Cómo empezamos?",
         "Con una llamada de media hora, sin compromiso. Cuéntanos cómo funciona tu negocio y nosotros ponemos las preguntas."),
        ("¿Qué pasa en la auditoría?",
         "Miramos cómo se trabaja de verdad en cada área. Te llevas los circuitos sobre papel y un plan priorizado."),
        ("¿Y después de la auditoría?",
         "Elegimos un proceso, lo montamos y lo dejamos funcionando. Es la forma barata de comprobar si te encaja."),
        ("¿Y si necesito algo más grande?",
         "Definimos dónde vive el dato y cómo se conectan los sistemas. Se entrega por versiones y cada una se prueba con tu equipo."),
        ("¿Qué pasa cuando terminamos?",
         "Seguimos en contacto con reuniones periódicas. Si algo no se usa como esperábamos, se cambia."),
    ],
    "ca": [
        ("Com comencem?",
         "Amb una trucada de mitja hora, sense compromís. Explica’ns com funciona el teu negoci i nosaltres posem les preguntes."),
        ("Què passa a l’auditoria?",
         "Mirem com es treballa de debò a cada àrea. T’emportes els circuits sobre paper i un pla prioritzat."),
        ("I després de l’auditoria?",
         "Triem un procés, el muntem i el deixem funcionant. És la manera barata de comprovar si t’encaixa."),
        ("I si necessito alguna cosa més gran?",
         "Definim on viu la dada i com es connecten els sistemes. Es lliura per versions i cadascuna es prova amb el teu equip."),
        ("Què passa quan acabem?",
         "Continuem en contacte amb reunions periòdiques. Si alguna cosa no s’usa com esperàvem, es canvia."),
    ],
}

LANG = {
    "es": dict(eyebrow="Cómo trabajamos", cover="Cómo<br>trabajamos",
               place="Consultoría de IA y datos en Valls", prefix="proceso_es"),
    "ca": dict(eyebrow="Com treballem", cover="Com<br>treballem",
               place="Consultoria d’IA i dades a Valls", prefix="proces_ca"),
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
.num{margin-top:56px;font-stretch:62%;font-weight:800;font-size:200px;line-height:.8;color:var(--faint)}
h1{margin-top:36px;font-stretch:62%;font-weight:800;text-transform:uppercase;line-height:.95;
letter-spacing:-.005em;font-size:var(--qs,128px);text-wrap:balance}
.ans{margin-top:56px;font-size:54px;line-height:1.32;color:var(--dim);font-weight:400;text-wrap:pretty}
.foot{margin-top:auto;display:flex;justify-content:space-between;align-items:center;
border-top:1px solid var(--line);padding-top:34px}
.foot .web{font-stretch:75%;font-weight:800;font-size:42px;text-transform:uppercase;letter-spacing:.01em}
.foot .place{font-size:30px;color:var(--faint)}
"""

FONTS = ('<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..800'
         '&display=block" rel="stylesheet">')

# reduce el titular si no cabe
FIT = """<script>
document.fonts.ready.then(()=>{
 const r=document.documentElement.style,f=document.querySelector('.foot'),a=document.querySelector('.ans');
 let q=128; const over=()=>f.getBoundingClientRect().top < a.getBoundingClientRect().bottom+80;
 while(over() && q>84){ q-=4; r.setProperty('--qs',q+'px'); }
});
</script>"""

def page(body, lang, extra_css=""):
    return (f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><title>SardIA</title>{FONTS}'
            f'<style>{CSS}{extra_css}</style></head><body>{body}</body></html>')

def story(n, q, a, L, lang):
    body = (f'<div class="wrap"><img class="brand" src="{LOGO}" alt="SardIA">'
            f'<span class="tag">{L["eyebrow"]}</span>'
            f'<div class="num">{n:02d}</div>'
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

ICON = '<svg viewBox="0 0 48 48"><path d="M6 40h11V29h11V18h11V8"/><path d="M31 15l8-8 8 8"/></svg>'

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
    for i, (q, a) in enumerate(STEPS[lang], 1):
        render(f"{L['prefix']}_{i:02d}", story(i, q, a, L, lang))
