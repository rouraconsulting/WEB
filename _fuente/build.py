# -*- coding: utf-8 -*-
"""Genera la web de rouraconsulting.es.

Uso (desde la raíz del repositorio):
    python3 _fuente/build.py                       # web publicada (raíz, con sitemap, robots y feed)
    python3 _fuente/build.py --base /prueba/       # copia de prueba en /prueba/, con noindex y sin sitemap

El contenido (servicios, preguntas, legales) está en _fuente/contenido.py y los artículos en
_fuente/articulos.py. La web en inglés (/en/) es gemela de la castellana, página por página: su contenido
está en _fuente/ingles.py y PARES dice qué página es la gemela de cuál (selector ES/EN, hreflang y sitemap).
Si cambias un texto en castellano, cámbialo también en ingles.py. Estilos, script, fotos y fuentes: _fuente/web/.
"""
import argparse, datetime, html, json, os, re, shutil, sys

FUENTE = os.path.dirname(os.path.abspath(__file__))
HERE = os.path.join(FUENTE, "web")
ROOT = os.path.dirname(FUENTE)
sys.path.insert(0, FUENTE)
import contenido as B                  # noqa: E402
import ingles as E                     # noqa: E402
from articulos import ARTICULOS as TODOS_ES   # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--base", default="/")
ap.add_argument("--hoy", help="fecha AAAA-MM-DD para probar qué artículos programados estarían publicados ese día")
ARGS = ap.parse_args()
BASE = ARGS.base

# Publicación programada: un artículo solo aparece en la web (páginas, listados, sitemap, feed y selector ES/EN)
# a partir de su fecha, en hora de Madrid. GitHub Actions (.github/workflows/publicar.yml) regenera la web cada mañana.
from zoneinfo import ZoneInfo         # noqa: E402
HOY = datetime.date.fromisoformat(ARGS.hoy) if ARGS.hoy else datetime.datetime.now(ZoneInfo("Europe/Madrid")).date()
def publicados(lista):
    return sorted([a for a in lista if datetime.date.fromisoformat(a["date"]) <= HOY], key=lambda a: a["date"], reverse=True)
ARTICULOS = publicados(TODOS_ES)
E.ARTICLES = publicados(E.ARTICLES)
def relacionados(a, lista, n=2):
    """Los relacionados que ya estén publicados; si faltan, los más recientes."""
    by = {x["slug"]: x for x in lista}
    out = [by[s] for s in a["related"] if s in by]
    for x in lista:
        if len(out) >= n:
            break
        if x is not a and x not in out:
            out.append(x)
    return out[:n]
if not BASE.endswith("/"):
    BASE += "/"
PREVIEW = BASE != "/"
OUT = os.path.join(ROOT, BASE.strip("/")) if PREVIEW else ROOT
VER = "2026-12-24b"
A = BASE + "assets/rc/"
SITE, EMAIL, LINKEDIN = B.SITE, B.EMAIL, B.LINKEDIN
esc = html.escape
fecha_es = B.fecha_es

def u(p=""):
    return BASE + p.lstrip("/")

# Cada página en castellano y su gemela en inglés: selector ES/EN, hreflang y sitemap.
PARES = {"/": "/en/", "/servicios/": "/en/services/", "/checklist-art-30/": "/en/dora-article-30-checklist/", "/blog/": "/en/blog/",
         "/sobre/": "/en/about/", "/contacto/": "/en/contact/", "/aviso-legal.html": "/en/legal-notice/",
         "/privacidad.html": "/en/privacy/", "/cookies.html": "/en/cookies/"}
PARES.update({f"/blog/{a['es']}/": f"/en/blog/{a['slug']}/" for a in E.ARTICLES})
INVERSO = {v: k for k, v in PARES.items()}
_ACTUAL = {"path": "/"}       # lo fija head() para que header() y footer() sepan a qué gemela enlazar
def gemela(lang):
    """Enlace a la misma página en el otro idioma (o a la portada si no tiene gemela)."""
    p = _ACTUAL["path"]
    if lang == "es":
        return u(PARES.get(p, "/en/"))
    return u(INVERSO.get(p, "/"))

PAGE = re.compile(r"^(?:$|#|\?|servicios/|blog/|checklist-art-30/|sobre/|contacto/|en/(?!.*\.pdf)|aviso-legal\.html|privacidad\.html|cookies\.html)")
def fix(s):
    """En una copia de prueba, lleva los enlaces internos a esa copia (PDF y feed se quedan en la raíz)."""
    if not PREVIEW:
        return s
    def rep(m):
        p = m.group(1)
        if p.split("#")[0].endswith((".pdf", ".xml")) or not PAGE.match(p):
            return m.group(0)
        return f'href="{u(p)}"'
    return re.sub(r'href="/([^"]*)"', rep, s)

# ---------------------------------------------------------------- tipografía fina
# Se aplica al texto visible de cada página (nunca a atributos, <head>, scripts, <option> ni <textarea>):
#  · espacio duro entre una cifra y su palabra (2 semanas, 45 %, 30 min), tras «art.» y en ISO 27001, SOC 2…
#  · raya corta en los intervalos (2-3 → 2–3)
#  · palabras de una letra unidas a la siguiente (y, a, o, e, u) para que no queden colgando al final de línea
#  · siglas envueltas en <span class="ac"> para componerlas en versalitas dentro del texto en serif
NB = "\u00a0"
SKIP = re.compile(r"<(script|style|title|textarea|option|code|pre)\b", re.I)
ACRO = re.compile(r"(?<![\w&#/\-@.])([A-ZÁÉÍÓÚÑ]{2,})(s?)(?![\w\-])")
ACRO_NO = {"EN", "ES", "OK"}
VOID = {"br", "img", "input", "meta", "link", "hr", "source", "wbr", "area", "base", "col", "embed", "param", "track"}
AC_PARENTS = {"p", "li", "dd", "blockquote", "em", "mark", "td", "figcaption", "span", "small", "i"}
def _typo_text(t, acro_ok=True):
    t = re.sub(r"(?<=\d) ?- ?(?=\d)", "–", t)
    t = re.sub(r"\b([Aa]rt\.|p\.|núm\.|Nº|n\.º|§)\s+(?=\d)", lambda m: m.group(1) + NB, t)
    t = re.sub(r"\b(ISO|SOC|ISAE|RD|DR|UE|EU|IEC)\s+(?=[\d(])", lambda m: m.group(1) + NB, t)
    t = re.sub(r"(?<=\d)\s+(?=[a-záéíóúñ%€+]|h\b)", NB, t)
    t = re.sub(r"(^|[\s(«“])([yaoeuYAOEU])\s+(?=\S)", lambda m: m.group(1) + m.group(2) + NB, t)
    if not acro_ok:
        return t
    def acro(m):
        w = m.group(1)
        if w in ACRO_NO:
            return m.group(0)
        return f'<span class="ac">{w}{m.group(2)}</span>'
    return ACRO.sub(acro, t)

def typo(doc):
    """Las siglas solo se envuelven si el texto está directamente dentro de un elemento de lectura
    (p, li, dd, span…): así nunca se parten botones, <summary> ni otras cajas flex o grid."""
    parts = re.split(r"(<[^>]+>)", doc)
    out, body, skip, stack = [], False, None, []
    for p in parts:
        if p.startswith("<"):
            if not body and p.lower().startswith("<body"):
                body = True
            if skip:
                if re.match(rf"</{skip}\s*>", p, re.I):
                    skip = None
            else:
                m = SKIP.match(p)
                if m and not p.endswith("/>"):
                    skip = m.group(1).lower()
            tm = re.match(r"<(/?)([a-zA-Z][\w-]*)", p)
            if tm and body:
                name = tm.group(2).lower()
                if tm.group(1):
                    while stack and stack.pop() != name:
                        pass
                elif name not in VOID and not p.endswith("/>"):
                    stack.append(name)
            out.append(p)
        elif body and not skip and p.strip():
            parent = stack[-1] if stack else ""
            out.append(_typo_text(p, parent in AC_PARENTS and "svg" not in stack))
        else:
            out.append(p)
    return "".join(out)

def write(path, content):
    if path.endswith(".html") or path.endswith("/"):
        content = typo(content)
    full = os.path.join(OUT, path.lstrip("/"))
    if full.endswith("/"):
        full += "index.html"
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)

def booking(lang="es"):
    if B.BOOKING_URL:
        return B.BOOKING_URL
    return u("contacto/?motivo=llamada") if lang == "es" else u("en/contact/?motivo=llamada")

AR = '<span class="ar" aria-hidden="true">→</span>'

# ---------------------------------------------------------------- imágenes
FOTOS = json.load(open(os.path.join(HERE, "img", "fotos.json")))
for n in ("informe-p1", "informe-p3", "informe-p4", "checklist-p1", "checklist-p2", "checklist-en-p1", "checklist-en-p2"):
    FOTOS[n] = {"w": 1241, "h": 1754, "sizes": [900, 560]}

def img(name, alt, sizes="100vw", cls="", eager=False):
    f = FOTOS[name]
    sz = sorted(f["sizes"])
    srcset = ", ".join(f"{A}img/{name}-{s}.webp?v={VER} {s}w" for s in sz)
    w = sz[-1]; h = round(f["h"] * w / f["w"])
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    c = f' class="{cls}"' if cls else ""
    return f'<img src="{A}img/{name}-{w}.webp?v={VER}" srcset="{srcset}" sizes="{sizes}" width="{w}" height="{h}" alt="{esc(alt)}" {load} decoding="async"{c}>'

# ---------------------------------------------------------------- plantillas
def head(title, desc, path, lang="es", og_title=None, jsonld=None, og_type="website", noindex=False):
    _ACTUAL["path"] = path
    canonical = SITE + "/" + path.lstrip("/")
    ld = "".join('<script type="application/ld+json">' + json.dumps(b, ensure_ascii=False) + "</script>\n" for b in (jsonld or []))
    robots = '<meta name="robots" content="noindex">\n' if (PREVIEW or noindex) else ""
    alt = ""
    if not PREVIEW and (path in PARES or path in INVERSO):
        es_p = path if path in PARES else INVERSO[path]
        en_p = PARES[es_p]
        alt = (f'<link rel="alternate" hreflang="es" href="{SITE}{es_p}">\n<link rel="alternate" hreflang="en" href="{SITE}{en_p}">\n'
               f'<link rel="alternate" hreflang="x-default" href="{SITE}{es_p}">\n')
    feed_l = ('<link rel="alternate" type="application/rss+xml" title="Roura Consulting blog" href="/en/blog/feed.xml">' if lang == "en"
              else '<link rel="alternate" type="application/rss+xml" title="Blog de Roura Consulting" href="/blog/feed.xml">')
    og_img = SITE + ("/assets/img/og-image-en.png" if lang == "en" else "/assets/img/og-image.png")
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canonical}">
{alt}{robots}<script>document.documentElement.classList.add("js")</script>
<link rel="preload" href="{A}fonts/SchibstedGrotesk-VF.woff2?v=2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{A}fonts/SourceSerif4-VF.woff2?v=2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{A}rc.css?v={VER}">
<link rel="icon" href="/assets/img/favicon.ico" sizes="48x48">
<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/assets/img/apple-touch-icon-180.png">
<link rel="manifest" href="/site.webmanifest">
{feed_l}
<meta name="theme-color" content="#FFFFFF">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="Roura Consulting">
<meta property="og:title" content="{esc(og_title or title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{og_img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="{'en_GB' if lang == 'en' else 'es_ES'}">
<meta name="twitter:card" content="summary_large_image">
{ld}<script src="{A}rc.js?v={VER}" defer></script>
</head>
<body>
<a class="skip" href="#contenido">{'Skip to content' if lang == 'en' else 'Saltar al contenido'}</a>
"""

NAV_ES = [("Servicios", "servicios/"), ("Blog", "blog/"), ("Checklist", "checklist-art-30/"), ("Nosotros", "sobre/"), ("Contacto", "contacto/")]
NAV_EN = [("Services", "en/services/"), ("Blog", "en/blog/"), ("Checklist", "en/dora-article-30-checklist/"), ("About", "en/about/"), ("Contact", "en/contact/")]

def header(active="", lang="es", lang_href=None, progress=False):
    if lang == "en":
        links = ""
        for t, h in NAV_EN:
            cur = ' aria-current="page"' if active == h else ""
            links += f'<a href="{u(h)}"{cur}>{t}</a>'
        links += f'<a class="lang" href="{lang_href or gemela("en")}" hreflang="es" lang="es" title="Versión en español">ES</a>'
        links += f'<a class="btn btn-u btn-sm" href="{booking("en")}" data-track="click_booking">Book 30 min {AR}</a>'
        home, label, aria, home_l = u("en/"), "Menu", "Main", "Roura Consulting, home"
    else:
        links = ""
        for t, h in NAV_ES:
            cur = ' aria-current="page"' if active == h else ""
            links += f'<a href="{u(h)}"{cur}>{t}</a>'
        links += f'<a class="lang" href="{lang_href or gemela("es")}" hreflang="en" lang="en" title="English version">EN</a>'
        links += f'<a class="btn btn-u btn-sm" href="{booking()}" data-track="click_booking">Reserva 30 min {AR}</a>'
        home, label, aria, home_l = u(), "Menú", "Principal", "Roura Consulting, inicio"
    return f"""<header class="hd">
 <div class="wrap">
  <a class="brand" href="{home}" aria-label="{home_l}"><img src="/assets/img/roura-consulting-horizontal-color.svg" alt="Roura Consulting" width="150" height="28"></a>
  <button class="menu-btn" type="button" aria-expanded="false" aria-controls="menu"><span class="lbl">{label}</span><span class="bars" aria-hidden="true"><i></i><i></i></span></button>
  <nav class="nav" id="menu" aria-label="{aria}">{links}</nav>
 </div>{'<div class="progress" aria-hidden="true"><span></span></div>' if progress else ''}
</header>
<main id="contenido">
"""

def cookie_banner(lang="es"):
    if lang == "en":
        return f"""<div class="cookie" id="cookie-banner" role="dialog" aria-label="Cookies" hidden>
 <p><b>Cookies</b>We use Google Analytics cookies to learn how many people visit the site and which pages they find useful. They are only set if you accept. You can change your mind at any time under “Cookie settings”. <a href="{u('en/cookies/')}">More information</a>.</p>
 <div class="b"><button class="btn btn-ow" type="button" data-consent="denied">Reject</button><button class="btn btn-u" type="button" data-consent="granted">Accept</button></div>
</div>"""
    return f"""<div class="cookie" id="cookie-banner" role="dialog" aria-label="Cookies" hidden>
 <p><b>Cookies</b>Usamos cookies de Google Analytics para saber cuántas personas visitan la web y qué páginas les resultan útiles. Solo se activan si aceptas. Puedes cambiar de opinión cuando quieras en «Configurar cookies». <a href="{u('cookies.html')}">Más información</a>.</p>
 <div class="b"><button class="btn btn-ow" type="button" data-consent="denied">Rechazar</button><button class="btn btn-u" type="button" data-consent="granted">Aceptar</button></div>
</div>"""

def footer(lang="es", cta=True):
    year = B.TODAY.year
    if lang == "en":
        pre = ""
        if cta:
            pre = f"""<div class="ft-cta"><div class="wrap g12">
  <p class="k" style="grid-column:1/-1">Next step</p>
  <h2 class="h2">Received a DORA questionnaire or annex?</h2>
  <p class="lead">Tell us what you were asked for and the deadline. In 30 minutes you will know what to do first. Free and with no commitment.</p>
  <div class="btns"><a class="btn btn-w" href="{booking('en')}" data-track="click_booking">Book a 30-min call {AR}</a><a class="btn btn-ow" href="{u('en/contact/')}">Write to us</a></div>
  <ul class="ft-prom">
   <li><b>Reply within 2 working days</b><span>Always from hola@rouraconsulting.es, no middlemen.</span></li>
   <li><b>Fixed proposal within 48 hours</b><span>Scope, price and delivery date before we start.</span></li>
   <li><b>Confidentiality from day one</b><span>We sign an NDA before we see anything of yours.</span></li>
  </ul>
 </div></div>"""
        return f"""</main>
