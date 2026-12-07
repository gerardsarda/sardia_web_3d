# Auditoría SEO y AEO — sardia.es

Fecha: 7 de diciembre de 2026 · Web auditada: https://sardia.es (publicada; el HTML servido es idéntico al código local)

## Lo importante en una frase

Los buscadores de IA pueden entrar y leer toda tu web en castellano, pero **la versión en catalán (la que ve por defecto cualquier persona) y la inglesa no existen para ellos**: se generan con JavaScript en el navegador, y la mayoría de los bots de IA no ejecutan JavaScript.

## Nota global

| Eje | Peso | Antes | Tras ronda 1 | Tras ronda 2 (/ca/ y /en/) |
|---|---|---|---|---|
| Acceso de los bots | 20 | 19 | 19 | 19 |
| Lectura sin JavaScript | 20 | 16 | 16 | 19 |
| Datos estructurados | 18 | 12 | 14 | 14 |
| Estructura citable | 15 | 11 | 11 | 11 |
| Entidad y marca | 10 | 6 | 7 | 7 |
| Frescura | 7 | 4 | 5 | 5 |
| Indexación | 5 | 4 | 4 | 5 |
| Acceso técnico | 5 | 5 | 5 | 5 |
| **Total** | **100** | **77 (bueno)** | **81 (bueno)** | **85 (excelente)** |

La puntuación de cada eje es una valoración razonada sobre las mediciones de abajo, no una fórmula automática. Ninguna nota garantiza que ChatGPT, Perplexity o Claude te citen: lo que se mejora son las condiciones para que puedan hacerlo.

## Qué se midió

- **Pasada A (sin JavaScript, lo que ve GPTBot):** descarga directa de las 7 páginas, robots.txt, sitemap.xml y llms.txt desde sardia.es, 1 petición por segundo, con un user-agent de auditoría identificado.
- **Pasada B (render real):** las mismas páginas abiertas en un navegador real, en catalán y en castellano (y en inglés tras los cambios).
- **robots.txt:** aplicado a 22 bots de IA del catálogo con un emparejador que sigue la norma RFC 9309.
- **Bloqueos por servidor:** petición a la portada con los user-agents GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot y Googlebot.

## Hallazgos, de más a menos grave

### 1. Alto — El catálogo en catalán e inglés solo existe con JavaScript

- Evidencia: `assets/i18n.js` arranca con `var DEFAULT = "ca";` y traduce el texto en el navegador. El HTML servido en https://sardia.es/ está en castellano (`<html lang="es">`), pero una persona sin preferencia guardada ve la web en catalán.
- Efecto: los bots de IA que no ejecutan JavaScript solo ven la versión en castellano. Una pregunta hecha en catalán ("consultoria d'IA a Valls") no encuentra texto en catalán que citar. La versión inglesa tampoco se puede indexar. Googlebot sí ejecuta JavaScript, así que puede ver la portada en catalán con `lang="ca"` mientras la URL, el canonical y los datos estructurados dicen castellano: es una señal mixta.
- Arreglo: generar páginas estáticas por idioma (por ejemplo `/ca/`, `/en/`) a partir del diccionario que ya existe en `i18n.js`, con etiquetas `hreflang` entre ellas y en el sitemap.
- Esfuerzo: 1 jornada (script de generación + revisión).
- Estado: **corregido en la ronda 2.** `i18n/build.py` genera `/ca/` y `/en/` (7 páginas cada uno) desde el HTML en castellano y `i18n/translations.json`. Cada página lleva su `lang`, canonical, `og:locale`, JSON-LD traducido y el bloque `hreflang` (es, ca, en, x-default); el sitemap tiene las 21 URL con sus alternativas. Sin JavaScript, `/ca/` y `/en/` ya muestran el texto traducido (comprobado sin ejecutar JS). `assets/i18n.js` ya no traduce en el navegador: el selector enlaza a la otra URL, recuerda la elección y, en la primera visita, lleva a `/ca/` si el idioma principal del navegador es el catalán. Quien entra por primera vez con el navegador en castellano ve ahora castellano (antes veía catalán).
- Tras un cambio de texto en castellano: añade la traducción a `i18n/translations.json` y ejecuta `python i18n/build.py`; el script lista lo que falte por traducir.

### 2. Medio — El fundador no aparece en ninguna página visible

- Evidencia: el JSON-LD de la portada declara un `founder` con `"@id": "https://sardia.es/nosotros.html#gerard"`, pero `nosotros.html` no contiene el nombre ni ese ancla. El nombre solo sale en el aviso legal, escrito "Gerard Sarda Calull" (sin acento), mientras el JSON-LD dice "Gerard Sardà Calull".
- Efecto: los buscadores de IA valoran saber quién está detrás de una consultoría. Hoy la persona no es verificable desde la web y el nombre aparece de dos formas.
- Arreglo: bloque corto "Quién está detrás" en `nosotros.html` con `id="gerard"`, y unificar la grafía del nombre.
- Esfuerzo: 30 minutos.
- Estado: **pendiente**, necesita tu texto y tu decisión sobre la grafía.

### 3. Medio — Sin perfiles externos vinculados (`sameAs`)

