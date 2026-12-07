"""Generate the static Catalan (/ca/) and English (/en/) versions of the site.

The Spanish HTML pages in the project root are the source. Every visible text,
the title, the meta descriptions, the alt/aria-label/placeholder attributes and
the JSON-LD are translated with i18n/translations.json (key = Spanish text,
whitespace-normalised). The script also writes the hreflang block into every
page, Spanish ones included, and regenerates the <url> entries of sitemap.xml.

Run it after any copy change, from the project root:

    python i18n/build.py

Strings it cannot find in translations.json are listed at the end and stay in
Spanish in the generated pages: add them to translations.json and run it again.
"""
import html
import io
import json
import os
import re
import sys
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://sardia.es/"
PAGES = ["index.html", "servicios.html", "nosotros.html", "contacto.html",
         "faq.html", "aviso-legal.html", "privacidad.html"]
LANGS = ["ca", "en"]
HTMLLANG = {"es": "es", "ca": "ca", "en": "en"}
INLANG = {"es": "es-ES", "ca": "ca-ES", "en": "en-GB"}
OGLOCALE = {"es": "es_ES", "ca": "ca_ES", "en": "en_GB"}
SITEMAP_META = {  # changefreq, priority
    "index.html": ("monthly", "1.0"), "servicios.html": ("monthly", "0.9"),
    "nosotros.html": ("monthly", "0.7"), "contacto.html": ("yearly", "0.8"),
    "faq.html": ("monthly", "0.7"), "aviso-legal.html": ("yearly", "0.2"),
    "privacidad.html": ("yearly", "0.2"),
}
META_KEYS = ('name="description"', 'property="og:title"', 'property="og:description"',
             'name="twitter:title"', 'name="twitter:description"')

T = json.load(io.open(os.path.join(ROOT, "i18n", "translations.json"), encoding="utf-8"))
missing = {}


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


def tr(core, lang):
    e = T.get(core)
    return e.get(lang) if e else None


def url_for(page, lang):
    path = "" if page == "index.html" else page
    return SITE + ("" if lang == "es" else lang + "/") + path


def note_missing(core, page):
    if re.search(r"[A-Za-zÀ-ÿ]{3}", core) and "@" not in core and core not in ("SardIA",):
        missing.setdefault(core, set()).add(page)


# ---------- body text ----------
TOKEN = re.compile(r"(<!--.*?-->|<script\b.*?</script>|<style\b.*?</style>|<[^>]+>)", re.S | re.I)
ATTR = re.compile(r'(\s(?:alt|aria-label|placeholder)=")([^"]*)(")')


def translate_text(chunk, lang, page):
    raw = html.unescape(chunk)
    m = re.match(r"^(\s*)([\s\S]*?)(\s*)$", raw)
    core = norm(m.group(2))
    if not core:
        return chunk
    x = tr(core, lang)
    if x is None:
        note_missing(core, page)
        return chunk
    lead = re.match(r"^\s*", chunk).group(0)
    trail = re.search(r"\s*$", chunk).group(0)
    return lead + html.escape(x, quote=False) + trail


def translate_attrs(tag, lang, page):
    def sub(m):
        core = norm(html.unescape(m.group(2)))
        if not core:
            return m.group(0)
        x = tr(core, lang)
        if x is None:
            note_missing(core, page)
            return m.group(0)
        return m.group(1) + html.escape(x, quote=True) + m.group(3)
    return ATTR.sub(sub, tag)


def translate_inline_script(block, lang):
    if 'type="application/ld+json"' in block:
        return block

    def sub(m):
        x = tr(m.group(2), lang)
        return m.group(0) if x is None else m.group(1) + x.replace(m.group(1), "\\" + m.group(1)) + m.group(1)
    return re.sub(r"(['\"])([^'\"\n]{2,200})\1", sub, block)


def translate_body(body, lang, page):
    out = []
    for part in TOKEN.split(body):
        if not part:
            continue
        if part.startswith("<script") or part.startswith("<SCRIPT"):
            out.append(translate_inline_script(part, lang))
        elif part.startswith("<!--") or part.lower().startswith("<style"):
            out.append(part)
        elif part.startswith("<"):
            out.append(translate_attrs(part, lang, page))
        else:
            out.append(translate_text(part, lang, page))
    return "".join(out)


# ---------- JSON-LD ----------
PAGE_URLS = {url_for(p, "es"): p for p in PAGES}


def ld_transform(node, lang):
    if isinstance(node, dict):
        out = {}
        for k, v in node.items():
            if k == "inLanguage" and isinstance(v, str):
                out[k] = INLANG[lang]
            elif k in ("url", "item", "@id") and isinstance(v, str):
                base, _, frag = v.partition("#")
                if base in PAGE_URLS and frag not in ("organization", "website"):
                    out[k] = url_for(PAGE_URLS[base], lang) + ("#" + frag if frag else "")
                else:
                    out[k] = v
            else:
                out[k] = ld_transform(v, lang)
        return out
    if isinstance(node, list):
        return [ld_transform(v, lang) for v in node]
    if isinstance(node, str):
        x = tr(norm(node), lang)
        return node if x is None else x
    return node