<footer class="ft on-dark">
{pre}<div class="ft-main"><div class="wrap">
  <div class="ft-tag"><p>On the supplier’s side.</p><img src="/assets/img/roura-consulting-horizontal-inverso.svg" alt="Roura Consulting" width="170" height="32" loading="lazy"></div>
  <div class="ft-cols">
   <div><h4>Services</h4><ul><li><a href="{u('en/services/#diagnostic')}">DORA Diagnostic</a></li><li><a href="{u('en/services/#kit')}">Questionnaire kit</a></li><li><a href="{u('en/services/#annex')}">DORA annex support</a></li><li><a href="{u('en/services/#grc')}">Fractional GRC</a></li></ul></div>
   <div><h4>Resources</h4><ul><li><a href="{u('en/blog/')}">Blog</a></li><li><a href="{u('en/dora-article-30-checklist/')}">Article 30 checklist</a></li><li><a href="/recursos/informe-de-muestra-diagnostico-dora.pdf" data-track="download_sample_report">Sample report (Spanish)</a></li><li><a href="{u('en/dora-article-30-checklist/#updates')}">Email updates</a></li></ul></div>
   <div><h4>Roura Consulting</h4><ul><li><a href="{u('en/about/')}">About</a></li><li><a href="{u('en/contact/')}">Contact</a></li><li><a href="{gemela('en')}" hreflang="es">Español</a></li><li><a href="{LINKEDIN}" rel="noopener">LinkedIn</a></li></ul></div>
   <div><h4>Write to us</h4><ul><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li>Madrid and Barcelona</li></ul></div>
  </div>
  <div class="ft-bot"><span>© {year} Roura Consulting · Madrid and Barcelona</span><span><a href="{u('en/legal-notice/')}">Legal notice</a><span class="sep">·</span><a href="{u('en/privacy/')}">Privacy</a><span class="sep">·</span><a href="{u('en/cookies/')}">Cookies</a><span class="sep">·</span><button class="linkbtn" type="button" data-cookie-settings>Cookie settings</button><span class="sep">·</span><a href="{u('en/legal-notice/#photos')}">Photo credits</a></span></div>
 </div></div>
</footer>
{cookie_banner("en")}
</body>
</html>
"""
    pre = ""
    if cta:
        pre = f"""<div class="ft-cta"><div class="wrap g12">
  <p class="k" style="grid-column:1/-1">Siguiente paso</p>
  <h2 class="h2">¿Te ha llegado un cuestionario o un anexo DORA?</h2>
  <p class="lead">Cuéntanos qué te han pedido y con qué plazo. En 30 minutos sabrás qué hacer primero. Sin coste y sin compromiso.</p>
  <div class="btns"><a class="btn btn-w" href="{booking()}" data-track="click_booking">Reserva una llamada de 30 min {AR}</a><a class="btn btn-ow" href="{u('contacto/')}">Escríbenos</a></div>
  <ul class="ft-prom">
   <li><b>Respuesta en 2 días laborables</b><span>Siempre desde hola@rouraconsulting.es, sin intermediarios.</span></li>
   <li><b>Propuesta cerrada en 48 horas</b><span>Alcance, precio y fecha de entrega antes de empezar.</span></li>
   <li><b>Confidencialidad desde el primer día</b><span>Firmamos un acuerdo de confidencialidad antes de ver nada tuyo.</span></li>
  </ul>
 </div></div>"""
    return f"""</main>
<footer class="ft on-dark">
{pre}<div class="ft-main"><div class="wrap">
  <div class="ft-tag"><p>Del lado del proveedor.</p><img src="/assets/img/roura-consulting-horizontal-inverso.svg" alt="Roura Consulting" width="170" height="32" loading="lazy"></div>
  <div class="ft-cols">
   <div><h4>Servicios</h4><ul><li><a href="{u('servicios/#diagnostico')}">Diagnóstico DORA</a></li><li><a href="{u('servicios/#kit')}">Kit de cuestionarios</a></li><li><a href="{u('servicios/#anexo')}">Apoyo en el anexo DORA</a></li><li><a href="{u('servicios/#grc')}">GRC a tiempo parcial</a></li></ul></div>
   <div><h4>Recursos</h4><ul><li><a href="{u('blog/')}">Blog</a></li><li><a href="{u('checklist-art-30/')}">Checklist del art. 30</a></li><li><a href="/recursos/informe-de-muestra-diagnostico-dora.pdf" data-track="download_sample_report">Informe de muestra</a></li><li><a href="{u('checklist-art-30/#novedades')}">Novedades por email</a></li></ul></div>
   <div><h4>Roura Consulting</h4><ul><li><a href="{u('sobre/')}">Nosotros</a></li><li><a href="{u('contacto/')}">Contacto</a></li><li><a href="{gemela('es')}" hreflang="en">English</a></li><li><a href="{LINKEDIN}" rel="noopener">LinkedIn</a></li></ul></div>
   <div><h4>Escríbenos</h4><ul><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li>Madrid y Barcelona</li></ul></div>
  </div>
  <div class="ft-bot"><span>© {year} Roura Consulting · Madrid y Barcelona</span><span><a href="{u('aviso-legal.html')}">Aviso legal</a><span class="sep">·</span><a href="{u('privacidad.html')}">Privacidad</a><span class="sep">·</span><a href="{u('cookies.html')}">Cookies</a><span class="sep">·</span><button class="linkbtn" type="button" data-cookie-settings>Configurar cookies</button><span class="sep">·</span><a href="{u('aviso-legal.html#fotos')}">Créditos de las fotos</a></span></div>
 </div></div>
</footer>
{cookie_banner("es")}
</body>
</html>
"""

def sh(label, title, n=None, lead=None, more=None, tid=None, h="h2"):
    num = f"<span>§{n}</span>" if n else ""
    idt = f' id="{tid}"' if tid else ""
    out = f'<header class="sh"><p class="sh-n">{num}{label}</p><{h} class="h2"{idt}>{title}</{h}>'
    if lead:
        out += f'<p class="lead">{lead}</p>'
    if more:
        out += f'<p class="sh-more">{more}</p>'
    return out + "</header>"

def crumbs(items, lang="es"):
    parts = []
    for t, h in items:
        parts.append(f'<a href="{h}">{esc(t)}</a>' if h else f'<span aria-current="page">{esc(t)}</span>')
    label = "Breadcrumb" if lang == "en" else "Migas de pan"
    return f'<nav class="crumbs" aria-label="{label}">' + '<span aria-hidden="true">/</span>'.join(parts) + "</nav>"

# ---------------------------------------------------------------- piezas compartidas
def form_novedades(origen, lang="es"):
    if lang == "en":
        return f"""<div class="form-wrap">
<form class="form" data-form="novedades" novalidate>
 <input type="hidden" name="origen" value="{esc(origen)}">
 <div class="hp" aria-hidden="true"><label>Leave empty <input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>
 <div class="two">
  <div class="field"><label for="n-nombre-{origen}">Name</label><input id="n-nombre-{origen}" type="text" name="nombre" autocomplete="name" required></div>
  <div class="field"><label for="n-email-{origen}">Work email</label><input id="n-email-{origen}" type="email" name="email" autocomplete="email" required></div>
 </div>
 <label class="check"><input type="checkbox" name="novedades" required> <span>I would like to receive DORA updates for suppliers by email (at most once a month). I can unsubscribe at any time.</span></label>
 <label class="check"><input type="checkbox" name="privacidad" required> <span>I have read the <a href="{u('en/privacy/')}">privacy policy</a>.</span></label>
 <div><button class="btn btn-u" type="submit">Sign me up</button></div>
 <p class="legal-mini">{fix(E.LEGAL_MINI)}</p>
</form>
<div class="form-msg" role="status" aria-live="polite"><h3></h3><p></p></div>
</div>"""
    return f"""<div class="form-wrap">
<form class="form" data-form="novedades" novalidate>
 <input type="hidden" name="origen" value="{esc(origen)}">
 <div class="hp" aria-hidden="true"><label>No rellenar <input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>
 <div class="two">
  <div class="field"><label for="n-nombre-{origen}">Nombre</label><input id="n-nombre-{origen}" type="text" name="nombre" autocomplete="name" required></div>
  <div class="field"><label for="n-email-{origen}">Email de trabajo</label><input id="n-email-{origen}" type="email" name="email" autocomplete="email" required></div>
 </div>
 <label class="check"><input type="checkbox" name="novedades" required> <span>Quiero recibir por email las novedades DORA para proveedores (como mucho una vez al mes). Puedo darme de baja cuando quiera.</span></label>
 <label class="check"><input type="checkbox" name="privacidad" required> <span>He leído la <a href="{u('privacidad.html')}">política de privacidad</a>.</span></label>
 <div><button class="btn btn-u" type="submit">Apúntame</button></div>
 <p class="legal-mini">{fix(B.LEGAL_MINI)}</p>
</form>
<div class="form-msg" role="status" aria-live="polite"><h3></h3><p></p></div>
</div>"""

# Portadas: cada artículo tiene su color fijo y un pequeño diagrama que dibuja su cifra.
CV_COLOR = {"dora-no-es-tu-reglamento": "", "funcion-esencial-o-importante": "t", "derechos-de-auditoria-dora": "n",
            "subcontratistas-dora": "", "registro-de-informacion-datos-proveedor": "n", "proveedores-criticos-dora-2027": "t",
            "ataque-redsys-preguntas-a-proveedores": "t", "registro-de-informacion-2027-calendario": "n",
            "responder-cuestionario-dora-proveedor": "", "incidentes-dora-plazos-proveedor": "t",
            "iso-27001-soc-2-dora-diferencias": "n", "dora-dos-anos-proveedores": "",
            "estrategia-de-salida-dora-proveedor": "t", "cyber-resilience-act-proveedores-banca": "n",
            "ia-producto-banca-ai-act-dora": "", "caida-nube-riesgo-concentracion-dora": "t"}

def _svg_vias():
    ys = (16, 56, 96, 136)
    s = "".join(f'<path class="l" d="M10 {y}H118L196 76"/><circle class="a" cx="10" cy="{y}" r="4"/>' for y in ys)
    return s + '<rect class="a" x="196" y="64" width="24" height="24"/><path class="l" d="M220 76H240"/>'

def _svg_clausulas():
    s = ""
    for i in range(15):
        r, c = divmod(i, 5)
        x, y = 20 + c * 42, 8 + r * 46
        s += f'<rect class="{"a" if i < 9 else "b"}" x="{x}" y="{y}" width="32" height="32"/>'
    return s

def _svg_auditorias():
    s = ""
    for row, marks in ((0, {5}), (1, {1, 3, 6, 8, 10})):
        y = 26 + row * 64
        for m in range(12):
            x = 6 + m * 19.5
            s += f'<rect class="{"a" if m in marks else "b"}" x="{x:.1f}" y="{y}" width="14" height="34"/>'
    return s + '<path class="b" d="M6 12H234M6 140H234"/>'

def _svg_subcontratas():
    s = '<rect class="a" x="104" y="4" width="32" height="24"/><path class="l" d="M120 28V44M40 44H200M40 44V58M120 44V58M200 44V58"/>'
    for x in (24, 104, 184):
        s += f'<rect class="{"a" if x == 104 else "b"}" x="{x}" y="58" width="32" height="22"/>'
    s += '<path class="l" d="M120 80V96M80 96H160M80 96V108M160 96V108"/>'
    s += '<rect class="b" x="66" y="108" width="28" height="20"/><rect class="b" x="146" y="108" width="28" height="20"/>'
    return s + '<path class="b dash" d="M94 118H146"/>'

def _svg_datos():
    s = ""
    for i, w in enumerate((92, 64, 118, 80, 104, 56)):
        y = 6 + i * 23
        s += f'<rect class="a" x="8" y="{y + 6}" width="38" height="8"/><rect class="b" x="60" y="{y}" width="172" height="20"/><rect class="a" x="66" y="{y + 6}" width="{w}" height="8"/>'
    return s

def _svg_criticos():
    s = ""
    for i in range(20):
        r, c = divmod(i, 5)
        cx, cy = 34 + c * 43, 18 + r * 38
        s += f'<circle class="{"a" if i < 19 else "b"}" cx="{cx}" cy="{cy}" r="13"/>'
    return s

def _svg_redsys():
    # cronología: robo (27–30 nov), detección (30 nov), aviso de las redes (9 dic), anuncio (14 dic), Banco de España (16 dic)
    s = '<path class="b" d="M6 96H234"/><rect class="a" x="6" y="88" width="38" height="16"/>'
    for x, cls in ((44, "a"), (128, "b"), (176, "a"), (196, "b")):
        s += f'<circle class="{cls}" cx="{x}" cy="96" r="6"/>'
    return s + '<path class="l dash" d="M44 96V40H176V88"/><path class="l" d="M44 40H176"/>'

def _svg_calendario():
    s = ""
    for i in range(12):
        r, c = divmod(i, 4)
        x, y = 12 + c * 56, 6 + r * 48
        s += f'<rect class="{"a" if i in (2, 3) else "b"}" x="{x}" y="{y}" width="46" height="38"/>'
    return s + '<path class="l" d="M12 140H58"/>'

def _svg_cuestionario():
    s = ""
    for i in range(40):
        r, c = divmod(i, 10)
        x, y = 6 + c * 23.5, 10 + r * 34
        s += f'<rect class="{"a" if (i * 7) % 10 < 7 else "b"}" x="{x:.1f}" y="{y}" width="17" height="24"/>'
    return s

def _svg_plazos():
    s = '<path class="b" d="M6 20V140"/>'
    for y, w in ((24, 20), (66, 84), (108, 226)):
        s += f'<rect class="a" x="6" y="{y}" width="{w}" height="22"/>'
    return s

def _svg_conjuntos():
    return '<circle class="b" cx="88" cy="75" r="62"/><circle class="a" cx="160" cy="75" r="62" opacity=".9"/><circle class="b" cx="88" cy="75" r="62"/>'

def _svg_dos_anos():
    s = ""
    for i in range(24):
        x = 6 + i * 9.6
        h = 30 + (i * 37) % 70 if i >= 12 else 18 + (i * 23) % 40
        s += f'<rect class="{"a" if i >= 12 else "b"}" x="{x:.1f}" y="{140 - h}" width="6" height="{h}"/>'
    return s + '<path class="b dash" d="M121 10V140"/>'

def _svg_salida():
    s = '<rect class="b" x="6" y="30" width="110" height="90"/><rect class="a" x="22" y="58" width="34" height="34"/>'
    return s + '<path class="l" d="M56 75H214M196 57L214 75L196 93"/><rect class="b dash" x="168" y="30" width="66" height="90"/>'

def _svg_cra():
    s = ""
    for i, (w, cls) in enumerate(((50, "a"), (120, "a"), (228, "b"))):
        s += f'<rect class="{cls}" x="6" y="{14 + i * 44}" width="{w}" height="30"/>'
    return s

def _svg_ia():
    pts = [(20, 30), (20, 75), (20, 120), (120, 20), (120, 60), (120, 100), (120, 140), (220, 75)]
    s = ""
    for a_ in pts[:3]:
        for b_ in pts[3:7]:
            s += f'<path class="b" d="M{a_[0]} {a_[1]}L{b_[0]} {b_[1]}"/>'
    for b_ in pts[3:7]:
        s += f'<path class="l" d="M{b_[0]} {b_[1]}L220 75"/>'
    return s + "".join(f'<circle class="a" cx="{x}" cy="{y}" r="7"/>' for x, y in pts)

def _svg_nube():
    s = ""
    for i, x in enumerate((6, 86, 166)):
        s += f'<rect class="{"b dash" if i == 1 else "a"}" x="{x}" y="40" width="68" height="68"/>'
    return s + '<path class="l" d="M6 128H234"/>'

CV_SVG = {"ataque-redsys-preguntas-a-proveedores": _svg_redsys, "registro-de-informacion-2027-calendario": _svg_calendario,
          "responder-cuestionario-dora-proveedor": _svg_cuestionario, "incidentes-dora-plazos-proveedor": _svg_plazos,
          "iso-27001-soc-2-dora-diferencias": _svg_conjuntos, "dora-dos-anos-proveedores": _svg_dos_anos,
          "estrategia-de-salida-dora-proveedor": _svg_salida, "cyber-resilience-act-proveedores-banca": _svg_cra,
          "ia-producto-banca-ai-act-dora": _svg_ia, "caida-nube-riesgo-concentracion-dora": _svg_nube,
          "dora-no-es-tu-reglamento": _svg_vias, "funcion-esencial-o-importante": _svg_clausulas,
          "derechos-de-auditoria-dora": _svg_auditorias, "subcontratistas-dora": _svg_subcontratas,
          "registro-de-informacion-datos-proveedor": _svg_datos, "proveedores-criticos-dora-2027": _svg_criticos}

def cover(a, i=0, big_cls=""):
    k = a.get("es", a["slug"])          # los artículos en inglés usan la portada de su gemelo
    c = CV_COLOR.get(k, "")
    fig = CV_SVG[k]() if k in CV_SVG else ""
    return (f'<div class="cv {c}" aria-hidden="true"><span class="k">{esc(a["category"])}</span>'
            f'<svg class="cv-d" viewBox="0 0 240 150" preserveAspectRatio="xMaxYMin meet" focusable="false">{fig}</svg>'
            f'<span class="big cif{big_cls}">{esc(a["big"])}</span></div>')

def _blog(a, lang):
    return u(("en/blog/" if lang == "en" else "blog/") + a["slug"] + "/")

def _meta(a, lang):
    if lang == "en":
        return f"{E.date_en(a['date'])} · {a['minutes']} min read"
    return f"{fecha_es(a['date'])} · {a['minutes']} min de lectura"

def post_card(a, i, lang="es"):
    return f"""<a class="pc" href="{_blog(a, lang)}">
 {cover(a, i)}
 <h3>{esc(a['card'])}</h3><p>{esc(a['desc'])}</p><p class="m">{_meta(a, lang)}</p>