- Evidencia: ningún bloque `Organization` tiene `sameAs`, y la web no enlaza a ningún perfil social o profesional.
- Efecto: los modelos cruzan la web con fuentes externas (LinkedIn, Google Business Profile, Instagram) para confirmar que la entidad es real.
- Arreglo: añadir `sameAs` con las URLs reales.
- Estado: **corregido en parte.** Añadido Instagram (https://www.instagram.com/sardia.360/) en index, contacto y nosotros, en los tres idiomas. Otros perfiles (LinkedIn, Google Business Profile): `PENDIENTE_CONFIRMAR`.
- Esfuerzo: 10 minutos cuando tengas las URLs.

### 4. Medio — Valls no aparecía en la portada ni en llms.txt — **corregido**

- Evidencia antes: la `meta description` de la portada no nombraba Valls; `llms.txt` decía "con base en el Camp de Tarragona" y contacto.html decía "La base está en el Camp de Tarragona".
- Cambio: la descripción de la portada, el título, `llms.txt` y el bloque "Dónde estamos" de contacto ahora dicen Valls, con su traducción al catalán y al inglés.

### 5. Medio — Datos estructurados sin dirección — **corregido**

- Evidencia antes: el `Organization` de index, contacto y nosotros no tenía `address`, aunque el aviso legal publica domicilio en Valls.
- Cambio: añadido `PostalAddress` con localidad, código postal, provincia y país (Valls, 43800, Tarragona, ES). No se ha puesto la calle porque parece un domicilio particular; si quieres incluirla, está en el aviso legal. `areaServed` ahora incluye Cataluña y España; `availableLanguage` incluye castellano, catalán e inglés (el formulario ya permite elegir esos tres idiomas). Nosotros también tiene ahora el teléfono.

### 6. Bajo — Títulos de página poco descriptivos — **corregido**

- Evidencia antes: "Servicios — SardIA", "Nosotros — SardIA", "Contacto — SardIA".
- Cambio:
  - Portada: "SardIA — Consultoría de datos e IA en Valls (Tarragona)"
  - Servicios: "Servicios de automatización, datos e IA — SardIA"
  - Nosotros: "Nosotros: consultoría de IA en Valls — SardIA"
  - Contacto: "Contacto y primera reunión sin compromiso — SardIA"
  - FAQ: "Preguntas frecuentes sobre IA y automatización — SardIA"
  - Todos traducidos en `i18n.js` (comprobado en el navegador en CAT, ES y EN).

### 7. Bajo — Fechas de modificación desfasadas — **corregido**

- Evidencia antes: `dateModified` "2026-08-26" en el JSON-LD de 4 páginas, mientras el sitemap decía 2026-12-02.
- Cambio: `dateModified` y `lastmod` del sitemap a 2026-12-07 en las 5 páginas tocadas.

### 8. Bajo — Los H1 son lemas, no respuestas

- Evidencia: portada `<h1>Domina las nuevas corrientes</h1>`; servicios `<h1>Del diagnóstico<br>a la arquitectura</h1>`.
- Efecto: el H1 no dice qué haces ni dónde. Además, con `<br>` algunos extractores juntan las palabras ("diagnósticoa").
- Arreglo: mantener el lema como frase visual y añadir el servicio y la ciudad en un texto cercano, o usar un espacio antes del `<br>`.
- Esfuerzo: 15 minutos. Estado: **pendiente**, es decisión de marca.

### 9. Bajo — Imágenes sin `width`/`height`

- Evidencia: ninguna de las `<img>` de las 7 páginas declara dimensiones.
- Efecto: pequeños saltos de maquetación al cargar (CLS), que afectan a Core Web Vitals.
- Esfuerzo: 30 minutos.

## Lo que ya está bien

- robots.txt permite el acceso a los 22 bots de IA del catálogo (`User-agent: * / Allow: /`) y declara el sitemap.
- El servidor responde 200 a GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot y Googlebot: no hay cortafuegos filtrando bots.
- Respuesta rápida: primer byte entre 0,16 s y 0,23 s; páginas de 20 a 64 KB.
- Todo el texto en castellano, los encabezados y los enlaces internos (23–27 por página) están en el HTML sin JavaScript. No hay pérdida entre la pasada A y la B en castellano.
- Datos estructurados válidos: `Organization`, `WebSite`, `FAQPage` con 6 preguntas, `Service` con catálogo de ofertas y `BreadcrumbList`.
- FAQ con `<details>`/`<summary>`, legible sin JavaScript.
- `www` y `http` redirigen en un solo salto a `https://sardia.es/`. Un canonical por página.
- `llms.txt` presente (de baja importancia: Google no lo usa).
- Archivos internos (`CLAUDE.md`, `.git`, `Dockerfile`) no son accesibles desde fuera.

## Limitaciones

- El catálogo de bots es del 26-08-2026. Como tu robots.txt permite todo, un bot nuevo tampoco quedaría bloqueado.
- No se ha verificado la presencia de SardIA en fuentes externas (Google Business Profile, directorios).
- Los cambios están en el código local; **no están publicados** hasta que se despliegue.

## Archivos modificados

Ronda 1: `index.html`, `servicios.html`, `nosotros.html`, `contacto.html`, `faq.html`, `assets/i18n.js`, `llms.txt`, `sitemap.xml`, `.dockerignore` (para que esta carpeta de auditorías no se publique).

Ronda 2: nuevas carpetas `ca/` y `en/` (generadas), `i18n/build.py` y `i18n/translations.json` (fuente, no se publican), `assets/i18n.js` reescrito, `assets/quiz.js` y `assets/form-contacto.js` (leen el idioma de la página), las 7 páginas en castellano (bloque `hreflang`), `sitemap.xml`, `llms.txt`, `.dockerignore`. Se han añadido 10 traducciones que faltaban (texto de Umami en privacidad, textos alternativos de servicios, fecha del aviso legal, etiqueta Email, descripción social de la FAQ).