def translate_jsonld(doc, lang):
    def sub(m):
        data = json.loads(m.group(2))
        return m.group(1) + "\n" + json.dumps(ld_transform(data, lang), ensure_ascii=False, indent=2) + "\n" + m.group(3)
    return re.sub(r'(<script type="application/ld\+json">)(.*?)(</script>)', sub, doc, flags=re.S)


# ---------- head ----------
def hreflang_block(page):
    lines = ['<link rel="alternate" hreflang="%s" href="%s">' % (l, url_for(page, l)) for l in ["es", "ca", "en"]]
    lines.append('<link rel="alternate" hreflang="x-default" href="%s">' % url_for(page, "es"))
    return "<!-- hreflang:start -->\n" + "\n".join(lines) + "\n<!-- hreflang:end -->"


def set_hreflang(doc, page):
    doc = re.sub(r"<!-- hreflang:start -->.*?<!-- hreflang:end -->\n?", "", doc, flags=re.S)
    canon = re.search(r'<link rel="canonical"[^>]*>\n?', doc)
    assert canon, page
    return doc[:canon.end()] + hreflang_block(page) + "\n" + doc[canon.end():]


def translate_head(head, lang, page):
    head = re.sub(r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="%s">' % url_for(page, lang), head)
    head = re.sub(r'(<meta property="og:url" content=")[^"]*(")', r"\g<1>%s\2" % url_for(page, lang), head)
    head = re.sub(r'(<meta property="og:locale" content=")[^"]*(")', r"\g<1>%s\2" % OGLOCALE[lang], head)

    def title(m):
        x = tr(norm(html.unescape(m.group(2))), lang)
        if x is None:
            note_missing(norm(m.group(2)), page)
            return m.group(0)
        return m.group(1) + html.escape(x, quote=False) + m.group(3)
    head = re.sub(r"(<title>)(.*?)(</title>)", title, head, flags=re.S)

    def meta(m):
        tag = m.group(0)
        if not any(k in tag for k in META_KEYS):
            return tag
        c = re.search(r'content="([^"]*)"', tag)
        core = norm(html.unescape(c.group(1)))
        x = tr(core, lang)
        if x is None:
            note_missing(core, page)
            return tag
        return tag[:c.start(1)] + html.escape(x, quote=True) + tag[c.end(1):]
    head = re.sub(r"<meta\b[^>]*>", meta, head)
    return translate_jsonld(head, lang)


def build_page(page, lang):
    src = io.open(os.path.join(ROOT, page), encoding="utf-8", newline="").read()
    doc = src.replace('<html lang="es"', '<html lang="%s"' % HTMLLANG[lang], 1)
    i = doc.index("</head>")
    doc = translate_head(doc[:i], lang, page) + translate_body(doc[i:], lang, page)
    # assets live at the site root: make every relative "assets/..." reference absolute
    doc = re.sub(r"""(["'(])assets/""", r"\1/assets/", doc)
    os.makedirs(os.path.join(ROOT, lang), exist_ok=True)
    io.open(os.path.join(ROOT, lang, page), "w", encoding="utf-8", newline="").write(doc)


def write_sitemap():
    today = date.today().isoformat()
    old = io.open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8").read()
    lastmod = dict(re.findall(r"<loc>([^<]+)</loc>\s*<lastmod>([^<]+)</lastmod>", old))
    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"',
           '        xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for page in PAGES:
        freq, prio = SITEMAP_META[page]
        for lang in ["es", "ca", "en"]:
            loc = url_for(page, lang)
            out.append("  <url>")
            out.append("    <loc>%s</loc>" % loc)
            out.append("    <lastmod>%s</lastmod>" % lastmod.get(loc, lastmod.get(url_for(page, "es"), today)))
            for l in ["es", "ca", "en"]:
                out.append('    <xhtml:link rel="alternate" hreflang="%s" href="%s"/>' % (l, url_for(page, l)))
            out.append('    <xhtml:link rel="alternate" hreflang="x-default" href="%s"/>' % url_for(page, "es"))
            out.append("    <changefreq>%s</changefreq>" % freq)
            out.append("    <priority>%s</priority>" % prio)
            out.append("  </url>")
    out.append("</urlset>")
    io.open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")


def main():
    for page in PAGES:
        path = os.path.join(ROOT, page)
        src = io.open(path, encoding="utf-8", newline="").read()
        new = set_hreflang(src, page)
        if new != src:
            io.open(path, "w", encoding="utf-8", newline="").write(new)
        for lang in LANGS:
            build_page(page, lang)
    write_sitemap()
    print("Built %d pages x %d languages." % (len(PAGES), len(LANGS)))
    if missing:
        print("\nNot in translations.json (left in Spanish):")
        for core, pages in sorted(missing.items()):
            print("  [%s] %s" % (", ".join(sorted(pages)), core[:120]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