</a>"""

def post_feature(a, i=0, lang="es"):
    return f"""<a class="pf" href="{_blog(a, lang)}">
 {cover(a, i)}
 <h3>{esc(a['card'])}</h3><p>{esc(a['desc'])}</p><p class="m">{esc(a['category'])} · {_meta(a, lang)}</p>
</a>"""

def post_list(arts, start=1, desc=False, lang="es"):
    out = ""
    for a in arts:
        d = f'<p class="d">{esc(a["desc"])}</p>' if desc else ""
        out += f"""<a href="{_blog(a, lang)}"><span class="n cif">{esc(a['big'])}</span><h3>{esc(a['card'])}</h3>{d}<span class="m">{esc(a['category'])} · {a['minutes']} min</span></a>"""
    return f'<div class="pl">{out}</div>'

def doc_es():
    return """<figure class="doc" aria-label="Ejemplo de cláusula de un anexo DORA revisada desde el lado del proveedor">
  <div class="doc-sheet">
   <p class="doc-head"><span><b>Anexo DORA</b> · borrador de tu cliente</span><span>p. 4</span></p>
   <p class="doc-art">Reglamento (UE) 2022/2554, art. 30.3</p>
   <p>e) el derecho a realizar un seguimiento continuo de la actuación del proveedor tercero de servicios de TIC […]:</p>
   <ol class="doc-l">
    <li><span class="i">i)</span><span><mark class="m1">derechos ilimitados de acceso, inspección y auditoría</mark> por la entidad financiera o un tercero designado […];<sup>1</sup></span></li>
    <li><span class="i">ii)</span><span>el derecho a pactar <mark class="m2">niveles de garantía alternativos</mark> si se ven afectados los derechos de otros clientes;<sup>2</sup></span></li>
    <li><span class="i">iii)</span><span>la obligación de que el proveedor tercero de servicios de TIC coopere plenamente durante las inspecciones […];</span></li>
    <li><span class="i">iv)</span><span>la obligación de proporcionar detalles sobre <mark class="m3">el alcance, los procedimientos que deben seguirse y la frecuencia</mark> […].<sup>3</sup></span></li>
   </ol>
  </div>
  <ol class="doc-notes" aria-label="Notas de la revisión">
   <li data-n="1">Obligatoria. No pidas que la quiten: no puede firmar sin ella.</li>
   <li data-n="2">Certificaciones, informes SOC 2 o ISAE 3000 y auditorías conjuntas (RD 2024/1773, art. 8).</li>
   <li data-n="3">Esto lo propones tú: preaviso, alcance, frecuencia y costes.</li>
  </ol>
  <figcaption>Ejemplo de revisión: lo que no se negocia y lo que conviene proponer.</figcaption>
 </figure>"""

def doc_en():
    return """<figure class="doc" aria-label="Sample DORA annex clause reviewed from the supplier side">
  <div class="doc-sheet">
   <p class="doc-head"><span><b>DORA annex</b> · your client’s draft</span><span>p. 4</span></p>
   <p class="doc-art">Regulation (EU) 2022/2554, Art. 30(3)</p>
   <p>(e) the right to monitor, on an ongoing basis, the ICT third-party service provider’s performance […]:</p>
   <ol class="doc-l">
    <li><span class="i">(i)</span><span><mark class="m1">unrestricted rights of access, inspection and audit</mark> by the financial entity […];<sup>1</sup></span></li>
    <li><span class="i">(ii)</span><span>the right to agree on <mark class="m2">alternative assurance levels</mark> if other clients’ rights are affected;<sup>2</sup></span></li>
    <li><span class="i">(iii)</span><span>the obligation of the ICT third-party service provider to fully cooperate during the onsite inspections […];</span></li>
    <li><span class="i">(iv)</span><span>the obligation to provide details on <mark class="m3">the scope, procedures to be followed and frequency</mark> […].<sup>3</sup></span></li>
   </ol>
  </div>
  <ol class="doc-notes" aria-label="Review notes">
   <li data-n="1">Mandatory. Don’t ask for it to be removed: they cannot sign without it.</li>
   <li data-n="2">Certifications, SOC 2 or ISAE 3000 reports and pooled audits (DR 2024/1773, Art. 8).</li>
   <li data-n="3">This is where you propose: notice, scope, frequency and costs.</li>
  </ol>
  <figcaption>Sample review: what is not negotiable and what you should propose.</figcaption>
 </figure>"""

def mesa(lang="es"):
    if lang == "en":
        a_k, a_t, b_k, b_t, t = "Their side of the table", "Entire teams dedicated to assessing their suppliers.", "Your side", "Usually nobody whose job is to prepare. That is where we come in.", "The two sides of the table"
    else:
        a_k, a_t, b_k, b_t, t = "Su lado de la mesa", "Equipos enteros dedicados a evaluar a sus proveedores.", "Tu lado", "Casi nunca hay nadie para prepararse. Ahí entramos nosotros.", "Los dos lados de la mesa"
    return f"""<section class="mesa" aria-label="{t}">
 <figure class="a">{img('mesa-su-lado', 'Mesa de reuniones vacía vista desde arriba' if lang == 'es' else 'Empty meeting table seen from above', '(max-width: 760px) 100vw, 50vw')}<figcaption><span class="k">{a_k}</span><p>{a_t}</p></figcaption></figure>
 <figure class="b">{img('mesa-tu-lado', 'Mesa de trabajo de un equipo tecnológico con portátiles, vista desde arriba' if lang == 'es' else 'A tech team’s desk with laptops, seen from above', '(max-width: 760px) 100vw, 50vw')}<figcaption><span class="k">{b_k}</span><p>{b_t}</p></figcaption></figure>
</section>"""

def cubre(lang="es"):
    if lang == "en":
        lab, items = "What we cover", [("Art. 28", "ICT third-party risk"), ("Art. 30", "Contract clauses"), ("Art. 28(3)", "Register of information"), ("DR 2025/532", "Subcontracting")]
    else:
        lab, items = "Lo que cubrimos", [("Art. 28", "Riesgo de terceros TIC"), ("Art. 30", "Cláusulas del contrato"), ("Art. 28.3", "Registro de información"), ("RD 2025/532", "Subcontratación")]
    lis = "".join(f"<li><b>{a}</b>{b}</li>" for a, b in items)
    return f'<div class="cubre"><div class="wrap"><p>{lab}</p><ul>{lis}</ul></div></div>'

GANTT_ES = [
    ("Llamada de encaje", "30 min, gratis. Qué te ha llegado y con qué plazo.", 1, 2, "30 min", "Día 1", ""),
    ("Propuesta", "Alcance, precio y fecha de entrega en 48 horas.", 2, 3, "48 h", "En 48 horas", "t"),
    ("Análisis", "Contratos, dos entrevistas y nuestro cuestionario.", 3, 12, "Contratos, 2 entrevistas y cuestionario", "Semanas 1–2", ""),
    ("Entrega", "Matriz de brechas, informe y plan a 90 días.", 12, 17, "Informe y plan a 90 días", "Semanas 2–3", ""),
    ("Seguimiento", "Revisión a los 30 días y dudas del banco resueltas.", 18, 21, "Revisión", "+30 días", "o"),
]
GANTT_EN = [
    ("Fit call", "30 min, free. What you received and the deadline.", 1, 2, "30 min", "Day 1", ""),
    ("Proposal", "Scope, price and delivery date within 48 hours.", 2, 3, "48 h", "Within 48 hours", "t"),
    ("Analysis", "Contracts, two interviews and our questionnaire.", 3, 12, "Contracts, 2 interviews, questionnaire", "Weeks 1–2", ""),
    ("Delivery", "Gap matrix, report and 90-day plan.", 12, 17, "Report and 90-day plan", "Weeks 2–3", ""),
    ("Follow-up", "30-day review and the bank’s follow-up questions answered.", 18, 21, "Review", "+30 days", "o"),
]
def gantt(rows, lang="es"):
    heads = ["Día 1", "Semana 1", "Semana 2", "Semana 3", "+30 días"] if lang == "es" else ["Day 1", "Week 1", "Week 2", "Week 3", "+30 days"]
    spans = [(1, 3), (3, 8), (8, 13), (13, 18), (18, 21)]
    hd = "".join(f'<span style="grid-column:{a}/{b}">{t}</span>' for t, (a, b) in zip(heads, spans))
    paso = "Paso" if lang == "es" else "Step"
    out = f'<div class="gantt"><div class="g-row g-head" aria-hidden="true"><div class="g-l">{paso}</div><div class="g-track">{hd}</div></div><ol class="g-list" aria-label="{"Calendario de un diagnóstico" if lang == "es" else "Timeline of a diagnostic"}">'
    LINES = "".join(f'<i class="gl" style="grid-column:{a}" aria-hidden="true"></i>' for a, _ in spans)
    for name, desc, a, b, lab, when, cls in rows:
        inside = (b - a) >= 3
        bar_cls = "g-bar" + (" in" if inside else "") + (f" {cls}" if cls else "")
        out += f"""<li class="g-row"><div class="g-l"><b>{name}</b><span>{desc}</span><span class="g-when">{when}</span></div><div class="g-track" aria-hidden="true">{LINES}<span class="{bar_cls}" style="grid-column:{a}/{b}"><em>{lab}</em></span></div></li>"""
    return out + "</ol></div>"

SVC_ES = [
    ("diagnostico", "Empieza aquí", "Diagnóstico DORA", "Sabes exactamente qué te va a pedir tu cliente, qué te falta y qué hacer primero.",
     ["Revisión de tus contratos frente al art. 30", "Cuestionario mapeado a DORA e ISO 27001", "Matriz de brechas priorizada", "Informe y plan de acción a 90 días"],
     "2–3", "semanas", "4–6 h de tu equipo"),
    ("kit", "Reutilizable", "Kit de cuestionarios y evidencias", "Responde una vez y reutilízalo con el siguiente banco.",
     ["Biblioteca de respuestas adaptada", "Políticas mínimas: seguridad, continuidad, incidentes, subcontratación y salida", "Índice de evidencias", "Ficha de datos para el registro de tu cliente"],
     "2–3", "semanas", "También en pack con el diagnóstico"),
    ("grc", "Continuo", "GRC a tiempo parcial", "Tu responsable externo de riesgo de terceros, sin contratar a nadie.",
     ["Cuestionarios y peticiones nuevas", "Evidencias siempre al día", "Acompañamiento en auditorías de tus clientes", "Informe trimestral para dirección"],
     "6+", "meses", "Hasta 10 h al mes"),
]
SVC_EN = [
    ("diagnostic", "Start here", "DORA Diagnostic", "Know exactly what your client will ask for, what you are missing and what to do first.",
     ["Review of your contracts against Article 30", "Questionnaire mapped to DORA and ISO 27001", "Prioritised gap matrix", "Report and 90-day action plan"],
     "2–3", "weeks", "4–6 h of your team’s time"),
    ("kit", "Reusable", "Questionnaire and evidence kit", "Answer once and reuse it with the next bank.",
     ["Tailored answer library", "Baseline policies: security, continuity, incidents, subcontracting and exit", "Evidence index", "Data sheet for your client’s register of information"],
     "2–3", "weeks", "Also as a bundle with the diagnostic"),
    ("grc", "Ongoing", "Fractional GRC", "Your external third-party risk lead, without a new hire.",
     ["New questionnaires and requests", "Evidence kept up to date", "Support during your clients’ audits", "Quarterly report for management"],
     "6+", "months", "Up to 10 h a month"),
]
def svc_ledger(items, lang="es"):
    rows = ""
    for n, (sid, tag, name, pitch, inc, num, unit, extra) in enumerate(items, 1):
        lis = "".join(f"<li>{esc(x)}</li>" for x in inc)
        first = " first" if n == 1 else ""
        if lang == "es":
            link = f'<a class="lk" href="{u("servicios/#" + sid)}">Detalle {AR}</a>'
        else:
            link = f'<a class="lk" href="{u("en/services/#" + sid)}">Details {AR}</a>'
        rows += f"""<article class="led{first}">
    <p class="led-n"><span class="cif">{n:02d}</span><span class="tag">{esc(tag)}</span></p>
    <div class="led-t"><h3>{esc(name)}</h3><p>{esc(pitch)}</p></div>
    <ul class="led-i">{lis}</ul>
    <p class="led-m"><span class="cif">{num}</span><span class="u">{unit}</span><span class="x">{esc(extra)}</span>{link}</p>
   </article>"""
    return f'<div class="ledger">{rows}</div>'

# ---------------------------------------------------------------- portada
def home():
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in B.FAQ]}
    faq_html = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in B.FAQ)
    out = head("Roura Consulting · DORA, desde el lado del proveedor",
               "Preparamos a proveedores tecnológicos para superar la due diligence DORA de bancos, aseguradoras y entidades de pago. Diagnóstico en 2–3 semanas y a precio cerrado.",
               "/", jsonld=[B.ORG, faq_ld], og_title="Pasa la due diligence DORA de tu cliente financiero")
    out += header("")
    inbox = [
        ("Departamento de compras", "Banco", "Un cuestionario de 200 preguntas", "Seguridad, continuidad, incidentes, subcontratación… y dos semanas de plazo.", "Plazo: 2 semanas", "servicios/#diagnostico", "Diagnóstico DORA"),
        ("Legal", "Aseguradora", "Un anexo DORA para firmar", "Cláusulas de auditoría, salida y asistencia en incidentes que te comprometen durante años.", "Para firmar", "blog/funcion-esencial-o-importante/", "¿9 cláusulas o 15?"),
        ("Riesgo de terceros", "Entidad de pago", "«Necesitamos estos datos para el registro»", "Tu identificador, tu servicio, tus países y tus subcontratistas, antes del viernes.", "Antes del viernes", "blog/registro-de-informacion-datos-proveedor/", "Los seis datos"),
        ("Auditoría", "Banco", "Un aviso de auditoría", "Derechos de acceso e inspección: cómo ordenarlos sin pasar el año recibiendo auditores.", "Aviso previo", "blog/derechos-de-auditoria-dora/", "Qué proponer"),
    ]
    inbox_html = "".join(f"""<li><a href="{u(h)}"><span class="from"><b>{esc(f)}</b><span class="sep"> · </span>{esc(o)}</span><span class="subj">{esc(s)}</span><span class="prev">{esc(p)}</span><span class="flag">{esc(fl)}</span><span class="go" aria-hidden="true">→</span><span class="go-t">{esc(g)}</span></a></li>""" for f, o, s, p, fl, h, g in inbox)
    out += f"""<section class="hero rise">
 <div class="wrap">
  <div class="hero-top"><span><span class="dot" aria-hidden="true"></span><b>Roura Consulting</b> · DORA, desde el lado del proveedor</span><span class="r">Madrid · Barcelona — castellano, català, English</span></div>
  <h1 class="h1">Pasa la due diligence<br class="d"> DORA de tu cliente<br class="d"> financiero<span class="u">.</span></h1>
  <div class="g12 hero-grid">
   <div class="hero-txt">
    <p class="lead">Preparamos a empresas SaaS, MSPs y proveedores tecnológicos para responder los cuestionarios, las auditorías y los anexos que les exigen bancos, aseguradoras y entidades de pago. Sin contratar a nadie de GRC, en semanas y a precio cerrado.</p>
    <div class="btns"><a class="btn btn-u" href="{booking()}" data-track="click_booking">Reserva una llamada de 30 min {AR}</a><a class="lk" href="{u('checklist-art-30/')}">Descarga la checklist del art. 30</a></div>
    <ul class="hero-facts"><li><b>2–3 semanas</b>de diagnóstico</li><li><b>Precio cerrado</b>en la propuesta</li><li><b>3 idiomas</b>castellano, catalán e inglés</li></ul>
   </div>
   <div class="hero-doc">{doc_es()}</div>
  </div>
 </div>
