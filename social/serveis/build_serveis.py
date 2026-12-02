"""Stories d'Instagram (1080x1920): una per servei de SardIA, en CA i ES (destacada "Serveis").

Textos curts basats en servicios.html. Sense preus: els preus van a les stories de social/preus.
Logo real: assets/logo6_hor.png. Accent: bloc groc #E4FD12. Sense cian.
Ús:  python build_serveis.py
"""
import pathlib, subprocess

HERE = pathlib.Path(__file__).parent
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
LOGO = "../../assets/logo6_hor.png"

# (clau, títol, frase, [3 punts], preu)
SERVEIS = {
    "ca": [
        ("dades", "Quadres de comandament", "Els teus números, en una pantalla que s'actualitza sola.",
         ["Vendes, despeses i marges al dia", "Dades netes, una sola versió de cada xifra",
          "Informes automàtics per correu o WhatsApp"], "450 €"),
        ("automatitzacio", "Automatització de processos", "El que fas cada setmana, que es faci sol.",
         ["De la factura a la comptabilitat", "De la comanda al full de càlcul", "Del formulari web al CRM"], "200 €"),
        ("agents", "Agents IA a mida", "Un assistent que treballa per al teu negoci 24 h.",
         ["Respon clients per WhatsApp", "Gestiona correus i seguiments", "Avisa una persona si no sap què fer"],
         "1.200 €"),
        ("crm", "CRM a mida", "Tots els teus clients en un sol lloc.",
         ["Correu, WhatsApp i web al mateix lloc", "Saps a qui trucar primer", "Reactiva clients que ja no compren"],
         "1.000 €"),
        ("erp", "ERP a mida", "Més ordre que un Excel, sense un programari de milers d'euros.",
         ["Pressupostos i factures automàtiques", "Estoc que avisa abans de quedar-te sense",
          "Cobraments connectats amb la gestoria"], "2.000 €"),
        ("formacio", "Formació en IA", "Aprèn IA amb els teus propis documents.",
         ["Tallers per a equips d'oficina", "Classes individuals", "Centres educatius"], "70 €"),
        ("web", "Pàgines web", "Una web feta a mà, no una plantilla.",
         ["Ràpida i animada", "SEO per sortir a Google", "AEO perquè la IA et recomani"], "500 €"),
        ("prediccio", "Predicció de vendes", "El que vendràs, estimat amb el teu històric.",
         ["Vendes, demanda o facturació", "L'error, traduït a euros", "Cal tenir 1 o 2 anys de dades"], "2.000 €"),
    ],
    "es": [
        ("datos", "Cuadros de mando", "Tus números, en una pantalla que se actualiza sola.",
         ["Ventas, gastos y márgenes al día", "Datos limpios, una sola versión de cada cifra",
          "Informes automáticos por correo o WhatsApp"], "450 €"),
        ("automatizacion", "Automatización de procesos", "Lo que haces cada semana, que se haga solo.",
         ["De la factura a la contabilidad", "Del pedido a la hoja de cálculo", "Del formulario web al CRM"],
         "200 €"),
        ("agentes", "Agentes IA a medida", "Un asistente que trabaja para tu negocio 24 h.",
         ["Responde a clientes por WhatsApp", "Gestiona correos y seguimientos",
          "Avisa a una persona si no sabe qué hacer"], "1.200 €"),
        ("crm", "CRM a medida", "Todos tus clientes en un solo sitio.",
         ["Correo, WhatsApp y web en el mismo sitio", "Sabes a quién llamar primero",
          "Reactiva clientes que ya no compran"], "1.000 €"),
        ("erp", "ERP a medida", "Más orden que un Excel, sin un software de miles de euros.",
         ["Presupuestos y facturas automáticas", "Stock que avisa antes de quedarte sin",
          "Cobros conectados con la gestoría"], "2.000 €"),
        ("formacion", "Formación en IA", "Aprende IA con tus propios documentos.",
         ["Talleres para equipos de oficina", "Clases individuales", "Centros educativos"], "70 €"),
        ("web", "Páginas web", "Una web hecha a mano, no una plantilla.",
         ["Rápida y animada", "SEO para salir en Google", "AEO para que la IA te recomiende"], "500 €"),
        ("prediccion", "Predicción de ventas", "Lo que venderás, estimado con tu histórico.",
         ["Ventas, demanda o facturación", "El error, traducido a euros", "Hacen falta 1 o 2 años de datos"],
         "2.000 €"),
    ],
}
LANG = {
    "ca": dict(tag="Serveis", since="des de", place="Consultoria d’IA i dades a Valls", prefix="servei_ca"),
    "es": dict(tag="Servicios", since="desde", place="Consultoría de IA y datos en Valls", prefix="servicio_es"),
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
h1{margin-top:40px;font-stretch:62%;font-weight:800;text-transform:uppercase;line-height:.92;
font-size:var(--qs,130px);text-wrap:balance}
.lead{margin-top:44px;font-size:52px;line-height:1.25;text-wrap:pretty}
ul{list-style:none;margin-top:48px}
li{padding:22px 0 22px 44px;border-top:1px solid var(--line);font-size:42px;line-height:1.25;color:var(--dim);
position:relative}
li::before{content:"";position:absolute;left:0;top:38px;width:18px;height:18px;background:var(--volt)}
.price{align-self:flex-start;margin-top:48px;background:var(--volt);color:var(--bg);padding:14px 26px 8px;
font-stretch:62%;font-weight:800;font-size:96px;line-height:1;white-space:nowrap}
.price small{font-stretch:75%;font-size:40px;margin-right:14px;text-transform:uppercase}
.foot{margin-top:auto;display:flex;justify-content:space-between;align-items:center;
border-top:1px solid var(--line);padding-top:34px}
.web{font-stretch:75%;font-weight:800;font-size:42px;text-transform:uppercase}
.place{font-size:30px;color:var(--faint)}
"""
FONTS = ('<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..800'
         '&display=block" rel="stylesheet">')
# redueix el títol si no hi cap
FIT = """<script>document.fonts.ready.then(()=>{const r=document.documentElement.style,
f=document.querySelector('.foot'),p=document.querySelector('ul');let q=130;
while(f.getBoundingClientRect().top<p.getBoundingClientRect().bottom+40&&q>90){q-=4;r.setProperty('--qs',q+'px')}});
</script>"""

for lang, L in LANG.items():
    for key, title, lead, points, price in SERVEIS[lang]:
        lis = "".join(f"<li>{x}</li>" for x in points)
        html = (f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head>'
                f'<body><div class="wrap"><img class="brand" src="{LOGO}" alt="SardIA">'
                f'<span class="tag">{L["tag"]}</span><h1>{title}</h1><p class="lead">{lead}</p><ul>{lis}</ul>'
                f'<div class="foot"><span class="web">sardia.es</span><span class="place">{L["place"]}</span></div>'
                f'</div>{FIT}</body></html>')
        out = f'{L["prefix"]}_{key}'
        h = HERE / f"{out}.html"
        h.write_text(html, encoding="utf8")
        png = HERE / f"{out}.png"
        subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                        "--force-device-scale-factor=1", "--window-size=1080,1920", "--virtual-time-budget=8000",
                        f"--screenshot={png}", h.as_uri()], check=True, capture_output=True)
        print("ok", png.name)