</section>
{mesa()}
{cubre()}

<section class="sec" id="problema">
 <div class="wrap">
  {sh("El problema", "DORA es del banco. El trabajo te llega a ti.", 1, "Desde enero de 2025, las entidades financieras de la UE responden ante su supervisor del riesgo de sus proveedores tecnológicos. Ese trabajo aterriza en tu bandeja de entrada de cuatro formas.")}
  <ol class="inbox">{inbox_html}</ol>
 </div>
</section>

<section class="sec bg-n" id="servicios">
 <div class="wrap">
  {sh("Servicios", "Paquetes cerrados. Sin facturar por horas.", 2, more=f'<a class="lk" href="{u("servicios/")}">Ver los servicios en detalle {AR}</a>')}
  {svc_ledger(SVC_ES)}
  <div class="svc-also"><p class="k">También</p><div class="ps">
   <p><b>Diagnóstico ampliado DORA + ISO 27001</b>El diagnóstico más el contraste con el Anexo A de ISO/IEC 27001:2022 y una hoja de ruta hacia la certificación. <a class="lk" href="{u('servicios/#ampliado')}">Ver</a></p>
   <p><b>Apoyo en el anexo DORA</b>Revisión operativa de las cláusulas y contrapropuestas viables. La redacción legal la hace un abogado aliado, que factura aparte. <a class="lk" href="{u('servicios/#anexo')}">Ver</a></p>
  </div></div>
 </div>
</section>

<section class="sec" id="como">
 <div class="wrap">
  {sh("Cómo trabajamos", "De la primera llamada al informe, en 2–3 semanas.", 3)}
  {gantt(GANTT_ES)}
 </div>
</section>

<section class="sec bg-n" id="informe">
 <div class="wrap">
  {sh("Lo que te llevas", "Un informe que tu dirección entiende y tu equipo puede ejecutar.", 4)}
  <div class="g12 rep">
   <div class="rep-txt">
    <p class="lead">Cada diagnóstico termina con una conclusión en una frase, las brechas ordenadas por prioridad y un plan a 90 días con responsable y fecha para cada acción.</p>
    <ul class="dash"><li>Cobertura por dominio frente a DORA y a lo que pedirá tu cliente</li><li>Las cláusulas que bloquean la firma del anexo, y qué contrapropuesta hacer</li><li>Esfuerzo estimado del plan, en días de trabajo interno</li></ul>
    <a class="btn btn-o" href="/recursos/informe-de-muestra-diagnostico-dora.pdf" data-track="download_sample_report">Ver un informe de muestra (PDF) {AR}</a>
   </div>
   <figure class="rep-fig"><span class="stamp">Ejemplo ficticio</span>{img('informe-p1', 'Página 1 del informe de muestra: resumen para dirección', '(max-width: 1020px) 80vw, 30vw', 'pg pg1')}{img('informe-p3', 'Página 3 del informe de muestra: resultado por dominio', '(max-width: 1020px) 70vw, 26vw', 'pg pg2')}</figure>
   <div class="kpis">
    <p class="kpis-h"><span>Del informe de muestra</span><span>Ejemplo SaaS, S.L. · empresa y datos ficticios</span></p>
    <div class="kp kp-cov"><p class="kp-l">Cobertura frente a DORA</p><p class="kp-v"><span class="cif">45&nbsp;%</span><span class="to">→</span><span class="cif">58&nbsp;%</span></p><div class="bar" aria-hidden="true"><span class="now" style="width:45%"></span><span class="next" style="left:45%;width:13%"></span><span class="mk" style="left:58%"></span></div><p class="kp-n">Hoy, y a los 30 días con las cinco primeras acciones.</p></div>
    <div class="kp"><p class="kp-l">Brechas de prioridad alta</p><p class="kp-v"><span class="cif">10</span></p><div class="sq" aria-hidden="true"><i style="--i:0"></i><i style="--i:1"></i><i style="--i:2"></i><i style="--i:3"></i><i style="--i:4"></i><i style="--i:5"></i><i style="--i:6"></i><i style="--i:7"></i><i style="--i:8"></i><i style="--i:9"></i></div><p class="kp-n">Sobre los 12 dominios revisados.</p></div>
    <div class="kp"><p class="kp-l">Trabajo interno en 90 días</p><p class="kp-v"><span class="cif">17</span><span class="un">días</span></p><div class="tk" aria-hidden="true"><i></i><i></i><i class="on" style="--i:0"></i><i></i><i></i><i></i><i></i><i class="on" style="--i:1"></i><i></i><i></i><i></i><i></i><i></i><i class="on" style="--i:2"></i><i></i><i></i><i></i><i></i><i class="on" style="--i:3"></i><i></i><i></i><i></i><i></i><i></i><i class="on" style="--i:4"></i><i></i><i></i><i></i><i></i><i class="on" style="--i:5"></i><i></i><i></i><i></i><i></i><i class="on" style="--i:6"></i><i></i><i></i><i></i><i></i><i></i><i class="on" style="--i:7"></i><i></i><i></i><i></i><i></i><i class="on" style="--i:8"></i><i></i><i></i><i></i><i></i><i class="on" style="--i:9"></i><i></i><i></i><i></i><i></i><i></i><i class="on" style="--i:10"></i><i></i><i></i><i></i><i></i><i class="on" style="--i:11"></i><i></i><i></i><i></i><i></i><i class="on" style="--i:12"></i><i></i><i></i><i></i><i></i><i></i><i class="on" style="--i:13"></i><i></i><i></i><i></i><i></i><i class="on" style="--i:14"></i><i></i><i></i><i></i><i></i><i></i><i class="on" style="--i:15"></i><i></i><i></i><i></i><i></i><i class="on" style="--i:16"></i><i></i></div><p class="kp-n">Dentro de un plan de 90 días de calendario.</p></div>
   </div>
  </div>
 </div>
</section>

<section class="why" id="por-que">
 <figure class="why-img">{img('criterio', 'Manos revisando un documento con un bolígrafo', '(max-width: 900px) 100vw, 42vw')}<figcaption>Lo que se mira no es el texto: es lo que lo sostiene.</figcaption></figure>
 <div class="why-body">
  {sh("Por qué Roura Consulting", "Sabemos lo que mira quien evalúa.", 5, "La diferencia entre una respuesta que cierra el tema y una que abre diez preguntas más no está en el texto, sino en el criterio.")}
  <dl class="crit">
   <div><dt><span class="cif">a</span>Criterio de evaluador</dt><dd>Experiencia en la evaluación de proveedores TIC dentro del sector financiero.</dd></div>
   <div><dt><span class="cif">b</span>Resultado, no horas</dt><dd>Alcance, plazo y precio cerrados antes de empezar.</dd></div>
   <div><dt><span class="cif">c</span>Proporcional</dt><dd>Lo que tu cliente te exige, bien hecho. Nada de burocracia que no vayas a usar.</dd></div>
   <div><dt><span class="cif">d</span>Neutral</dt><dd>Trabajamos con tu plataforma (Vanta, Drata u otra) o sin ninguna.</dd></div>
  </dl>
 </div>
</section>

<section class="sec" id="blog">
 <div class="wrap">
  {sh("Del blog", "Lo que nos preguntan los proveedores.", 6, more=f'<a class="lk" href="{u("blog/")}">Todos los artículos {AR}</a>')}
  <div class="posts-f">{post_feature(ARTICULOS[0])}{post_list(ARTICULOS[1:4])}</div>
 </div>
</section>

<section class="sec bg-n" id="quien">
 <div class="wrap">
  {sh("Quién está detrás", "Josep Roura", 7)}
  <div class="g12 who">
   <div class="who-q">
    <blockquote><p>«Casi nunca es la tecnología: es <em>cómo se responde, qué se evidencia y qué se propone.</em>»</p></blockquote>
    <div class="who-by"><img src="/assets/img/favicon.svg" alt="" width="52" height="52" loading="lazy"><p><b>Josep Roura</b><span>Fundador de Roura Consulting</span></p></div>
   </div>
   <div class="who-bio">
    <p>Especialista en riesgo de terceros TIC y DORA, con experiencia evaluando proveedores tecnológicos en el sector financiero. Graduado en Ingeniería de Redes de Telecomunicación (UPF).</p>
    <p>Fundé Roura Consulting para ayudar al otro lado de la mesa: a los proveedores que tienen que pasar esas evaluaciones. <a class="lk" href="{u('sobre/')}">Cómo trabajamos y con quién</a></p>
   </div>
  </div>
 </div>
</section>

<section class="sec bg-u" id="checklist">
 <div class="wrap g12 chk">
  <div class="chk-txt">
   <p class="k">§8 · Recurso gratuito · PDF de 4 páginas</p>
   <h2 class="h2">Checklist del art. 30 de DORA para proveedores</h2>
   <p class="lead">Las cláusulas que tu cliente financiero tiene que incluir en tu contrato, explicadas en lenguaje de proveedor, con lo que debes tener preparado para cada una.</p>
   <ul class="chk-inc"><li>Las 9 cláusulas obligatorias en todos los contratos</li><li>Las 6 adicionales si soportas funciones esenciales</li><li>Qué evidencia preparar para cada una</li><li>Autoevaluación en 15 minutos</li></ul>
   <div class="btns"><a class="btn btn-w" href="/checklist-art-30-dora-proveedores.pdf" download data-track="download_checklist">Descargar PDF {AR}</a><a class="lk" href="{u('checklist-art-30/')}">Qué incluye</a></div>
  </div>
  <div class="chk-fig">{img('checklist-p1', 'Portada de la checklist del art. 30 de DORA para proveedores', '(max-width: 1020px) 70vw, 30vw', 'pg pg1')}{img('checklist-p2', 'Página 2 de la checklist con las cláusulas explicadas', '(max-width: 1020px) 60vw, 24vw', 'pg pg2')}</div>
 </div>
</section>

<section class="sec" id="faq">
 <div class="wrap g12 faq">
  <div class="faq-h"><p class="sh-n"><span style="color:var(--u)">§9</span> Preguntas frecuentes</p><h2 class="h2">Lo que nos suelen preguntar</h2></div>
  <div class="faq-l">{faq_html}</div>
 </div>
</section>
"""
    out += footer()
    write("/index.html", out)

# ---------------------------------------------------------------- servicios
def servicios():
    S = B.SERVICIOS
    toc = "".join(f'<a href="#{s["id"]}">{esc(s["name"])}</a>' for s in S)
    bloques = ""
    for i, s in enumerate(S):
        inc = "".join(f"<li>{esc(x)}</li>" for x in s["incluye"])
        fig = ""
        if s["id"] == "anexo":
            fig = f'<figure class="sv-fig">{img("firma", "Mano firmando un contrato con pluma", "(max-width: 1020px) 100vw, 60vw")}</figure>'
        bloques += f"""<section class="sv" id="{s['id']}" aria-labelledby="t-{s['id']}">
   <div class="sv-top"><p class="k">{esc(s['tag'])}</p><span class="cif" aria-hidden="true">{i + 1:02d}</span></div>
   <h2 class="h2" id="t-{s['id']}">{esc(s['name'])}</h2>
   <p class="lead">{esc(s['pitch'])}</p>
   {fig}
   <div class="sv-g">
    <div><h3>Para quién</h3><p class="para">{esc(s['para'])}</p></div>
    <div><h3>Qué incluye</h3><ul class="dash">{inc}</ul></div>
    <dl class="spec"><div><dt>Plazo</dt><dd>{esc(s['plazo'])}</dd></div><div><dt>Dedicación</dt><dd>{esc(s['equipo'])}</dd></div><div><dt>A tener en cuenta</dt><dd>{esc(s['nota'])}</dd></div></dl>
   </div>
   <div class="btns"><a class="btn btn-u" href="{booking()}" data-track="click_booking">Hablemos 30 min {AR}</a></div>
  </section>
"""
    filas = "".join(f'<tr><td><a href="#{s["id"]}">{esc(s["name"])}</a></td><td>{esc(s["plazo"])}</td><td>{esc(s["equipo"])}</td></tr>' for s in S)
    ld = [{"@context": "https://schema.org", "@type": "OfferCatalog", "name": "Servicios de Roura Consulting", "itemListElement": [
        {"@type": "Offer", "itemOffered": {"@type": "Service", "name": s["name"], "description": s["pitch"], "provider": {"@id": SITE + "/#org"}}} for s in S]}]
    out = head("Servicios DORA para proveedores tecnológicos · Roura Consulting",
               "Diagnóstico DORA, kit de cuestionarios y evidencias, apoyo en el anexo DORA y GRC a tiempo parcial. Alcance y plazos claros para proveedores que venden a entidades financieras.",
               "/servicios/", jsonld=ld)
    out += header("servicios/")
    out += f"""<section class="ph">
 <div class="wrap g12">
  {crumbs([("Inicio", u()), ("Servicios", None)])}
  <p class="k">Servicios · 5 paquetes</p>
  <h1 class="h1">Paquetes cerrados para pasar la evaluación de tu cliente.</h1>
  <p class="lead">Precio, plazo y entregables definidos antes de empezar. Sin facturar por horas y sin sorpresas.</p>
 </div>
</section>
<figure class="band">{img('red-banda', 'Panel de conexiones de red con cables', '100vw', eager=False)}</figure>
<section class="sec">
 <div class="wrap g12 svp">
  <nav class="toc" aria-label="Servicios" data-spy><p>En esta página</p>{toc}<a href="#resumen">Resumen</a></nav>
  <div class="svp-body">
  {bloques}
  </div>
 </div>
</section>
<section class="sec bg-n" id="resumen">
 <div class="wrap">
  {sh("Resumen", "Todos los servicios de un vistazo.")}
  <div class="g12"><div style="grid-column:1/-1">
   <div class="tbl-wrap"><table class="tbl"><thead><tr><th scope="col">Servicio</th><th scope="col">Plazo</th><th scope="col">Dedicación</th></tr></thead><tbody>{filas}</tbody></table></div>
   <p class="note" style="margin-top:28px"><b>Lo que no hacemos:</b> no certificamos que «cumples DORA» (el regulado es tu cliente), no somos entidad de certificación ISO y no redactamos contratos: de la parte legal se encarga un abogado aliado. <b>Con quién no trabajamos:</b> entidades financieras como cliente directo.</p>
   <div class="btns" style="margin-top:28px"><a class="btn btn-o" href="/recursos/informe-de-muestra-diagnostico-dora.pdf" data-track="download_sample_report">Ver un informe de muestra (PDF) {AR}</a></div>
  </div></div>
 </div>
</section>
"""
    out += footer()
    write("/servicios/index.html", out)

# ---------------------------------------------------------------- checklist
def checklist():
    L = "abcdefghi"
    l2 = "".join(f"<li><i>{L[i]})</i><span>{esc(x)}</span></li>" for i, x in enumerate(B.ART30_2))
    l3 = "".join(f"<li><i>{L[i]})</i><span>{esc(x)}</span></li>" for i, x in enumerate(B.ART30_3))
    rel = [a for a in ARTICULOS if a["slug"] in ("funcion-esencial-o-importante", "derechos-de-auditoria-dora", "dora-no-es-tu-reglamento")]
    cards = "".join(post_card(a, i) for i, a in enumerate(rel))
    out = head("Checklist del art. 30 de DORA para proveedores (PDF gratis) · Roura Consulting",
               "Las 15 cláusulas que tu cliente financiero tiene que incluir en tu contrato según el art. 30 de DORA, explicadas para proveedores, con autoevaluación en 15 minutos. PDF gratuito.",
               "/checklist-art-30/")
    out += header("checklist-art-30/")
    out += f"""<section class="ph">
 <div class="wrap g12 ckh">
  {crumbs([("Inicio", u()), ("Recursos", None), ("Checklist del art. 30", None)])}
  <div class="ckh-t">
   <p class="k">Recurso gratuito · PDF de 4 páginas</p>
   <h1 class="h1" style="margin-top:18px">Checklist del art. 30 de DORA para proveedores</h1>
   <p class="lead">Las cláusulas que tu cliente financiero tiene que meter en tu contrato, explicadas en lenguaje de proveedor, con lo que debes tener preparado para cada una y una autoevaluación de 15 minutos.</p>
   <div class="btns" style="margin-top:32px"><a class="btn btn-u" href="/checklist-art-30-dora-proveedores.pdf" download data-track="download_checklist">Descargar PDF {AR}</a><a class="lk" href="/en/dora-article-30-checklist-suppliers.pdf" hreflang="en" data-track="download_checklist_en">English version</a></div>
  </div>
  <div class="ckh-f">{img('checklist-p1', 'Portada de la checklist del art. 30 de DORA para proveedores', '(max-width: 1020px) 80vw, 30vw', 'pg', eager=True)}</div>
 </div>
</section>
<section class="sec bg-n tight">
 <div class="wrap">
  {sh("Qué incluye", "Las 15 cláusulas, en dos bloques.", lead="Nueve van en cualquier contrato de servicios TIC. Seis más si tu servicio soporta una función esencial o importante de tu cliente.")}
  <div class="cl2">
   <div class="cl"><h2>Art. 30.2 · En todos los contratos TIC</h2><span class="k">9 cláusulas</span><ol>{l2}</ol></div>
   <div class="cl"><h2>Art. 30.3 · Si soportas funciones esenciales o importantes</h2><span class="k">6 cláusulas más</span><ol>{l3}</ol></div>
  </div>
 </div>
</section>
<section class="sec" id="novedades">
 <div class="wrap g12 news">
  <div class="news-t"><p class="k">Novedades DORA para proveedores</p><h2 class="h2" style="margin:16px 0 20px">Te avisamos cuando cambie algo que te afecte.</h2><p class="lead">Normas técnicas nuevas, cambios en lo que piden los supervisores y la checklist actualizada. Como mucho un email al mes, escrito para proveedores.</p></div>
  <div class="news-f">{form_novedades("checklist")}</div>
 </div>
</section>
<section class="sec bg-n">
 <div class="wrap">
  {sh("Para seguir leyendo", "Las cláusulas que más cuestan.", more=f'<a class="lk" href="{u("blog/")}">Todos los artículos {AR}</a>')}
  <div class="pgrid">{cards}</div>
 </div>
</section>
"""
    out += footer()
    write("/checklist-art-30/index.html", out)

# ---------------------------------------------------------------- nosotros
def sobre():
    out = head("Nosotros · Roura Consulting, del lado del proveedor",
               "Roura Consulting ayuda a proveedores tecnológicos a superar la evaluación DORA de sus clientes financieros. Quién está detrás, cómo trabajamos y con quién.",
               "/sobre/")
    out += header("sobre/")
    out += f"""<section class="ph">
 <div class="wrap g12">
  {crumbs([("Inicio", u()), ("Nosotros", None)])}
  <h1 class="h1">Del lado del proveedor<span style="color:var(--u)">.</span></h1>
  <p class="lead">Las entidades financieras tienen equipos enteros para evaluar a sus proveedores. Los proveedores, casi nunca tienen a nadie para prepararse. Roura Consulting existe para equilibrar esa mesa.</p>
 </div>
</section>
<section class="cities" aria-label="Madrid y Barcelona">
 <figure>{img('madrid', 'Edificio Metrópolis, en Madrid', '(max-width: 900px) 50vw, 42vw')}<figcaption>Madrid</figcaption></figure>
 <figure>{img('barcelona', 'Edificio modernista del Eixample, en Barcelona', '(max-width: 900px) 50vw, 33vw')}<figcaption>Barcelona</figcaption></figure>
 <div class="txt"><p class="big">Desde Madrid y Barcelona, para proveedores que venden a la UE.</p><p>Trabajamos en castellano, catalán e inglés, con proveedores de cualquier país que vendan a entidades financieras de la UE.</p></div>
</section>
<section class="sec" id="quien">
 <div class="wrap">
  {sh("Quién está detrás", "Josep Roura")}
  <div class="g12 who">
   <div class="who-q">
    <p class="lead" style="margin-bottom:34px">Especialista en riesgo de terceros TIC y DORA, con experiencia evaluando proveedores tecnológicos en el sector financiero. Graduado en Ingeniería de Redes de Telecomunicación (UPF).</p>
    <blockquote><p>«Desde dentro he visto qué separa una due diligence que se cierra en dos semanas de una que se alarga meses. Casi nunca es la tecnología: es <em>cómo se responde, qué se evidencia y qué se propone.</em> Eso es lo que llevamos a cada proveedor.»</p></blockquote>
    <div class="btns" style="margin-top:34px"><a class="btn btn-o" href="{LINKEDIN}" rel="noopener">Síguenos en LinkedIn {AR}</a></div>
   </div>
  </div>
 </div>
</section>
<section class="sec bg-n">
 <div class="wrap">
  {sh("Cómo trabajamos", "Seis compromisos que no cambian.")}
  <div class="g12"><ol class="rules6" style="grid-column:1/-1">
   <li><div><b>Nunca decimos que «cumples DORA».</b><span>La entidad regulada es tu cliente. Te preparamos para superar su evaluación, con respuestas y evidencias que se sostienen.</span></div></li>
   <li><div><b>Precio cerrado antes de empezar.</b><span>Alcance, plazo y precio por escrito. Si algo cambia, lo hablamos antes, no en la factura.</span></div></li>
   <li><div><b>Solo fuentes públicas.</b><span>Todo nuestro material sale del texto de DORA, sus normas técnicas, ISO 27001 y las guías de los supervisores. Y siempre decimos de dónde sale cada cosa.</span></div></li>
   <li><div><b>Confidencialidad desde el primer día.</b><span>Firmamos un acuerdo de confidencialidad antes de ver nada tuyo y trabajamos en tu propio espacio seguro.</span></div></li>
   <li><div><b>IA con criterio.</b><span>Usamos IA para entregar más rápido, solo con herramientas empresariales que no entrenan con tus datos. Todo lo que entregamos lo revisa un consultor.</span></div></li>
   <li><div><b>Neutrales.</b><span>No vendemos plataformas ni cobramos comisiones. Trabajamos con Vanta, Drata, cualquier otra herramienta o ninguna.</span></div></li>
  </ol></div>
 </div>
</section>
<section class="sec">
 <div class="wrap">
  {sh("Con quién trabajamos", "Proveedores tecnológicos que venden a entidades financieras.")}
  <div class="g12 withw">
   <div class="withw-t">
    <ul class="dash"><li>Empresas SaaS B2B y proveedores de tecnología para fintech, insurtech y regtech</li><li>MSPs, hosting y servicios gestionados</li><li>Consultoras y desarrolladoras IT</li><li>Proveedores de ciberseguridad</li></ul>
    <p class="note">Normalmente, de 10 a 250 personas y sin nadie dedicado a GRC. Trabajamos en castellano, catalán e inglés, desde Madrid y Barcelona, con proveedores de cualquier país que vendan a la UE. <b>No trabajamos para entidades financieras.</b></p>
   </div>
   <figure class="withw-img">{img('equipo', 'Equipo de una empresa tecnológica trabajando con portátiles', '(max-width: 900px) 100vw, 26vw')}</figure>
  </div>
 </div>
</section>
"""
    out += footer()
    write("/sobre/index.html", out)

# ---------------------------------------------------------------- contacto
def contacto():
    opt = lambda xs: '<option value="">Elige una opción</option>' + "".join(f"<option>{esc(x)}</option>" for x in xs)
    if B.BOOKING_URL:
        reserva = f'<div class="card u"><p class="k">30 minutos, gratis</p><h3>Reserva directamente</h3><p>Elige el hueco que te venga bien para una llamada de 30 minutos.</p><a class="btn btn-w btn-sm" href="{B.BOOKING_URL}" data-track="click_booking">Ver huecos libres {AR}</a></div>'
    else:
        reserva = '<div class="card u"><p class="k">30 minutos, gratis</p><h3>¿Prefieres una llamada?</h3><p>Marca «Quiero una llamada de 30 minutos» en el formulario y te proponemos dos horarios.</p></div>'
    out = head("Contacto · Roura Consulting", "Cuéntanos qué te ha pedido tu cliente financiero y con qué plazo. Respuesta en un máximo de 2 días laborables.", "/contacto/")
    out += header("contacto/")
    out += f"""<section class="ph">
 <div class="wrap g12">
  {crumbs([("Inicio", u()), ("Contacto", None)])}
  <h1 class="h1">Cuéntanos qué te ha llegado<span style="color:var(--u)">.</span></h1>
  <p class="lead">Un cuestionario, un anexo, una petición para el registro o un aviso de auditoría. Con el plazo y poco más, sabremos decirte por dónde empezar.</p>
 </div>
</section>
<section class="sec tight" style="padding-top:0">
 <div class="wrap g12 ct">
  <div class="ct-f form-wrap" style="border-top:2px solid var(--t);padding-top:32px">
   <form class="form" data-form="contacto" novalidate>
    <div class="hp" aria-hidden="true"><label>No rellenar <input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>
    <div class="two">
     <div class="field"><label for="c-nombre">Nombre</label><input id="c-nombre" type="text" name="nombre" autocomplete="name" required></div>
     <div class="field"><label for="c-email">Email de trabajo</label><input id="c-email" type="email" name="email" autocomplete="email" required></div>
    </div>
    <div class="two">
     <div class="field"><label for="c-empresa">Empresa</label><input id="c-empresa" type="text" name="empresa" autocomplete="organization" required></div>
     <div class="field"><label for="c-cargo">Cargo <span class="hint">(opcional)</span></label><input id="c-cargo" type="text" name="cargo" autocomplete="organization-title"></div>
    </div>
    <div class="field"><label for="c-tipo">Tu empresa es…</label><select id="c-tipo" name="tipo_empresa" required>{opt(B.TIPOS)}</select></div>
    <div class="two">
     <div class="field"><label for="c-necesidad">Qué necesitas</label><select id="c-necesidad" name="necesidad" required>{opt(B.NECESIDADES)}</select></div>
     <div class="field"><label for="c-plazo">Plazo</label><select id="c-plazo" name="plazo">{opt(B.PLAZOS)}</select></div>
    </div>
    <div class="field"><label for="c-mensaje">Cuéntanos un poco más <span class="hint">(opcional)</span></label><textarea id="c-mensaje" name="mensaje" placeholder="Qué te han enviado, quién es tu cliente (tipo de entidad, no hace falta el nombre) y para cuándo lo necesitan."></textarea></div>
    <label class="check"><input type="checkbox" name="llamada"> <span>Quiero una llamada de 30 minutos (gratis).</span></label>
    <label class="check"><input type="checkbox" name="novedades"> <span>Quiero recibir por email las novedades DORA para proveedores (como mucho una vez al mes).</span></label>
    <label class="check"><input type="checkbox" name="privacidad" required> <span>He leído la <a href="{u('privacidad.html')}">política de privacidad</a>.</span></label>
    <div><button class="btn btn-u" type="submit">Enviar</button></div>
    <p class="legal-mini">{fix(B.LEGAL_MINI)}</p>
   </form>
   <div class="form-msg" role="status" aria-live="polite"><h3></h3><p></p></div>
  </div>
  <aside class="ct-a">
   {img('escribe', 'Persona tomando notas con un bolígrafo', '(max-width: 1020px) 100vw, 30vw')}
   {reserva}
   <div class="card"><h3>Por correo</h3><p><a class="lk" href="mailto:{EMAIL}">{EMAIL}</a><br>Respondemos en un máximo de 2 días laborables.</p></div>
   <div class="card"><h3>Confidencialidad</h3><p>No hace falta que nos digas el nombre de tu cliente. Si seguimos adelante, firmamos un acuerdo de confidencialidad antes de ver ningún documento.</p></div>
  </aside>
 </div>
</section>
"""
    out += footer(cta=False)
    write("/contacto/index.html", out)

# ---------------------------------------------------------------- blog
def blog():
    ld = [{"@context": "https://schema.org", "@type": "Blog", "name": "Blog de Roura Consulting", "url": SITE + "/blog/", "inLanguage": "es",
           "blogPost": [{"@type": "BlogPosting", "headline": a["title"], "url": f"{SITE}/blog/{a['slug']}/", "datePublished": a["date"]} for a in ARTICULOS]}]
    out = head("Blog · DORA para proveedores tecnológicos · Roura Consulting",
               "Artículos prácticos sobre DORA para proveedores que venden a entidades financieras: cuestionarios, art. 30, registro de información, auditorías y subcontratación.",
               "/blog/", jsonld=ld)
    out += header("blog/")
    rest = "".join(post_card(a, i + 1) for i, a in enumerate(ARTICULOS[3:]))
    out += f"""<section class="ph">
 <div class="wrap g12">
  {crumbs([("Inicio", u()), ("Blog", None)])}
  <h1 class="h1">DORA, explicado para proveedores<span style="color:var(--u)">.</span></h1>
  <p class="lead">Lo que de verdad te van a pedir tus clientes financieros, con las fuentes enlazadas y sin jerga innecesaria.</p>
 </div>
</section>
<section class="sec tight" style="padding-top:0">
 <div class="wrap">
  <div class="posts-f" style="border-top:2px solid var(--t);padding-top:32px">{post_feature(ARTICULOS[0])}{post_list(ARTICULOS[1:3], desc=True)}</div>
  <div class="pgrid" style="margin-top:clamp(56px,7vw,96px)">{rest}</div>
 </div>
</section>
<section class="sec bg-n" id="novedades">
 <div class="wrap g12 news">
  <div class="news-t"><p class="k">Novedades por email</p><h2 class="h2" style="margin:16px 0 20px">Un email al mes, como mucho.</h2><p class="lead">Cuando salga algo que cambie tu trabajo con clientes financieros, te lo contamos en cinco minutos de lectura.</p></div>
  <div class="news-f">{form_novedades("blog")}</div>
 </div>
</section>
"""
    out += footer()
    write("/blog/index.html", out)

def slug(t):
    import unicodedata
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")[:60]

def articulo(a):
    rel = "".join(post_card(r, i) for i, r in enumerate(relacionados(a, ARTICULOS)))
    src = "".join(f'<li><a href="{x}" rel="noopener">{esc(t)}</a></li>' for t, x in a["sources"])
    body = fix(a["body"].strip())
    heads = []
    def add_id(m):
        txt = re.sub("<[^>]+>", "", m.group(1))
        i = slug(txt); heads.append((i, txt))
        return f'<h2 id="{i}">{m.group(1)}</h2>'
    body = re.sub(r"<h2>(.*?)</h2>", add_id, body)
    toc = "".join(f'<a href="#{i}">{esc(t)}</a>' for i, t in heads) + '<a href="#fuentes">Fuentes</a>'
    if a["cta"] == "checklist":
        cta_box = f'<div class="card u"><p class="k">Gratis</p><h3>Checklist del art. 30</h3><p>Las 15 cláusulas explicadas para proveedores, con autoevaluación en 15 minutos.</p><a class="btn btn-w btn-sm" href="/checklist-art-30-dora-proveedores.pdf" download data-track="download_checklist">Descargar PDF {AR}</a></div>'
    else:
        cta_box = f'<div class="card u"><p class="k">30 minutos, gratis</p><h3>¿Te ha llegado algo de esto?</h3><p>Cuéntanos qué te han pedido y con qué plazo. Sabrás qué hacer primero.</p><a class="btn btn-w btn-sm" href="{booking()}" data-track="click_booking">Reserva una llamada {AR}</a></div>'
    ld = [{"@context": "https://schema.org", "@type": "BlogPosting", "headline": a["title"], "description": a["desc"], "datePublished": a["date"], "dateModified": a["date"],
           "inLanguage": "es", "mainEntityOfPage": f"{SITE}/blog/{a['slug']}/", "image": SITE + "/assets/img/og-image.png",
           "author": {"@type": "Person", "name": "Josep Roura Fernández", "url": SITE + "/sobre/"}, "publisher": {"@id": SITE + "/#org"}},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "Inicio", "item": SITE + "/"},
              {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog/"},
              {"@type": "ListItem", "position": 3, "name": a["card"], "item": f"{SITE}/blog/{a['slug']}/"}]}]
    idx = ARTICULOS.index(a)
    out = head(f"{a['title']} · Roura Consulting", a["desc"], f"/blog/{a['slug']}/", jsonld=ld, og_type="article")
    out += header("blog/", progress=True)
    out += f"""<article>
<header class="ah">
 <div class="wrap g12">
  {crumbs([("Inicio", u()), ("Blog", u("blog/")), (a["category"], None)])}
  <p class="k" style="grid-column:1/-1">{esc(a['category'])}</p>
  <h1>{esc(a['title'])}</h1>
  <p class="lead">{esc(a['desc'])}</p>
  <p class="by"><img src="/assets/img/favicon.svg" alt="" width="40" height="40"><span><b>Josep Roura</b> · {fecha_es(a['date'])} · {a['minutes']} min de lectura</span></p>
 </div>
</header>
<div class="wrap"><div class="acv">{cover(a, idx)}</div></div>
<div class="wrap g12 ab" data-read style="padding-top:clamp(48px,6vw,88px)">
 <nav class="atoc" aria-label="En este artículo" data-spy><p>En este artículo</p>{toc}</nav>
 <div class="prose">
  {body}
  <div class="sources" id="fuentes"><h2>Fuentes</h2><ol>{src}</ol></div>
  <div class="author"><img src="/assets/img/favicon.svg" alt="" width="56" height="56"><p><b>Josep Roura</b> · Roura Consulting. Especialista en riesgo de terceros TIC y DORA. Este artículo es informativo y no sustituye al asesoramiento jurídico.</p></div>
 </div>
 <aside class="aside">
  {cta_box}
  <div class="card"><p class="k">Novedades DORA</p><h3>Un email al mes, como mucho</h3><p>Escrito para proveedores, solo cuando algo cambia.</p><a class="lk" href="{u('blog/#novedades')}">Apúntate {AR}</a></div>
 </aside>
</div>
</article>
<section class="sec bg-n">
 <div class="wrap">
  {sh("Sigue leyendo", "Relacionado.", more=f'<a class="lk" href="{u("blog/")}">Todos los artículos {AR}</a>')}
  <div class="pgrid two">{rel}</div>
 </div>
</section>
"""
    out += footer()
    write(f"/blog/{a['slug']}/index.html", out)

# ---------------------------------------------------------------- inglés (gemela de cada página en castellano)
INBOX_EN = [
    ("Procurement", "Bank", "A 200-question questionnaire", "Security, continuity, incidents, subcontracting… and two weeks to answer.", "Deadline: 2 weeks", "en/services/#diagnostic", "DORA Diagnostic"),
    ("Legal", "Insurer", "A DORA annex to sign", "Audit, exit and incident assistance clauses that bind you for years.", "To sign", "en/blog/critical-or-important-function/", "9 clauses or 15?"),
    ("Third-party risk", "Payment institution", "“We need this data for the register”", "Your identifier, your service, your countries and your subcontractors, by Friday.", "By Friday", "en/blog/register-of-information-supplier-data/", "The six data points"),
    ("Audit", "Bank", "An audit notice", "Rights of access and inspection: how to organise them without spending the year hosting auditors.", "Advance notice", "en/blog/dora-audit-rights/", "What to propose"),
]

def english():
    A_EN = E.ARTICLES
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": "en", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in E.FAQ]}
    faq_html = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in E.FAQ)
    inbox_html = "".join(f"""<li><a href="{u(h)}"><span class="from"><b>{esc(f)}</b><span class="sep"> · </span>{esc(o)}</span><span class="subj">{esc(s)}</span><span class="prev">{esc(p)}</span><span class="flag">{esc(fl)}</span><span class="go" aria-hidden="true">→</span><span class="go-t">{esc(g)}</span></a></li>""" for f, o, s, p, fl, h, g in INBOX_EN)
    out = head("Roura Consulting · DORA, from the supplier side",
               "We prepare technology suppliers to pass the DORA due diligence of banks, insurers and payment institutions. Diagnostic in 2–3 weeks at a fixed price.",
               "/en/", lang="en", jsonld=[B.ORG, faq_ld], og_title="Pass your financial client’s DORA due diligence")
    out += header(lang="en")
    out += f"""<section class="hero rise">
 <div class="wrap">
  <div class="hero-top"><span><span class="dot" aria-hidden="true"></span><b>Roura Consulting</b> · DORA, from the supplier side</span><span class="r">Madrid · Barcelona — English, castellano, català</span></div>
  <h1 class="h1">Pass your financial<br class="d"> client’s DORA<br class="d"> due diligence<span class="u">.</span></h1>
  <div class="g12 hero-grid">
   <div class="hero-txt">
    <p class="lead">We prepare SaaS companies, MSPs and technology suppliers to answer the questionnaires, audits and annexes that banks, insurers and payment institutions require of them. No GRC hire, in weeks and at a fixed price.</p>
    <div class="btns"><a class="btn btn-u" href="{booking('en')}" data-track="click_booking">Book a 30-min call {AR}</a><a class="lk" href="{u('en/dora-article-30-checklist/')}">Download the Article 30 checklist</a></div>
    <ul class="hero-facts"><li><b>2–3 weeks</b>diagnostic</li><li><b>Fixed price</b>in the proposal</li><li><b>3 languages</b>English, Spanish, Catalan</li></ul>
   </div>
   <div class="hero-doc">{doc_en()}</div>
  </div>
 </div>
</section>
{mesa("en")}
{cubre("en")}

<section class="sec" id="problem">
 <div class="wrap">
  {sh("The problem", "DORA belongs to the bank. The work lands on you.", 1, "Since January 2025, EU financial entities answer to their supervisor for the risk of their technology suppliers. That work lands in your inbox in four ways.")}
  <ol class="inbox">{inbox_html}</ol>
 </div>
</section>

<section class="sec bg-n" id="services">
 <div class="wrap">
  {sh("Services", "Fixed-scope packages. No hourly billing.", 2, more=f'<a class="lk" href="{u("en/services/")}">See the services in detail {AR}</a>')}
  {svc_ledger(SVC_EN, "en")}
  <div class="svc-also"><p class="k">Also</p><div class="ps">
   <p><b>Extended DORA + ISO 27001 Diagnostic</b>The diagnostic plus a check against Annex A of ISO/IEC 27001:2022 and a roadmap towards certification. <a class="lk" href="{u('en/services/#extended')}">See</a></p>
   <p><b>DORA annex support</b>An operational review of the clauses and workable counter-proposals. Legal drafting is done by a partner lawyer, who invoices separately. <a class="lk" href="{u('en/services/#annex')}">See</a></p>
  </div></div>
 </div>
</section>

<section class="sec" id="how">
 <div class="wrap">
  {sh("How we work", "From the first call to the report in 2–3 weeks.", 3)}
  {gantt(GANTT_EN, "en")}
 </div>
</section>

<section class="sec bg-n" id="report">
 <div class="wrap">
  {sh("What you get", "A report your management understands and your team can act on.", 4)}
  <div class="g12 rep">
   <div class="rep-txt">
    <p class="lead">Every diagnostic ends with a one-sentence conclusion, the gaps ranked by priority and a 90-day plan with an owner and a date for each action.</p>
    <ul class="dash"><li>Coverage by domain against DORA and against what your client will ask</li><li>The clauses that block the annex, and which counter-proposal to make</li><li>Estimated effort of the plan, in days of internal work</li></ul>
    <a class="btn btn-o" href="/recursos/informe-de-muestra-diagnostico-dora.pdf" data-track="download_sample_report">See a sample report (PDF, in Spanish) {AR}</a>
   </div>
   <figure class="rep-fig"><span class="stamp">Fictitious example</span>{img('informe-p1', 'Page 1 of the sample report: summary for management', '(max-width: 1020px) 80vw, 30vw', 'pg pg1')}{img('informe-p3', 'Page 3 of the sample report: results by domain', '(max-width: 1020px) 70vw, 26vw', 'pg pg2')}</figure>
   <div class="kpis">
    <p class="kpis-h"><span>From the sample report</span><span>Ejemplo SaaS, S.L. · fictitious company and data</span></p>
    <div class="kp kp-cov"><p class="kp-l">Coverage against DORA</p><p class="kp-v"><span class="cif">45%</span><span class="to">→</span><span class="cif">58%</span></p><div class="bar" aria-hidden="true"><span class="now" style="width:45%"></span><span class="next" style="left:45%;width:13%"></span><span class="mk" style="left:58%"></span></div><p class="kp-n">Today, and after 30 days with the first five actions.</p></div>
    <div class="kp"><p class="kp-l">High-priority gaps</p><p class="kp-v"><span class="cif">10</span></p><div class="sq" aria-hidden="true"><i style="--i:0"></i><i style="--i:1"></i><i style="--i:2"></i><i style="--i:3"></i><i style="--i:4"></i><i style="--i:5"></i><i style="--i:6"></i><i style="--i:7"></i><i style="--i:8"></i><i style="--i:9"></i></div><p class="kp-n">Across the 12 domains reviewed.</p></div>
    <div class="kp"><p class="kp-l">Internal work over 90 days</p><p class="kp-v"><span class="cif">17</span><span class="un">days</span></p><div class="tk" aria-hidden="true"><i></i><i></i><i class="on" style="--i:0"></i><i></i><i></i><i></i><i></i><i class="on" style="--i:1"></i><i></i><i></i><i></i><i></i><i></i><i class="on" style="--i:2"></i><i></i><i></i><i></i><i></i><i class="on" style="--i:3"></i><i></i><i></i><i></i><i></i><i></i><i class="on" style="--i:4"></i><i></i><i></i><i></i><i></i><i class="on" style="--i:5"></i><i></i><i></i><i></i><i></i><i class="on" style="--i:6"></i><i></i><i></i><i></i><i></i><i></i><i class="on" style="--i:7"></i><i></i><i></i><i></i><i></i><i class="on" style="--i:8"></i><i></i><i></i><i></i><i></i><i class="on" style="--i:9"></i><i></i><i></i><i></i><i></i><i></i><i class="on" style="--i:10"></i><i></i><i></i><i></i><i></i><i class="on" style="--i:11"></i><i></i><i></i><i></i><i></i><i class="on" style="--i:12"></i><i></i><i></i><i></i><i></i><i></i><i class="on" style="--i:13"></i><i></i><i></i><i></i><i></i><i class="on" style="--i:14"></i><i></i><i></i><i></i><i></i><i></i><i class="on" style="--i:15"></i><i></i><i></i><i></i><i></i><i class="on" style="--i:16"></i><i></i></div><p class="kp-n">Within a 90-calendar-day plan.</p></div>
   </div>
  </div>
 </div>
</section>
<section class="why" id="why">
 <figure class="why-img">{img('criterio', 'Hands reviewing a document with a pen', '(max-width: 900px) 100vw, 42vw')}<figcaption>What gets read is not the wording: it is what backs it up.</figcaption></figure>
 <div class="why-body">
  {sh("Why Roura Consulting", "We know what the assessor looks for.", 5, "The difference between an answer that closes the topic and one that opens ten more questions is not the wording. It is judgement.")}
  <dl class="crit">
   <div><dt><span class="cif">a</span>An assessor’s eye</dt><dd>Experience assessing ICT suppliers inside the financial sector.</dd></div>
   <div><dt><span class="cif">b</span>Outcomes, not hours</dt><dd>Scope, timeline and price agreed before we start.</dd></div>
   <div><dt><span class="cif">c</span>Proportionate</dt><dd>What your client requires, done well. No paperwork you will never use.</dd></div>
   <div><dt><span class="cif">d</span>Neutral</dt><dd>We work with your platform (Vanta, Drata or another) or with none.</dd></div>
  </dl>
 </div>
</section>

<section class="sec" id="blog">
 <div class="wrap">
  {sh("From the blog", "What suppliers ask us.", 6, more=f'<a class="lk" href="{u("en/blog/")}">All articles {AR}</a>')}
  <div class="posts-f">{post_feature(A_EN[0], lang="en")}{post_list(A_EN[1:4], lang="en")}</div>
 </div>
</section>

<section class="sec bg-n" id="who">
 <div class="wrap">
  {sh("Who is behind it", "Josep Roura", 7)}
  <div class="g12 who">
   <div class="who-q">
    <blockquote><p>“It is almost never the technology: it is <em>how you answer, what you evidence and what you propose.</em>”</p></blockquote>
    <div class="who-by"><img src="/assets/img/favicon.svg" alt="" width="52" height="52" loading="lazy"><p><b>Josep Roura</b><span>Founder, Roura Consulting</span></p></div>
   </div>
   <div class="who-bio">
    <p>ICT third-party risk and DORA specialist, with experience assessing technology suppliers in the financial sector. BEng in Telecommunication Network Engineering (Universitat Pompeu Fabra).</p>
    <p>I founded Roura Consulting to help the other side of the table: the suppliers who have to pass those assessments. <a class="lk" href="{u('en/about/')}">How we work and who with</a></p>
   </div>
  </div>
 </div>
</section>

<section class="sec bg-u" id="checklist">
 <div class="wrap g12 chk">
  <div class="chk-txt">
   <p class="k">§8 · Free resource · 4-page PDF</p>
   <h2 class="h2">DORA Article 30 checklist for suppliers</h2>
   <p class="lead">The clauses your financial client must include in your contract, explained from the supplier’s point of view, with what you should have ready for each one.</p>
   <ul class="chk-inc"><li>The 9 clauses required in every contract</li><li>The 6 extra ones if you support critical or important functions</li><li>What evidence to prepare for each</li><li>A 15-minute self-assessment</li></ul>
   <div class="btns"><a class="btn btn-w" href="/en/dora-article-30-checklist-suppliers.pdf" download data-track="download_checklist_en">Download PDF {AR}</a><a class="lk" href="{u('en/dora-article-30-checklist/')}">What is included</a></div>
  </div>
  <div class="chk-fig">{img('checklist-en-p1', 'Cover of the DORA Article 30 checklist for suppliers', '(max-width: 1020px) 70vw, 30vw', 'pg pg1')}{img('checklist-en-p2', 'Page 2 of the checklist with the clauses explained', '(max-width: 1020px) 60vw, 24vw', 'pg pg2')}</div>
 </div>
</section>

<section class="sec" id="faq">
 <div class="wrap g12 faq">
  <div class="faq-h"><p class="sh-n"><span style="color:var(--u)">§9</span> Frequently asked questions</p><h2 class="h2">What suppliers usually ask</h2></div>
  <div class="faq-l">{faq_html}</div>
 </div>
</section>
"""
    out += footer("en")
    write("/en/index.html", out)

def services_en():
    S = E.SERVICES
    toc = "".join(f'<a href="#{s["id"]}">{esc(s["name"])}</a>' for s in S)
    bloques = ""
    for i, s in enumerate(S):
        inc = "".join(f"<li>{esc(x)}</li>" for x in s["includes"])
        fig = ""
        if s["id"] == "annex":
            fig = f'<figure class="sv-fig">{img("firma", "Hand signing a contract with a fountain pen", "(max-width: 1020px) 100vw, 60vw")}</figure>'
        bloques += f"""<section class="sv" id="{s['id']}" aria-labelledby="t-{s['id']}">
   <div class="sv-top"><p class="k">{esc(s['tag'])}</p><span class="cif" aria-hidden="true">{i + 1:02d}</span></div>
   <h2 class="h2" id="t-{s['id']}">{esc(s['name'])}</h2>
   <p class="lead">{esc(s['pitch'])}</p>
   {fig}
   <div class="sv-g">
    <div><h3>Who it is for</h3><p class="para">{esc(s['para'])}</p></div>
    <div><h3>What is included</h3><ul class="dash">{inc}</ul></div>
    <dl class="spec"><div><dt>Timeline</dt><dd>{esc(s['time'])}</dd></div><div><dt>Your team’s time</dt><dd>{esc(s['team'])}</dd></div><div><dt>Good to know</dt><dd>{esc(s['note'])}</dd></div></dl>
   </div>
   <div class="btns"><a class="btn btn-u" href="{booking('en')}" data-track="click_booking">Let’s talk for 30 min {AR}</a></div>
  </section>
"""
    rows = "".join(f'<tr><td><a href="#{s["id"]}">{esc(s["name"])}</a></td><td>{esc(s["time"])}</td><td>{esc(s["team"])}</td></tr>' for s in S)
    ld = [{"@context": "https://schema.org", "@type": "OfferCatalog", "name": "Roura Consulting services", "itemListElement": [
        {"@type": "Offer", "itemOffered": {"@type": "Service", "name": s["name"], "description": s["pitch"], "provider": {"@id": SITE + "/#org"}}} for s in S]}]
    out = head("DORA services for technology suppliers · Roura Consulting",
               "DORA Diagnostic, questionnaire and evidence kit, DORA annex support and fractional GRC. Clear scope and timelines for suppliers selling to financial entities.",
               "/en/services/", lang="en", jsonld=ld)
    out += header("en/services/", lang="en")
    out += f"""<section class="ph">
 <div class="wrap g12">
  {crumbs([("Home", u("en/")), ("Services", None)], "en")}
  <p class="k">Services · 5 packages</p>
  <h1 class="h1">Fixed packages to pass your client’s assessment.</h1>
  <p class="lead">Price, timeline and deliverables defined before we start. No hourly billing and no surprises.</p>
 </div>
</section>
<figure class="band">{img('red-banda', 'Network patch panel with cables', '100vw', eager=False)}</figure>
<section class="sec">
 <div class="wrap g12 svp">
  <nav class="toc" aria-label="Services" data-spy><p>On this page</p>{toc}<a href="#summary">Summary</a></nav>
  <div class="svp-body">
  {bloques}
  </div>
 </div>
</section>
<section class="sec bg-n" id="summary">
 <div class="wrap">
  {sh("Summary", "All services at a glance.")}
  <div class="g12"><div style="grid-column:1/-1">
   <div class="tbl-wrap"><table class="tbl"><thead><tr><th scope="col">Service</th><th scope="col">Timeline</th><th scope="col">Your team’s time</th></tr></thead><tbody>{rows}</tbody></table></div>
   <p class="note" style="margin-top:28px"><b>What we do not do:</b> we do not certify that you “comply with DORA” (the regulated party is your client), we are not an ISO certification body and we do not draft contracts: a partner lawyer handles the legal side. <b>Who we do not work with:</b> financial entities as direct clients.</p>
   <div class="btns" style="margin-top:28px"><a class="btn btn-o" href="/recursos/informe-de-muestra-diagnostico-dora.pdf" data-track="download_sample_report">See a sample report (PDF, in Spanish) {AR}</a></div>
  </div></div>
 </div>
</section>
"""
    out += footer("en")
    write("/en/services/index.html", out)

def checklist_en():
    L = "abcdefghi"
    l2 = "".join(f"<li><i>({L[i]})</i><span>{esc(x)}</span></li>" for i, x in enumerate(E.ART30_2))
    l3 = "".join(f"<li><i>({L[i]})</i><span>{esc(x)}</span></li>" for i, x in enumerate(E.ART30_3))
    by = {a["slug"]: a for a in E.ARTICLES}
    rel = [by[s] for s in ("critical-or-important-function", "dora-audit-rights", "dora-is-not-your-regulation")]
    cards = "".join(post_card(a, i, "en") for i, a in enumerate(rel))
    out = head("DORA Article 30 checklist for suppliers (free PDF) · Roura Consulting",
               "The 15 clauses your financial client must include in your contract under DORA Article 30, explained for suppliers, with a 15-minute self-assessment. Free PDF.",
               "/en/dora-article-30-checklist/", lang="en")
    out += header("en/dora-article-30-checklist/", lang="en")
    out += f"""<section class="ph">
 <div class="wrap g12 ckh">
  {crumbs([("Home", u("en/")), ("Resources", None), ("Article 30 checklist", None)], "en")}
  <div class="ckh-t">
   <p class="k">Free resource · 4-page PDF</p>
   <h1 class="h1" style="margin-top:18px">DORA Article 30 checklist for suppliers</h1>
   <p class="lead">The clauses your financial client has to put in your contract, explained from the supplier’s point of view, with what you should have ready for each one and a 15-minute self-assessment.</p>
   <div class="btns" style="margin-top:32px"><a class="btn btn-u" href="/en/dora-article-30-checklist-suppliers.pdf" download data-track="download_checklist_en">Download PDF {AR}</a><a class="lk" href="/checklist-art-30-dora-proveedores.pdf" hreflang="es" data-track="download_checklist">Spanish version</a></div>
  </div>
  <div class="ckh-f">{img('checklist-en-p1', 'Cover of the DORA Article 30 checklist for suppliers', '(max-width: 1020px) 80vw, 30vw', 'pg', eager=True)}</div>
 </div>
</section>
<section class="sec bg-n tight">
 <div class="wrap">
  {sh("What is included", "The 15 clauses, in two blocks.", lead="Nine go into any contract for ICT services. Six more if your service supports a critical or important function of your client.")}
  <div class="cl2">
   <div class="cl"><h2>Article 30(2) · In every ICT contract</h2><span class="k">9 clauses</span><ol>{l2}</ol></div>
   <div class="cl"><h2>Article 30(3) · If you support critical or important functions</h2><span class="k">6 more clauses</span><ol>{l3}</ol></div>
  </div>
 </div>
</section>
<section class="sec" id="updates">
 <div class="wrap g12 news">
  <div class="news-t"><p class="k">DORA updates for suppliers</p><h2 class="h2" style="margin:16px 0 20px">We let you know when something changes that affects you.</h2><p class="lead">New technical standards, changes in what supervisors ask for and the updated checklist. At most one email a month, written for suppliers.</p></div>
  <div class="news-f">{form_novedades("checklist", "en")}</div>
 </div>
</section>
<section class="sec bg-n">
 <div class="wrap">
  {sh("Keep reading", "The clauses that take the most work.", more=f'<a class="lk" href="{u("en/blog/")}">All articles {AR}</a>')}
  <div class="pgrid">{cards}</div>
 </div>
</section>
"""
    out += footer("en")
    write("/en/dora-article-30-checklist/index.html", out)

def about_en():
    out = head("About · Roura Consulting, on the supplier’s side",
               "Roura Consulting helps technology suppliers pass the DORA assessment of their financial clients. Who is behind it, how we work and who we work with.",
               "/en/about/", lang="en")
    out += header("en/about/", lang="en")
    out += f"""<section class="ph">
 <div class="wrap g12">
  {crumbs([("Home", u("en/")), ("About", None)], "en")}
  <h1 class="h1">On the supplier’s side<span style="color:var(--u)">.</span></h1>
  <p class="lead">Financial entities have whole teams to assess their suppliers. Suppliers hardly ever have anyone to prepare. Roura Consulting exists to balance that table.</p>
 </div>
</section>
<section class="cities" aria-label="Madrid and Barcelona">
 <figure>{img('madrid', 'Metrópolis building in Madrid', '(max-width: 900px) 50vw, 42vw')}<figcaption>Madrid</figcaption></figure>
 <figure>{img('barcelona', 'Modernist building in the Eixample, Barcelona', '(max-width: 900px) 50vw, 33vw')}<figcaption>Barcelona</figcaption></figure>
 <div class="txt"><p class="big">From Madrid and Barcelona, for suppliers selling into the EU.</p><p>We work in English, Spanish and Catalan, with suppliers from any country that sell to EU financial entities.</p></div>
</section>
<section class="sec" id="who">
 <div class="wrap">
  {sh("Who is behind it", "Josep Roura")}
  <div class="g12 who">
   <div class="who-q">
    <p class="lead" style="margin-bottom:34px">ICT third-party risk and DORA specialist, with experience assessing technology suppliers in the financial sector. BEng in Telecommunication Network Engineering (Universitat Pompeu Fabra).</p>
    <blockquote><p>“From the inside I have seen what separates a due diligence that closes in two weeks from one that drags on for months. It is almost never the technology: it is <em>how you answer, what you evidence and what you propose.</em> That is what we bring to every supplier.”</p></blockquote>
    <div class="btns" style="margin-top:34px"><a class="btn btn-o" href="{LINKEDIN}" rel="noopener">Follow us on LinkedIn {AR}</a></div>
   </div>
  </div>
 </div>
</section>
<section class="sec bg-n">
 <div class="wrap">
  {sh("How we work", "Six commitments that do not change.")}
  <div class="g12"><ol class="rules6" style="grid-column:1/-1">
   <li><div><b>We never say you “comply with DORA”.</b><span>The regulated entity is your client. We prepare you to pass its assessment, with answers and evidence that hold up.</span></div></li>
   <li><div><b>A fixed price before we start.</b><span>Scope, timeline and price in writing. If anything changes, we talk about it first, not on the invoice.</span></div></li>
   <li><div><b>Public sources only.</b><span>All our material comes from the text of DORA, its technical standards, ISO 27001 and supervisors’ guidance. And we always say where each point comes from.</span></div></li>
   <li><div><b>Confidentiality from day one.</b><span>We sign an NDA before we see anything of yours and work in your own secure workspace.</span></div></li>
   <li><div><b>AI with judgement.</b><span>We use AI to deliver faster, only with enterprise tools that do not train on your data. A consultant reviews everything we deliver.</span></div></li>
   <li><div><b>Neutral.</b><span>We do not sell platforms or take commissions. We work with Vanta, Drata, any other tool or none.</span></div></li>
  </ol></div>
 </div>
</section>
<section class="sec">
 <div class="wrap">
  {sh("Who we work with", "Technology suppliers that sell to financial entities.")}
  <div class="g12 withw">
   <div class="withw-t">
    <ul class="dash"><li>B2B SaaS companies and technology providers for fintech, insurtech and regtech</li><li>MSPs, hosting and managed services</li><li>IT consultancies and software developers</li><li>Cybersecurity providers</li></ul>
    <p class="note">Usually 10 to 250 people, with nobody dedicated to GRC. We work in English, Spanish and Catalan, from Madrid and Barcelona, with suppliers from any country that sell into the EU. <b>We do not work for financial entities.</b></p>
   </div>
   <figure class="withw-img">{img('equipo', 'A technology company’s team working with laptops', '(max-width: 900px) 100vw, 26vw')}</figure>
  </div>
 </div>
</section>
"""
    out += footer("en")
    write("/en/about/index.html", out)

def contact_en():
    opt = lambda xs: '<option value="">Choose an option</option>' + "".join(f"<option>{esc(x)}</option>" for x in xs)
    if B.BOOKING_URL:
        reserva = f'<div class="card u"><p class="k">30 minutes, free</p><h3>Book directly</h3><p>Pick a slot that suits you for a 30-minute call.</p><a class="btn btn-w btn-sm" href="{B.BOOKING_URL}" data-track="click_booking">See free slots {AR}</a></div>'
    else:
        reserva = '<div class="card u"><p class="k">30 minutes, free</p><h3>Prefer a call?</h3><p>Tick “I would like a 30-minute call” in the form and we will suggest two time slots.</p></div>'
    out = head("Contact · Roura Consulting", "Tell us what your financial client has asked you for and the deadline. We reply within 2 working days at most.", "/en/contact/", lang="en")
    out += header("en/contact/", lang="en")
    out += f"""<section class="ph">
 <div class="wrap g12">
  {crumbs([("Home", u("en/")), ("Contact", None)], "en")}
  <h1 class="h1">Tell us what you have received<span style="color:var(--u)">.</span></h1>
  <p class="lead">A questionnaire, an annex, a request for register data or an audit notice. With the deadline and little else, we can tell you where to start.</p>
 </div>
</section>
<section class="sec tight" style="padding-top:0">
 <div class="wrap g12 ct">
  <div class="ct-f form-wrap" style="border-top:2px solid var(--t);padding-top:32px">
   <form class="form" data-form="contacto" novalidate>
    <div class="hp" aria-hidden="true"><label>Leave empty <input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>
    <div class="two">
     <div class="field"><label for="c-nombre">Name</label><input id="c-nombre" type="text" name="nombre" autocomplete="name" required></div>
     <div class="field"><label for="c-email">Work email</label><input id="c-email" type="email" name="email" autocomplete="email" required></div>
    </div>
    <div class="two">
     <div class="field"><label for="c-empresa">Company</label><input id="c-empresa" type="text" name="empresa" autocomplete="organization" required></div>
     <div class="field"><label for="c-cargo">Role <span class="hint">(optional)</span></label><input id="c-cargo" type="text" name="cargo" autocomplete="organization-title"></div>
    </div>
    <div class="field"><label for="c-tipo">Your company is…</label><select id="c-tipo" name="tipo_empresa" required>{opt(E.TYPES)}</select></div>
    <div class="two">
     <div class="field"><label for="c-necesidad">What you need</label><select id="c-necesidad" name="necesidad" required>{opt(E.NEEDS)}</select></div>
     <div class="field"><label for="c-plazo">Deadline</label><select id="c-plazo" name="plazo">{opt(E.DEADLINES)}</select></div>
    </div>
    <div class="field"><label for="c-mensaje">Tell us a bit more <span class="hint">(optional)</span></label><textarea id="c-mensaje" name="mensaje" placeholder="What you were sent, who your client is (type of entity, no name needed) and when they need it."></textarea></div>
    <label class="check"><input type="checkbox" name="llamada"> <span>I would like a 30-minute call (free).</span></label>
    <label class="check"><input type="checkbox" name="novedades"> <span>I would like to receive DORA updates for suppliers by email (at most once a month).</span></label>
    <label class="check"><input type="checkbox" name="privacidad" required> <span>I have read the <a href="{u('en/privacy/')}">privacy policy</a>.</span></label>
    <div><button class="btn btn-u" type="submit">Send</button></div>
    <p class="legal-mini">{fix(E.LEGAL_MINI)}</p>
   </form>
   <div class="form-msg" role="status" aria-live="polite"><h3></h3><p></p></div>
  </div>
  <aside class="ct-a">
   {img('escribe', 'Person taking notes with a pen', '(max-width: 1020px) 100vw, 30vw')}
   {reserva}
   <div class="card"><h3>By email</h3><p><a class="lk" href="mailto:{EMAIL}">{EMAIL}</a><br>We reply within 2 working days at most.</p></div>
   <div class="card"><h3>Confidentiality</h3><p>You do not need to tell us your client’s name. If we go ahead, we sign an NDA before we see any document.</p></div>
  </aside>
 </div>
</section>
"""
    out += footer("en", cta=False)
    write("/en/contact/index.html", out)

def blog_en():
    A_EN = E.ARTICLES
    ld = [{"@context": "https://schema.org", "@type": "Blog", "name": "Roura Consulting blog", "url": SITE + "/en/blog/", "inLanguage": "en",
           "blogPost": [{"@type": "BlogPosting", "headline": a["title"], "url": f"{SITE}/en/blog/{a['slug']}/", "datePublished": a["date"]} for a in A_EN]}]
    out = head("Blog · DORA for technology suppliers · Roura Consulting",
               "Practical articles on DORA for suppliers selling to financial entities: questionnaires, Article 30, the register of information, audits and subcontracting.",
               "/en/blog/", lang="en", jsonld=ld)
    out += header("en/blog/", lang="en")
    rest = "".join(post_card(a, i + 1, "en") for i, a in enumerate(A_EN[3:]))
    out += f"""<section class="ph">
 <div class="wrap g12">
  {crumbs([("Home", u("en/")), ("Blog", None)], "en")}
  <h1 class="h1">DORA, explained for suppliers<span style="color:var(--u)">.</span></h1>
  <p class="lead">What your financial clients will really ask you for, with the sources linked and no unnecessary jargon.</p>
 </div>
</section>
<section class="sec tight" style="padding-top:0">
 <div class="wrap">
  <div class="posts-f" style="border-top:2px solid var(--t);padding-top:32px">{post_feature(A_EN[0], lang="en")}{post_list(A_EN[1:3], desc=True, lang="en")}</div>
  <div class="pgrid" style="margin-top:clamp(56px,7vw,96px)">{rest}</div>
 </div>
</section>
<section class="sec bg-n" id="updates">
 <div class="wrap g12 news">
  <div class="news-t"><p class="k">Email updates</p><h2 class="h2" style="margin:16px 0 20px">One email a month, at most.</h2><p class="lead">When something comes out that changes your work with financial clients, we explain it in a five-minute read.</p></div>
  <div class="news-f">{form_novedades("blog", "en")}</div>
 </div>
</section>
"""
    out += footer("en")
    write("/en/blog/index.html", out)

def article_en(a):
    rel = "".join(post_card(r, i, "en") for i, r in enumerate(relacionados(a, E.ARTICLES)))
    src = "".join(f'<li><a href="{x}" rel="noopener">{esc(t)}</a></li>' for t, x in a["sources"])
    body = fix(a["body"].strip())
    heads = []
    def add_id(m):
        txt = re.sub("<[^>]+>", "", m.group(1))
        i = slug(txt); heads.append((i, txt))
        return f'<h2 id="{i}">{m.group(1)}</h2>'
    body = re.sub(r"<h2>(.*?)</h2>", add_id, body)
    toc = "".join(f'<a href="#{i}">{esc(t)}</a>' for i, t in heads) + '<a href="#sources">Sources</a>'
    if a["cta"] == "checklist":
        cta_box = f'<div class="card u"><p class="k">Free</p><h3>Article 30 checklist</h3><p>The 15 clauses explained for suppliers, with a 15-minute self-assessment.</p><a class="btn btn-w btn-sm" href="/en/dora-article-30-checklist-suppliers.pdf" download data-track="download_checklist_en">Download PDF {AR}</a></div>'
    else:
        cta_box = f'<div class="card u"><p class="k">30 minutes, free</p><h3>Received any of this?</h3><p>Tell us what you were asked for and the deadline. You will know what to do first.</p><a class="btn btn-w btn-sm" href="{booking("en")}" data-track="click_booking">Book a call {AR}</a></div>'
    ld = [{"@context": "https://schema.org", "@type": "BlogPosting", "headline": a["title"], "description": a["desc"], "datePublished": a["date"], "dateModified": a["date"],
           "inLanguage": "en", "mainEntityOfPage": f"{SITE}/en/blog/{a['slug']}/", "image": SITE + "/assets/img/og-image-en.png",
           "author": {"@type": "Person", "name": "Josep Roura Fernández", "url": SITE + "/en/about/"}, "publisher": {"@id": SITE + "/#org"}},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/en/"},
              {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/en/blog/"},
              {"@type": "ListItem", "position": 3, "name": a["card"], "item": f"{SITE}/en/blog/{a['slug']}/"}]}]
    idx = E.ARTICLES.index(a)
    out = head(f"{a['title']} · Roura Consulting", a["desc"], f"/en/blog/{a['slug']}/", lang="en", jsonld=ld, og_type="article")
    out += header("en/blog/", lang="en", progress=True)
    out += f"""<article>
<header class="ah">
 <div class="wrap g12">
  {crumbs([("Home", u("en/")), ("Blog", u("en/blog/")), (a["category"], None)], "en")}
  <p class="k" style="grid-column:1/-1">{esc(a['category'])}</p>
  <h1>{esc(a['title'])}</h1>
  <p class="lead">{esc(a['desc'])}</p>
  <p class="by"><img src="/assets/img/favicon.svg" alt="" width="40" height="40"><span><b>Josep Roura</b> · {_meta(a, "en")}</span></p>
 </div>
</header>
<div class="wrap"><div class="acv">{cover(a, idx)}</div></div>
<div class="wrap g12 ab" data-read style="padding-top:clamp(48px,6vw,88px)">
 <nav class="atoc" aria-label="In this article" data-spy><p>In this article</p>{toc}</nav>
 <div class="prose">
  {body}
  <div class="sources" id="sources"><h2>Sources</h2><ol>{src}</ol></div>
  <div class="author"><img src="/assets/img/favicon.svg" alt="" width="56" height="56"><p><b>Josep Roura</b> · Roura Consulting. ICT third-party risk and DORA specialist. This article is for information only and is not legal advice.</p></div>
 </div>
 <aside class="aside">
  {cta_box}
  <div class="card"><p class="k">DORA updates</p><h3>One email a month, at most</h3><p>Written for suppliers, only when something changes.</p><a class="lk" href="{u('en/blog/#updates')}">Sign up {AR}</a></div>
 </aside>
</div>
</article>
<section class="sec bg-n">
 <div class="wrap">
  {sh("Keep reading", "Related.", more=f'<a class="lk" href="{u("en/blog/")}">All articles {AR}</a>')}
  <div class="pgrid two">{rel}</div>
 </div>
</section>
"""
    out += footer("en")
    write(f"/en/blog/{a['slug']}/index.html", out)

def legales_en():
    for path, es_path, title, desc, body in E.LEGAL:
        if path == "/en/legal-notice/":
            lis = "".join(f'<li>{esc(t)}: <a href="{x}" rel="noopener">{esc(n)}</a></li>' for t, n, x in E.PHOTO_CREDITS)
            body += f"""
<h2 id="photos">7. Photographs</h2><p>The photographs on this site come from <a href="https://unsplash.com" rel="noopener">Unsplash</a> and are used under the <a href="https://unsplash.com/license" rel="noopener">Unsplash licence</a>, which allows commercial use. We have converted them to the brand colours. Photographers:</p><ul>{lis}</ul>"""
        out = head(f"{title} · Roura Consulting", desc, path, lang="en", noindex=True)
        out += header(lang="en")
        out += f"""<section class="ph">
 <div class="wrap g12">
  {crumbs([("Home", u("en/")), (title, None)], "en")}
  <h1 class="h1">{esc(title)}</h1>
  <p class="k" style="grid-column:4/12">Last updated: {E.date_en(B.TODAY.isoformat())}</p>
 </div>
</section>
<section class="sec tight" style="padding-top:0"><div class="wrap g12"><div class="legal">{fix(body)}</div></div></section>
"""
        out += footer("en", cta=False)
        write(path + "index.html", out)

# ---------------------------------------------------------------- legales
CREDITOS = [
    ("Mesa de reuniones vista desde arriba", "Guven Gunes", "https://unsplash.com/photos/SegQp-OChsg"),
    ("Mesa de trabajo con portátiles", "Marvin Meyer", "https://unsplash.com/photos/SYTO3xs06fU"),
    ("Revisión de un documento", "Jakub Żerdzicki", "https://unsplash.com/photos/QI6NLgN5XnM"),
    ("Edificio Metrópolis, Madrid", "Numan Torres", "https://unsplash.com/photos/aMWePU__xQo"),
    ("Edificio del Eixample, Barcelona", "Grafi Jeremiah", "https://unsplash.com/photos/tv-W5Y8QaF8"),
    ("Equipo trabajando con portátiles", "Annie Spratt", "https://unsplash.com/photos/dWYU3i-mqEo"),
    ("Panel de conexiones de red", "Jordan Harrison", "https://unsplash.com/photos/40XgDxBfYXM"),
    ("Firma de un documento", "Cytonn Photography", "https://unsplash.com/photos/GJao3ZTX9gU"),
    ("Persona tomando notas", "Owen Michael Grech", "https://unsplash.com/photos/iFLzEx6RNmI"),
]

def legal_page(path, title, desc, body):
    if path == "/aviso-legal.html":
        lis = "".join(f'<li>{esc(t)}: <a href="{x}" rel="noopener">{esc(n)}</a></li>' for t, n, x in CREDITOS)
        body += f"""
<h2 id="fotos">7. Fotografías</h2><p>Las fotografías de esta web proceden de <a href="https://unsplash.com" rel="noopener">Unsplash</a> y se usan con la <a href="https://unsplash.com/license" rel="noopener">licencia de Unsplash</a>, que permite su uso comercial. Las hemos pasado a los colores de la marca. Autores:</p><ul>{lis}</ul>"""
    out = head(f"{title} · Roura Consulting", desc, path, noindex=True)
    out += header()
    out += f"""<section class="ph">
 <div class="wrap g12">
  {crumbs([("Inicio", u()), (title, None)])}
  <h1 class="h1">{esc(title)}</h1>
  <p class="k" style="grid-column:4/12">Última actualización: {fecha_es(B.TODAY.isoformat())}</p>
 </div>
</section>
<section class="sec tight" style="padding-top:0"><div class="wrap g12"><div class="legal">{fix(body)}</div></div></section>
"""
    out += footer(cta=False)
    write(path, out)

def legales():
    B.legal_page = legal_page       # reutiliza los textos de build.py con esta plantilla
    B.legales()

def notfound():
    out = head("Página no encontrada · Page not found · Roura Consulting", "Esta página no existe. This page does not exist.", "/404.html", noindex=True)
    out += header()
    out += f"""<section class="sec nf"><div class="wrap">
 <p class="cif" aria-hidden="true">404</p>
 <h1 class="h2">Esta página no existe.</h1>
 <p class="lead" style="margin:18px 0 32px;max-width:40ch">Puede que el enlace esté mal escrito o que la hayamos movido.</p>
 <div class="btns"><a class="btn btn-u" href="{u()}">Ir al inicio {AR}</a><a class="lk" href="{u('blog/')}">Ver el blog</a></div>
 <div lang="en" style="margin-top:56px;padding-top:28px;border-top:1px solid var(--rc)">
  <p class="h2" style="font-size:clamp(1.4rem,2.4vw,2rem)">This page does not exist.</p>
  <p class="lead" style="margin:14px 0 26px;max-width:40ch">The link may be mistyped, or we may have moved the page.</p>
  <div class="btns"><a class="btn btn-o" href="{u('en/')}">Go to the English home {AR}</a><a class="lk" href="{u('en/blog/')}">See the blog</a></div>
 </div>
</div></section>
"""
    out += footer(cta=False)
    write("/404.html", out)

def assets():
    dst = os.path.join(OUT, "assets", "rc")
    for sub in ("fonts", "img"):
        os.makedirs(os.path.join(dst, sub), exist_ok=True)
    for f in os.listdir(os.path.join(HERE, "fonts")):
        shutil.copy2(os.path.join(HERE, "fonts", f), os.path.join(dst, "fonts", f))
    for f in os.listdir(os.path.join(HERE, "img")):
        if f.endswith(".webp"):
            shutil.copy2(os.path.join(HERE, "img", f), os.path.join(dst, "img", f))
    shutil.copy2(os.path.join(HERE, "rc.css"), os.path.join(dst, "rc.css"))
    with open(os.path.join(HERE, "rc.template.js"), encoding="utf-8") as f:
        js = f.read().replace("__CONFIG__", json.dumps(B.CONFIG))
    with open(os.path.join(dst, "rc.js"), "w", encoding="utf-8") as f:
        f.write(js)

def sitemap():
    if PREVIEW:
        return
    base = VER[:10]                                   # fecha de la última versión del diseño
    nuevo = max([base] + [a["date"] for a in ARTICULOS])  # las portadas y el blog cambian con cada artículo
    urls = ([("/", nuevo), ("/servicios/", base), ("/checklist-art-30/", base), ("/blog/", nuevo), ("/sobre/", base), ("/contacto/", base)]
            + [(f"/blog/{a['slug']}/", max(base, a["date"])) for a in ARTICULOS]
            + [("/en/", nuevo), ("/en/services/", base), ("/en/dora-article-30-checklist/", base), ("/en/blog/", nuevo), ("/en/about/", base), ("/en/contact/", base)]
            + [(f"/en/blog/{a['slug']}/", max(base, a["date"])) for a in E.ARTICLES])
    body = "".join(f"<url><loc>{SITE}{x}</loc><lastmod>{d}</lastmod></url>\n" for x, d in urls)
    write("/sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{body}</urlset>\n')
    write("/robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    feed()

def feed():
    items = ""
    for a in ARTICULOS:
        d = datetime.datetime.fromisoformat(a["date"] + "T09:00:00+01:00")
        items += f"""<item><title>{esc(a['title'])}</title><link>{SITE}/blog/{a['slug']}/</link><guid>{SITE}/blog/{a['slug']}/</guid><pubDate>{d.strftime('%a, %d %b %Y %H:%M:%S +0100')}</pubDate><description>{esc(a['desc'])}</description></item>\n"""
    write("/blog/feed.xml", f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0"><channel><title>Blog de Roura Consulting</title><link>{SITE}/blog/</link><description>DORA, explicado para proveedores tecnológicos.</description><language>es</language>
{items}</channel></rss>
""")
    items = ""
    for a in E.ARTICLES:
        d = datetime.datetime.fromisoformat(a["date"] + "T09:00:00+01:00")
        items += f"""<item><title>{esc(a['title'])}</title><link>{SITE}/en/blog/{a['slug']}/</link><guid>{SITE}/en/blog/{a['slug']}/</guid><pubDate>{d.strftime('%a, %d %b %Y %H:%M:%S +0100')}</pubDate><description>{esc(a['desc'])}</description></item>\n"""
    write("/en/blog/feed.xml", f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0"><channel><title>Roura Consulting blog</title><link>{SITE}/en/blog/</link><description>DORA, explained for technology suppliers.</description><language>en</language>
{items}</channel></rss>
""")

if __name__ == "__main__":
    assets(); home(); servicios(); checklist(); sobre(); contacto(); blog()
    for a in ARTICULOS:
        articulo(a)
    english(); services_en(); checklist_en(); about_en(); contact_en(); blog_en()
    for a in E.ARTICLES:
        article_en(a)
    legales(); legales_en(); notfound(); sitemap()
    print("Web generada en", OUT)
