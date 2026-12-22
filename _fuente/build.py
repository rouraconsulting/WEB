# -*- coding: utf-8 -*-
"""Genera la web estática de rouraconsulting.es.

Uso:  python3 _fuente/build.py   (desde la raíz del repositorio)

Todo lo que se publica sale de aquí. La carpeta _fuente no se publica (GitHub Pages
ignora las carpetas que empiezan por «_»).
"""
import html, json, os, re, datetime
from articulos import ARTICULOS

# ---------------------------------------------------------------- configuración
CONFIG = {
    "ga": "G-7KHDB3LSTW",   # Google Analytics 4 (solo se carga si el visitante acepta)
    "endpoint": "",         # URL del webhook de Zapier que guarda los formularios en Notion
}
BOOKING_URL = ""            # enlace de Cal.com; vacío = el botón lleva al formulario de contacto
SITE = "https://rouraconsulting.es"
EMAIL = "hola@rouraconsulting.es"
LINKEDIN = "https://www.linkedin.com/company/rouraconsulting"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TODAY = datetime.date(2026, 12, 22)

MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"]
def fecha_es(iso):
    d = datetime.date.fromisoformat(iso)
    return f"{d.day} de {MESES[d.month-1]} de {d.year}"

def booking(lang="es"):
    if BOOKING_URL:
        return BOOKING_URL
    return "/contacto/?motivo=llamada" if lang == "es" else "/en/#contact"

esc = html.escape

# ---------------------------------------------------------------- plantillas
def head(title, desc, path, lang="es", og_title=None, jsonld=None, noindex=False, alternates=None, og_type="website"):
    url = SITE + path
    alt = ""
    if alternates:
        for hl, href in alternates:
            alt += f'<link rel="alternate" hreflang="{hl}" href="{SITE}{href}">\n'
    ld = ""
    for block in (jsonld or []):
        ld += '<script type="application/ld+json">' + json.dumps(block, ensure_ascii=False) + "</script>\n"
    robots = '<meta name="robots" content="noindex">\n' if noindex else ""
    og_img = SITE + ("/assets/img/og-image-en.png" if lang == "en" else "/assets/img/og-image.png")
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
{alt}{robots}<link rel="preload" href="/assets/fonts/Archivo-VF.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/Geist-VF.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/css/site.css?v={TODAY.isoformat()}">
<link rel="icon" href="/assets/img/favicon.ico" sizes="48x48">
<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/assets/img/apple-touch-icon-180.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="alternate" type="application/rss+xml" title="Blog de Roura Consulting" href="/blog/feed.xml">
<meta name="theme-color" content="#0B0C2A">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="Roura Consulting">
<meta property="og:title" content="{esc(og_title or title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{og_img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="{'en_GB' if lang == 'en' else 'es_ES'}">
<meta name="twitter:card" content="summary_large_image">
{ld}<script src="/assets/js/site.js?v={TODAY.isoformat()}" defer></script>
</head>
<body>
<a class="skip" href="#contenido">{'Skip to content' if lang == 'en' else 'Saltar al contenido'}</a>
"""

NAV_ES = [("Servicios", "/servicios/"), ("Blog", "/blog/"), ("Checklist", "/checklist-art-30/"), ("Nosotros", "/sobre/"), ("Contacto", "/contacto/")]

def header(active="", lang="es", lang_href=None):
    if lang == "en":
        items = [("Services", "#services"), ("How we work", "#how"), ("Checklist", "#checklist"), ("FAQ", "#faq"), ("Contact", "#contact")]
        links = "".join(f'<a href="{h}">{t}</a>' for t, h in items)
        links += '<a class="lang" href="/" hreflang="es" lang="es" title="Versión en español">ES</a>'
        links += f'<a class="btn btn-primary" href="{booking("en")}" data-track="click_booking">Book 30 min</a>'
        home = "/en/"
        label = "Menu"
    else:
        links = ""
        for t, h in NAV_ES:
            cur = ' aria-current="page"' if active == h else ""
            links += f'<a href="{h}"{cur}>{t}</a>'
        links += f'<a class="lang" href="{lang_href or "/en/"}" hreflang="en" lang="en" title="English version">EN</a>'
        links += f'<a class="btn btn-primary" href="{booking()}" data-track="click_booking">Reserva 30 min</a>'
        home = "/"
        label = "Menú"
    return f"""<header class="top">
 <div class="wrap">
  <a class="brand" href="{home}" aria-label="Roura Consulting"><img src="/assets/img/roura-consulting-horizontal-color.svg" alt="Roura Consulting" width="161" height="30"></a>
  <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="menu"><span class="sr">{label}</span><span></span><span></span><span></span></button>
  <nav class="nav" id="menu" aria-label="{'Main' if lang == 'en' else 'Principal'}">{links}</nav>
 </div>
</header>
<main id="contenido">
"""

def cookie_banner(lang="es"):
    if lang == "en":
        return """<div class="cookie" id="cookie-banner" role="dialog" aria-label="Cookies" hidden>
 <p><span class="k">Cookies</span>We use Google Analytics cookies to learn how many people visit the site and which pages help them. They are only set if you accept. You can change your mind at any time under “Cookie settings”. <a href="/cookies.html">More information</a>.</p>
 <div class="b"><button class="btn btn-ghost" type="button" data-consent="denied">Reject</button><button class="btn btn-primary" type="button" data-consent="granted">Accept</button></div>
</div>"""
    return """<div class="cookie" id="cookie-banner" role="dialog" aria-label="Cookies" hidden>
 <p><span class="k">Cookies</span>Usamos cookies de Google Analytics para saber cuántas personas visitan la web y qué páginas les resultan útiles. Solo se activan si aceptas. Puedes cambiar de opinión cuando quieras en «Configurar cookies». <a href="/cookies.html">Más información</a>.</p>
 <div class="b"><button class="btn btn-ghost" type="button" data-consent="denied">Rechazar</button><button class="btn btn-primary" type="button" data-consent="granted">Aceptar</button></div>
</div>"""

def footer(lang="es"):
    year = TODAY.year
    if lang == "en":
        return f"""</main>
<footer>
 <div class="wrap">
  <div class="grid">
   <div><img src="/assets/img/roura-consulting-horizontal-inverso.svg" alt="Roura Consulting" width="140" height="26"><p class="tagline">On the supplier’s side.</p><ul><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li><a href="{LINKEDIN}" rel="noopener">LinkedIn</a></li></ul></div>
   <div><h4>Services</h4><ul><li><a href="#services">DORA Diagnostic</a></li><li><a href="#services">Questionnaire kit</a></li><li><a href="#services">Fractional GRC</a></li></ul></div>
   <div><h4>Resources</h4><ul><li><a href="/en/dora-article-30-checklist-suppliers.pdf" data-track="download_checklist">Article 30 checklist</a></li><li><a href="/blog/">Blog (Spanish)</a></li></ul></div>
   <div><h4>Company</h4><ul><li><a href="/">Español</a></li><li><a href="#contact">Contact</a></li></ul></div>
  </div>
  <div class="bottom"><span>© {year} Roura Consulting · Madrid and Barcelona</span><span><a href="/aviso-legal.html">Legal notice</a> · <a href="/privacidad.html">Privacy</a> · <a href="/cookies.html">Cookies</a> · <button class="linkbtn" type="button" data-cookie-settings>Cookie settings</button></span></div>
 </div>
</footer>
{cookie_banner("en")}
</body>
</html>
"""
    return f"""</main>
<footer>
 <div class="wrap">
  <div class="grid">
   <div><img src="/assets/img/roura-consulting-horizontal-inverso.svg" alt="Roura Consulting" width="140" height="26"><p class="tagline">Del lado del proveedor.</p><ul><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li><a href="{LINKEDIN}" rel="noopener">LinkedIn</a></li></ul></div>
   <div><h4>Servicios</h4><ul><li><a href="/servicios/#diagnostico">Diagnóstico DORA</a></li><li><a href="/servicios/#kit">Kit de cuestionarios</a></li><li><a href="/servicios/#anexo">Apoyo en el anexo DORA</a></li><li><a href="/servicios/#grc">GRC a tiempo parcial</a></li></ul></div>
   <div><h4>Recursos</h4><ul><li><a href="/blog/">Blog</a></li><li><a href="/checklist-art-30/">Checklist del art. 30</a></li><li><a href="/recursos/informe-de-muestra-diagnostico-dora.pdf" data-track="download_sample_report">Informe de muestra</a></li><li><a href="/checklist-art-30/#novedades">Novedades por email</a></li></ul></div>
   <div><h4>Roura Consulting</h4><ul><li><a href="/sobre/">Nosotros</a></li><li><a href="/contacto/">Contacto</a></li><li><a href="/en/" hreflang="en">English</a></li></ul></div>
  </div>
  <div class="bottom"><span>© {year} Roura Consulting · Madrid y Barcelona</span><span><a href="/aviso-legal.html">Aviso legal</a> · <a href="/privacidad.html">Privacidad</a> · <a href="/cookies.html">Cookies</a> · <button class="linkbtn" type="button" data-cookie-settings>Configurar cookies</button></span></div>
 </div>
</footer>
{cookie_banner("es")}
</body>
</html>
"""

def write(path, content):
    full = os.path.join(ROOT, path.lstrip("/"))
    if full.endswith("/"):
        full += "index.html"
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)

# ---------------------------------------------------------------- piezas comunes
LEGAL_MINI = ("Responsable: Josep Roura Fernández (Roura Consulting). Finalidad: responder a tu consulta y, solo si lo marcas, enviarte novedades. "
              "Base: tu solicitud y tu consentimiento. Encargados: Zapier y Notion, que pueden tratar datos en EE. UU. con garantías. "
              "Derechos: acceso, rectificación, supresión y otros en hola@rouraconsulting.es. Más información en la <a href=\"/privacidad.html\">política de privacidad</a>.")

def form_novedades(origen, compact=False, dark=False):
    cls = "inline-form" if compact else "form"
    return f"""<div class="form-wrap">
<form class="{cls}" data-form="novedades" novalidate>
 <input type="hidden" name="origen" value="{esc(origen)}">
 <div class="hp" aria-hidden="true"><label>No rellenar <input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>
 <div class="field"><label for="n-nombre-{origen}">Nombre</label><input id="n-nombre-{origen}" type="text" name="nombre" autocomplete="name" required></div>
 <div class="field"><label for="n-email-{origen}">Email de trabajo</label><input id="n-email-{origen}" type="email" name="email" autocomplete="email" required></div>
 {'<div class="field"><button class="btn btn-primary" type="submit">Apúntame</button></div>' if compact else ''}
 <label class="check" style="grid-column:1/-1"><input type="checkbox" name="novedades" required> <span>Quiero recibir por email las novedades DORA para proveedores (como mucho una vez al mes). Puedo darme de baja cuando quiera.</span></label>
 <label class="check" style="grid-column:1/-1"><input type="checkbox" name="privacidad" required> <span>He leído la <a href="/privacidad.html">política de privacidad</a>.</span></label>
 {'' if compact else '<div><button class="btn btn-primary" type="submit">Apúntame</button></div>'}
</form>
<div class="form-msg" role="status" aria-live="polite"><h3></h3><p></p></div>
</div>"""

def post_card(a):
    return f"""<a class="post-card" href="/blog/{a['slug']}/">
 <div class="cover"><span class="k">{esc(a['category'])}</span><span class="big">{esc(a['big'])}</span></div>
 <div class="body"><h3>{esc(a['card'])}</h3><p>{esc(a['desc'])}</p><p class="meta">{fecha_es(a['date'])} · {a['minutes']} min de lectura</p></div>
</a>"""

def section_cta_final():
    return f"""<section class="dark">
 <div class="wrap cols2">
  <div>
   <p class="eyebrow">Siguiente paso</p>
   <h2>¿Te ha llegado un cuestionario o un anexo DORA?</h2>
   <p class="lead">Cuéntanos qué te han pedido y con qué plazo. En 30 minutos sabrás qué hacer primero. Sin coste y sin compromiso.</p>
   <div class="cta"><a class="btn btn-primary" href="{booking()}" data-track="click_booking">Reserva una llamada de 30 min</a><a class="btn btn-ghost" href="/contacto/">Escríbenos</a></div>
  </div>
  <div class="stack">
   <div class="box"><h3>Respuesta en 2 días laborables</h3><p>Siempre desde hola@rouraconsulting.es, sin intermediarios.</p></div>
   <div class="box"><h3>Propuesta cerrada en 48 horas</h3><p>Alcance, precio y fecha de entrega antes de empezar.</p></div>
   <div class="box"><h3>Confidencialidad desde el primer día</h3><p>Firmamos un acuerdo de confidencialidad antes de ver nada tuyo.</p></div>
  </div>
 </div>
</section>"""

MATRIZ = """<div class="card-q" aria-label="Ejemplo de matriz de brechas">
   <p class="title">Ejemplo de matriz de brechas</p>
   <div class="row"><span>Descripción del servicio y subcontratación</span><span class="pill ok">Cubierto</span></div>
   <div class="row"><span>Ubicación de datos y servicios</span><span class="pill ok">Cubierto</span></div>
   <div class="row"><span>Asistencia en incidentes a coste fijado</span><span class="pill mid">Parcial</span></div>
   <div class="row"><span>Planes de contingencia probados</span><span class="pill mid">Parcial</span></div>
   <div class="row"><span>Derechos de acceso y auditoría</span><span class="pill no">Falta</span></div>
   <div class="row"><span>Estrategia de salida y transición</span><span class="pill no">Falta</span></div>
  </div>"""

FAQ = [
    ("¿DORA se aplica a mi empresa?", "DORA obliga a las entidades financieras, pero estas tienen que trasladar a sus proveedores TIC requisitos contractuales y de control. Si tu cliente es una entidad financiera de la UE, te lo pedirán igualmente."),
    ("Ya tengo ISO 27001 o SOC 2. ¿Me sirve?", "Te ahorra mucho trabajo. Partimos de lo que ya tienes y nos centramos en lo que DORA pide además: subcontratación, salida, asistencia en incidentes, acceso y auditoría, ubicación de datos y pruebas."),
    ("¿Certificáis que cumplo DORA?", "No, y nadie debería prometértelo: la entidad regulada es tu cliente. Lo que hacemos es prepararte para superar su evaluación con respuestas, evidencias y contratos sólidos."),
    ("¿Cuánto tiempo de mi equipo necesitáis?", "Unas 4–6 horas para el diagnóstico: arranque, dos entrevistas y la sesión de cierre."),
    ("¿Cómo tratáis nuestra información?", "Firmamos confidencialidad desde el primer día y trabajamos en tu propio espacio seguro. Usamos IA solo con herramientas empresariales que no entrenan con tus datos, y todo lo revisa un consultor."),
    ("¿Trabajáis con entidades financieras?", "No como clientes. Trabajamos para proveedores tecnológicos que venden a entidades financieras: ese es todo nuestro foco."),
    ("¿Trabajáis fuera de España?", "Sí, en castellano, catalán e inglés, con proveedores de cualquier país que vendan a entidades financieras de la UE."),
]

ORG = {"@context": "https://schema.org", "@type": "ProfessionalService", "@id": SITE + "/#org", "name": "Roura Consulting",
       "description": "Consultoría de riesgo de terceros TIC (DORA) para proveedores tecnológicos que venden a entidades financieras.",
       "url": SITE + "/", "email": EMAIL, "logo": SITE + "/assets/img/icon-512.png", "image": SITE + "/assets/img/og-image.png",
       "areaServed": ["ES", "EU"], "knowsLanguage": ["es", "ca", "en"], "sameAs": [LINKEDIN],
       "founder": {"@type": "Person", "name": "Josep Roura Fernández"},
       "address": {"@type": "PostalAddress", "addressLocality": "Madrid", "addressCountry": "ES"},
       "priceRange": "750 €–4.400 €"}

# ---------------------------------------------------------------- portada
def home():
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}
    faq_html = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in FAQ)
    posts = "".join(post_card(a) for a in ARTICULOS[:3])
    out = head("Roura Consulting · DORA, desde el lado del proveedor",
               "Preparamos a proveedores tecnológicos para superar la due diligence DORA de bancos, aseguradoras y entidades de pago. Diagnóstico en 2–3 semanas y a precio cerrado.",
               "/", jsonld=[ORG, faq_ld], alternates=[("es", "/"), ("en", "/en/"), ("x-default", "/")],
               og_title="Pasa la due diligence DORA de tu cliente financiero")
    out += header("/")
    out += f"""<section class="hero">
 <div class="wrap grid">
  <div>
   <p class="eyebrow">DORA, desde el lado del proveedor</p>
   <h1>Pasa la due diligence DORA de tu cliente financiero.</h1>
   <p class="lead">Preparamos a empresas SaaS, MSPs y proveedores tecnológicos para responder los cuestionarios, las auditorías y los anexos que les exigen bancos, aseguradoras y entidades de pago. Sin contratar a nadie de GRC, en semanas y a precio cerrado.</p>
   <div class="cta">
    <a class="btn btn-primary" href="{booking()}" data-track="click_booking">Reserva una llamada de 30 min</a>
    <a class="btn btn-ghost" href="/checklist-art-30/">Descarga la checklist del art. 30</a>
   </div>
   <p class="trust">Diagnóstico en 2–3 semanas · Precio cerrado desde 2.900 € · Castellano, catalán e inglés</p>
  </div>
  <div class="hero-art"><div class="panel" aria-hidden="true"><span class="b1"></span><span class="b2"></span><span class="b3"></span></div>{MATRIZ}</div>
 </div>
 <div class="wrap"><div class="covers"><span class="k">Lo que cubrimos</span><span>Art. 28 · riesgo de terceros TIC</span><span>Art. 30 · cláusulas del contrato</span><span>Registro de información</span><span>Subcontratación</span></div></div>
</section>

<section>
 <div class="wrap">
  <p class="eyebrow">El problema</p>
  <h2>DORA es del banco. El trabajo te llega a ti.</h2>
  <p class="lead">Desde enero de 2025, las entidades financieras de la UE responden ante su supervisor del riesgo de sus proveedores tecnológicos. Ese trabajo aterriza en tu bandeja de entrada de cuatro formas.</p>
  <div class="cols4">
   <a class="situ" href="/servicios/#diagnostico"><p class="num">01</p><p class="q">Un cuestionario de 200 preguntas</p><p>Seguridad, continuidad, incidentes, subcontratación… y dos semanas de plazo.</p><span class="go">Diagnóstico DORA</span></a>
   <a class="situ" href="/blog/funcion-esencial-o-importante/"><p class="num">02</p><p class="q">Un anexo DORA para firmar</p><p>Cláusulas de auditoría, salida y asistencia en incidentes que te comprometen durante años.</p><span class="go">¿9 cláusulas o 15?</span></a>
   <a class="situ" href="/blog/registro-de-informacion-datos-proveedor/"><p class="num">03</p><p class="q">«Necesitamos estos datos para el registro»</p><p>Tu identificador, tu servicio, tus países y tus subcontratistas, antes del viernes.</p><span class="go">Los seis datos</span></a>
   <a class="situ" href="/blog/derechos-de-auditoria-dora/"><p class="num">04</p><p class="q">Un aviso de auditoría</p><p>Derechos de acceso e inspección: cómo ordenarlos sin pasar el año recibiendo auditores.</p><span class="go">Qué proponer</span></a>
  </div>
 </div>
</section>

<section id="servicios" class="alt">
 <div class="wrap">
  <div class="section-head"><div><p class="eyebrow">Servicios</p><h2>Paquetes cerrados. Sin facturar por horas.</h2></div><a class="more" href="/servicios/">Ver los servicios en detalle</a></div>
  <div class="cols3 svc">
   <div class="box featured">
    <span class="tag">El primer paso</span>
    <h3>Diagnóstico DORA</h3>
    <p>Sabes exactamente qué te va a pedir tu cliente, qué te falta y qué hacer primero.</p>
    <p class="price">2.900 € <small>sin IVA</small></p>
    <ul class="ticks"><li>Revisión de tus contratos frente al art. 30</li><li>Cuestionario mapeado a DORA e ISO 27001</li><li>Matriz de brechas priorizada</li><li>Informe y plan de acción a 90 días</li></ul>
    <p class="meta">2–3 semanas · 4–6 h de tu equipo</p>
   </div>
   <div class="box">
    <h3>Kit de cuestionarios y evidencias</h3>
    <p>Responde una vez y reutilízalo con el siguiente banco.</p>
    <p class="price">1.900 € <small>sin IVA</small></p>
    <ul class="ticks"><li>Biblioteca de respuestas adaptada</li><li>Políticas mínimas: seguridad, continuidad, incidentes, subcontratación y salida</li><li>Índice de evidencias</li><li>Ficha de datos para el registro de tu cliente</li></ul>
    <p class="meta">2–3 semanas · Pack con el diagnóstico: 4.400 €</p>
   </div>
   <div class="box">
    <h3>GRC a tiempo parcial</h3>
    <p>Tu responsable externo de riesgo de terceros, sin contratar a nadie.</p>
    <p class="price">750 € <small>/ mes, sin IVA</small></p>
    <ul class="ticks"><li>Cuestionarios y peticiones nuevas</li><li>Evidencias siempre al día</li><li>Acompañamiento en auditorías de tus clientes</li><li>Informe trimestral para dirección</li></ul>
    <p class="meta">Mínimo 6 meses · hasta 10 h al mes</p>
   </div>
  </div>
  <p class="note"><b>Diagnóstico ampliado DORA + ISO 27001 (3.900 €):</b> el diagnóstico más el contraste con el Anexo A de ISO/IEC 27001:2022 y una hoja de ruta hacia la certificación. <b>Apoyo en el anexo DORA (950 €):</b> revisión operativa de las cláusulas y contrapropuestas viables. La redacción legal la hace un abogado aliado, que factura aparte.</p>
 </div>
</section>

<section id="como">
 <div class="wrap">
  <p class="eyebrow">Cómo trabajamos</p>
  <h2>De la primera llamada al informe, en 2–3 semanas.</h2>
  <div class="steps">
   <div class="step"><b>1. Llamada de encaje</b><span>30 min, gratis. Qué te ha llegado y con qué plazo.</span></div>
   <div class="step"><b>2. Propuesta</b><span>Alcance, precio y fecha de entrega en 48 horas.</span></div>
   <div class="step"><b>3. Análisis</b><span>Contratos, dos entrevistas y nuestro cuestionario.</span></div>
   <div class="step"><b>4. Entrega</b><span>Matriz de brechas, informe y plan a 90 días.</span></div>
   <div class="step"><b>5. Seguimiento</b><span>Revisión a los 30 días y dudas del banco resueltas.</span></div>
  </div>
 </div>
</section>

<section class="alt">
 <div class="wrap cols2">
  <div>
   <p class="eyebrow">Lo que te llevas</p>
   <h2>Un informe que tu dirección entiende y tu equipo puede ejecutar.</h2>
   <p class="lead">Cada diagnóstico termina con una conclusión en una frase, las brechas ordenadas por prioridad y un plan a 90 días con responsable y fecha para cada acción.</p>
   <ul class="ticks" style="max-width:560px"><li>Cobertura por dominio frente a DORA y a lo que pedirá tu cliente</li><li>Las cláusulas que bloquean la firma del anexo, y qué contrapropuesta hacer</li><li>Esfuerzo estimado del plan, en días de trabajo interno</li></ul>
   <div class="cta"><a class="btn btn-ghost" href="/recursos/informe-de-muestra-diagnostico-dora.pdf" data-track="download_sample_report">Ver un informe de muestra (PDF)</a></div>
  </div>
  <div class="report">
   <span class="stamp">Ejemplo ficticio</span>
   <p class="mono">Diagnóstico DORA · Ejemplo SaaS, S.L.</p>
   <div class="kpi"><div><b>45 %</b><span>cobertura hoy</span></div><div><b>58 %</b><span>a los 30 días</span></div><div><b>10</b><span>brechas de prioridad alta</span></div><div><b>17 días</b><span>de trabajo interno en 90 días</span></div></div>
   <p class="mono">Las tres acciones más urgentes</p>
   <ol><li>Proponer a la aseguradora un modelo de acceso y auditoría.</li><li>Fijar el coste de la asistencia en incidentes.</li><li>Comprometer avisos previos de cambios.</li></ol>
  </div>
 </div>
</section>

<section class="dark">
 <div class="wrap cols2">
  <div>
   <p class="eyebrow">Por qué Roura Consulting</p>
   <h2>Sabemos lo que mira quien evalúa.</h2>
   <p class="lead">La diferencia entre una respuesta que cierra el tema y una que abre diez preguntas más no está en el texto, sino en el criterio.</p>
  </div>
  <div class="stack">
   <div class="box"><h3>Criterio de evaluador</h3><p>Experiencia en la evaluación de proveedores TIC dentro del sector financiero.</p></div>
   <div class="box"><h3>Resultado, no horas</h3><p>Alcance, plazo y precio cerrados antes de empezar.</p></div>
   <div class="box"><h3>Proporcional</h3><p>Lo que tu cliente te exige, bien hecho. Nada de burocracia que no vayas a usar.</p></div>
   <div class="box"><h3>Neutral</h3><p>Trabajamos con tu plataforma (Vanta, Drata u otra) o sin ninguna.</p></div>
  </div>
 </div>
</section>

<section>
 <div class="wrap">
  <div class="section-head"><div><p class="eyebrow">Del blog</p><h2>Lo que nos preguntan los proveedores.</h2></div><a class="more" href="/blog/">Todos los artículos</a></div>
  <div class="posts">{posts}</div>
 </div>
</section>

<section class="alt">
 <div class="wrap founder">
  <div class="avatar"><img src="/assets/img/favicon.svg" alt="" width="150" height="150"></div>
  <div>
   <p class="eyebrow">Quién está detrás</p>
   <h2>Josep Roura</h2>
   <p class="lead">Especialista en riesgo de terceros TIC y DORA, con experiencia evaluando proveedores tecnológicos en el sector financiero. Graduado en Ingeniería de Redes de Telecomunicación (UPF). Fundé Roura Consulting para ayudar al otro lado de la mesa: a los proveedores que tienen que pasar esas evaluaciones.</p>
   <div class="cta" style="margin-top:20px"><a class="btn btn-ghost" href="/sobre/">Cómo trabajamos y con quién</a></div>
  </div>
 </div>
</section>

<section id="checklist">
 <div class="wrap">
  <div class="lead-magnet">
   <div>
    <p class="eyebrow">Recurso gratuito</p>
    <h2>Checklist del art. 30 de DORA para proveedores</h2>
    <p class="lead">Las cláusulas que tu cliente financiero tiene que incluir en tu contrato, explicadas en lenguaje de proveedor, con lo que debes tener preparado para cada una.</p>
    <div class="cta"><a class="btn btn-primary" href="/checklist-art-30-dora-proveedores.pdf" download data-track="download_checklist">Descargar PDF</a><a class="btn btn-ghost" href="/checklist-art-30/">Qué incluye</a></div>
   </div>
   <div class="doc">
    <p><b>Incluye</b></p>
    <p class="li">Las 9 cláusulas obligatorias en todos los contratos</p>
    <p class="li">Las 6 adicionales si soportas funciones esenciales</p>
    <p class="li">Qué evidencia preparar para cada una</p>
    <p class="li">Autoevaluación en 15 minutos</p>
   </div>
  </div>
 </div>
</section>

<section id="faq" class="alt">
 <div class="wrap faq">
  <p class="eyebrow">Preguntas frecuentes</p>
  <h2>Lo que nos suelen preguntar</h2>
  {faq_html}
 </div>
</section>
{section_cta_final()}
"""
    out += footer()
    write("/index.html", out)

# ---------------------------------------------------------------- servicios
SERVICIOS = [
    {"id": "diagnostico", "tag": "El primer paso", "name": "Diagnóstico DORA para proveedores", "price": "2.900 €", "unit": "sin IVA",
     "pitch": "Sabes exactamente qué te va a pedir tu cliente, qué te falta y qué hacer primero.",
     "para": "Te ha llegado un cuestionario o un anexo DORA, renuevas contrato con una entidad financiera o quieres entrar en su panel de proveedores.",
     "incluye": ["Revisión de tus contratos frente al art. 30 de DORA", "Dos entrevistas con tu equipo (dirección y técnico)", "Nuestro cuestionario propio, mapeado a DORA e ISO 27001", "Matriz de brechas priorizada por impacto en tu cliente", "Informe ejecutivo y plan de acción a 90 días", "Sesión de cierre y revisión a los 30 días"],
     "plazo": "2–3 semanas", "equipo": "4–6 horas de tu equipo",
     "nota": "Si tienes ISO 27001 o SOC 2, partimos de ahí y nos centramos en lo que DORA pide además."},
    {"id": "ampliado", "tag": "Si buscas ISO 27001", "name": "Diagnóstico ampliado DORA + ISO 27001", "price": "3.900 €", "unit": "sin IVA",
     "pitch": "El diagnóstico DORA más tu punto de partida hacia ISO 27001, en un solo trabajo.",
     "para": "Quieres certificarte en ISO 27001 en los próximos meses, o tus clientes empiezan a pedirlo además de DORA.",
     "incluye": ["Todo lo del Diagnóstico DORA", "Contraste con los controles del Anexo A de ISO/IEC 27001:2022", "Hoja de ruta hacia la certificación, con prioridades compartidas con DORA"],
     "plazo": "Se concreta en la propuesta (en 48 horas)", "equipo": "Algo más que el Diagnóstico DORA: se concreta en la propuesta",
     "nota": "No certificamos: eso lo hace una entidad de certificación acreditada. Te dejamos preparado para ir a por ella."},
    {"id": "kit", "tag": "Reutilizable", "name": "Kit de cuestionarios y evidencias", "price": "1.900 €", "unit": "sin IVA",
     "pitch": "Responde una vez y reutilízalo con el siguiente banco.",
     "para": "Recibes cuestionarios parecidos de varios clientes y cada vez empiezas de cero.",
     "incluye": ["Biblioteca de respuestas adaptada a tu servicio", "Políticas mínimas: seguridad, continuidad, incidentes, subcontratación y salida", "Índice de evidencias: qué documento demuestra cada respuesta", "Ficha de datos para el registro de información de tus clientes"],
     "plazo": "2–3 semanas", "equipo": "Se concreta en la propuesta",
     "nota": "Pack Proveedor Listo (diagnóstico + kit): 4.400 € sin IVA."},
    {"id": "anexo", "tag": "Negociación", "name": "Apoyo en el anexo DORA", "price": "950 €", "unit": "sin IVA",
     "pitch": "Firmas un anexo que puedes cumplir, sin bloquear la venta.",
     "para": "Tu cliente te ha enviado un anexo DORA para firmar y no sabes qué aceptar, qué matizar y qué contraproponer.",
     "incluye": ["Revisión operativa de cada cláusula frente a lo que de verdad puedes cumplir", "Contrapropuestas viables: auditoría, preavisos, asistencia en incidentes, salida", "Argumentos para la reunión con tu cliente"],
     "plazo": "A medida del calendario de tu negociación", "equipo": "Se concreta en la propuesta",
     "nota": "La redacción legal la hace un abogado aliado, que factura aparte."},
    {"id": "grc", "tag": "Continuo", "name": "GRC a tiempo parcial", "price": "750 €", "unit": "al mes, sin IVA",
     "pitch": "Tu responsable externo de riesgo de terceros, sin contratar a nadie.",
     "para": "Vendes a varias entidades financieras y las peticiones no paran: cuestionarios, datos para el registro, auditorías.",
     "incluye": ["Cuestionarios y peticiones nuevas de tus clientes", "Evidencias y políticas siempre al día", "Acompañamiento en las auditorías de tus clientes", "Informe trimestral para dirección"],
     "plazo": "Mínimo 6 meses", "equipo": "Hasta 10 horas al mes de nuestro tiempo",
     "nota": "Lo habitual es empezar con un diagnóstico y seguir con la cuota."},
]

def servicios():
    chips = "".join(f'<a href="#{s["id"]}">{esc(s["name"])}</a>' for s in SERVICIOS)
    bloques = ""
    for i, s in enumerate(SERVICIOS):
        alt = " alt" if i % 2 == 0 else ""
        inc = "".join(f"<li>{esc(x)}</li>" for x in s["incluye"])
        bloques += f"""<section id="{s['id']}" class="{alt.strip()}">
 <div class="wrap service">
  <div class="side">
   <span class="tag">{esc(s['tag'])}</span>
   <h2>{esc(s['name'])}</h2>
   <p class="lead">{esc(s['pitch'])}</p>
   <p class="price">{s['price']} <small>{s['unit']}</small></p>
   <div class="cta" style="margin-top:20px"><a class="btn btn-primary" href="{booking()}" data-track="click_booking">Hablemos 30 min</a></div>
  </div>
  <div>
   <h3>Para quién</h3><p>{esc(s['para'])}</p>
   <h3>Qué incluye</h3><ul class="ticks">{inc}</ul>
   <dl class="spec"><dt>Plazo</dt><dd>{esc(s['plazo'])}</dd><dt>Dedicación</dt><dd>{esc(s['equipo'])}</dd><dt>A tener en cuenta</dt><dd>{esc(s['nota'])}</dd></dl>
  </div>
 </div>
</section>
"""
    filas = "".join(f'<tr><td><a href="#{s["id"]}">{esc(s["name"])}</a></td><td class="n">{s["price"]} <span class="muted">{s["unit"]}</span></td><td>{esc(s["plazo"])}</td></tr>' for s in SERVICIOS)
    ld = [{"@context": "https://schema.org", "@type": "OfferCatalog", "name": "Servicios de Roura Consulting", "itemListElement": [
        {"@type": "Offer", "itemOffered": {"@type": "Service", "name": s["name"], "description": s["pitch"], "provider": {"@id": SITE + "/#org"}},
         "priceCurrency": "EUR", "price": s["price"].replace(" €", "").replace(".", "")} for s in SERVICIOS]}]
    out = head("Servicios DORA para proveedores tecnológicos · Roura Consulting",
               "Diagnóstico DORA, kit de cuestionarios y evidencias, apoyo en el anexo DORA y GRC a tiempo parcial. Precio cerrado y plazos claros para proveedores que venden a entidades financieras.",
               "/servicios/", jsonld=ld)
    out += header("/servicios/")
    out += f"""<section class="page-hero">
 <div class="wrap">
  <p class="crumbs"><a href="/">Inicio</a><span>/</span>Servicios</p>
  <h1>Paquetes cerrados para pasar la evaluación de tu cliente.</h1>
  <p class="lead">Precio, plazo y entregables definidos antes de empezar. Sin facturar por horas y sin sorpresas. Todos los precios son sin IVA.</p>
  <nav class="chips" aria-label="Servicios">{chips}</nav>
 </div>
</section>
{bloques}
<section>
 <div class="wrap">
  <p class="eyebrow">Resumen</p>
  <h2>Todos los servicios de un vistazo.</h2>
  <div class="table-wrap"><table><thead><tr><th>Servicio</th><th>Precio</th><th>Plazo</th></tr></thead><tbody>{filas}</tbody></table></div>
  <p class="note"><b>Lo que no hacemos:</b> no certificamos que «cumples DORA» (el regulado es tu cliente), no somos entidad de certificación ISO y no redactamos contratos: de la parte legal se encarga un abogado aliado. <b>Con quién no trabajamos:</b> entidades financieras como cliente directo.</p>
  <div class="cta"><a class="btn btn-ghost" href="/recursos/informe-de-muestra-diagnostico-dora.pdf" data-track="download_sample_report">Ver un informe de muestra (PDF)</a></div>
 </div>
</section>
{section_cta_final()}
"""
    out += footer()
    write("/servicios/index.html", out)

# ---------------------------------------------------------------- checklist
ART30_2 = ["Descripción clara de los servicios y condiciones de subcontratación", "Lugares de prestación del servicio y de tratamiento de los datos", "Disponibilidad, autenticidad, integridad y confidencialidad de los datos", "Acceso, recuperación y devolución de los datos al terminar", "Descripción de los niveles de servicio", "Asistencia en incidentes TIC sin coste adicional o a coste fijado", "Cooperación con las autoridades competentes", "Derechos de terminación y plazos mínimos de preaviso", "Participación en programas de concienciación y formación"]
ART30_3 = ["Niveles de servicio con objetivos medibles", "Preavisos y obligación de informar de cambios", "Planes de contingencia implantados y probados", "Participación en las pruebas TLPT del cliente", "Derechos de acceso, inspección y auditoría", "Estrategia de salida con periodo de transición"]

def checklist():
    l2 = "".join(f'<p class="li">{esc(x)}</p>' for x in ART30_2)
    l3 = "".join(f'<p class="li">{esc(x)}</p>' for x in ART30_3)
    rel = "".join(post_card(a) for a in ARTICULOS if a["slug"] in ("funcion-esencial-o-importante", "derechos-de-auditoria-dora", "dora-no-es-tu-reglamento"))
    out = head("Checklist del art. 30 de DORA para proveedores (PDF gratis) · Roura Consulting",
               "Las 15 cláusulas que tu cliente financiero tiene que incluir en tu contrato según el art. 30 de DORA, explicadas para proveedores, con autoevaluación en 15 minutos. PDF gratuito.",
               "/checklist-art-30/")
    out += header("/checklist-art-30/")
    out += f"""<section class="page-hero">
 <div class="wrap cols2" style="align-items:center">
  <div>
   <p class="crumbs"><a href="/">Inicio</a><span>/</span>Recursos<span>/</span>Checklist del art. 30</p>
   <p class="eyebrow">Recurso gratuito · PDF de 4 páginas</p>
   <h1>Checklist del art. 30 de DORA para proveedores</h1>
   <p class="lead">Las cláusulas que tu cliente financiero tiene que meter en tu contrato, explicadas en lenguaje de proveedor, con lo que debes tener preparado para cada una y una autoevaluación de 15 minutos.</p>
   <div class="cta" style="margin-left:calc(var(--h1)*.535)"><a class="btn btn-primary" href="/checklist-art-30-dora-proveedores.pdf" download data-track="download_checklist">Descargar PDF</a><a class="btn btn-ghost" href="/en/dora-article-30-checklist-suppliers.pdf" hreflang="en" data-track="download_checklist_en">English version</a></div>
  </div>
  <div class="doc">
   <p><b>Art. 30.2 · En todos los contratos TIC</b></p>{l2}
   <p style="margin-top:18px"><b>Art. 30.3 · Si soportas funciones esenciales o importantes</b></p>{l3}
  </div>
 </div>
</section>
<section id="novedades" class="alt">
 <div class="wrap cols2">
  <div>
   <p class="eyebrow">Novedades DORA para proveedores</p>
   <h2>Te avisamos cuando cambie algo que te afecte.</h2>
   <p class="lead">Normas técnicas nuevas, cambios en lo que piden los supervisores y la checklist actualizada. Como mucho un email al mes, escrito para proveedores.</p>
  </div>
  {form_novedades("checklist")}
 </div>
</section>
<section>
 <div class="wrap">
  <div class="section-head"><div><p class="eyebrow">Para seguir leyendo</p><h2>Las cláusulas que más cuestan.</h2></div><a class="more" href="/blog/">Todos los artículos</a></div>
  <div class="posts">{rel}</div>
 </div>
</section>
{section_cta_final()}
"""
    out += footer()
    write("/checklist-art-30/index.html", out)

# ---------------------------------------------------------------- sobre
def sobre():
    out = head("Nosotros · Roura Consulting, del lado del proveedor",
               "Roura Consulting ayuda a proveedores tecnológicos a superar la evaluación DORA de sus clientes financieros. Quién está detrás, cómo trabajamos y con quién.",
               "/sobre/")
    out += header("/sobre/")
    out += f"""<section class="page-hero">
 <div class="wrap">
  <p class="crumbs"><a href="/">Inicio</a><span>/</span>Nosotros</p>
  <h1>Del lado del proveedor.</h1>
  <p class="lead">Las entidades financieras tienen equipos enteros para evaluar a sus proveedores. Los proveedores, casi nunca tienen a nadie para prepararse. Roura Consulting existe para equilibrar esa mesa.</p>
 </div>
</section>
<section class="alt">
 <div class="wrap founder">
  <div class="avatar"><img src="/assets/img/favicon.svg" alt="" width="150" height="150"></div>
  <div>
   <p class="eyebrow">Quién está detrás</p>
   <h2>Josep Roura</h2>
   <p class="lead">Especialista en riesgo de terceros TIC y DORA, con experiencia evaluando proveedores tecnológicos en el sector financiero. Graduado en Ingeniería de Redes de Telecomunicación (UPF).</p>
   <p style="margin-top:14px;max-width:660px;color:var(--suave)">Desde dentro he visto qué separa una due diligence que se cierra en dos semanas de una que se alarga meses. Casi nunca es la tecnología: es cómo se responde, qué se evidencia y qué se propone. Eso es lo que llevamos a cada proveedor.</p>
   <div class="cta" style="margin-top:22px"><a class="btn btn-ghost" href="{LINKEDIN}" rel="noopener">Síguenos en LinkedIn</a></div>
  </div>
 </div>
</section>
<section>
 <div class="wrap">
  <p class="eyebrow">Cómo trabajamos</p>
  <h2>Seis compromisos que no cambian.</h2>
  <ol class="rules">
   <li><b>Nunca decimos que «cumples DORA».</b><span>La entidad regulada es tu cliente. Te preparamos para superar su evaluación, con respuestas y evidencias que se sostienen.</span></li>
   <li><b>Precio cerrado antes de empezar.</b><span>Alcance, plazo y precio por escrito. Si algo cambia, lo hablamos antes, no en la factura.</span></li>
   <li><b>Solo fuentes públicas.</b><span>Todo nuestro material sale del texto de DORA, sus normas técnicas, ISO 27001 y las guías de los supervisores. Y siempre decimos de dónde sale cada cosa.</span></li>
   <li><b>Confidencialidad desde el primer día.</b><span>Firmamos un acuerdo de confidencialidad antes de ver nada tuyo y trabajamos en tu propio espacio seguro.</span></li>
   <li><b>IA con criterio.</b><span>Usamos IA para entregar más rápido, solo con herramientas empresariales que no entrenan con tus datos. Todo lo que entregamos lo revisa un consultor.</span></li>
   <li><b>Neutrales.</b><span>No vendemos plataformas ni cobramos comisiones. Trabajamos con Vanta, Drata, cualquier otra herramienta o ninguna.</span></li>
  </ol>
 </div>
</section>
<section class="alt">
 <div class="wrap cols2">
  <div>
   <p class="eyebrow">Con quién trabajamos</p>
   <h2>Proveedores tecnológicos que venden a entidades financieras.</h2>
  </div>
  <div>
   <ul class="ticks">
    <li>Empresas SaaS B2B y proveedores de tecnología para fintech, insurtech y regtech</li>
    <li>MSPs, hosting y servicios gestionados</li>
    <li>Consultoras y desarrolladoras IT</li>
    <li>Proveedores de ciberseguridad</li>
   </ul>
   <p style="margin-top:18px;color:var(--suave)">Normalmente, de 10 a 250 personas y sin nadie dedicado a GRC. Trabajamos en castellano, catalán e inglés, desde Madrid y Barcelona, con proveedores de cualquier país que vendan a la UE. No trabajamos para entidades financieras.</p>
  </div>
 </div>
</section>
{section_cta_final()}
"""
    out += footer()
    write("/sobre/index.html", out)

# ---------------------------------------------------------------- contacto
NECESIDADES = ["Me ha llegado un cuestionario DORA", "Me han pedido un anexo DORA", "Datos para el registro de información", "Una auditoría de un cliente", "Prepararme antes de que me lo pidan", "Otra cosa"]
PLAZOS = ["Esta semana", "Este mes", "Este trimestre", "Sin fecha"]
TIPOS = ["Proveedor tecnológico (SaaS / MSP / hosting / consultora IT)", "Entidad financiera", "Otro"]

def contacto():
    opt = lambda xs: '<option value="">Elige una opción</option>' + "".join(f"<option>{esc(x)}</option>" for x in xs)
    reserva = (f'<div class="card"><h3>Reserva directamente</h3><p>Elige el hueco que te venga bien para una llamada de 30 minutos.</p><div class="cta" style="margin-top:16px"><a class="btn btn-primary" href="{BOOKING_URL}" data-track="click_booking">Ver huecos libres</a></div></div>'
               if BOOKING_URL else
               '<div class="card"><h3>¿Prefieres una llamada?</h3><p>Marca «Quiero una llamada de 30 minutos» en el formulario y te proponemos dos horarios.</p></div>')
    out = head("Contacto · Roura Consulting", "Cuéntanos qué te ha pedido tu cliente financiero y con qué plazo. Respuesta en un máximo de 2 días laborables.", "/contacto/")
    out += header("/contacto/")
    out += f"""<section class="page-hero">
 <div class="wrap">
  <p class="crumbs"><a href="/">Inicio</a><span>/</span>Contacto</p>
  <h1>Cuéntanos qué te ha llegado.</h1>
  <p class="lead">Un cuestionario, un anexo, una petición para el registro o un aviso de auditoría. Con el plazo y poco más, sabremos decirte por dónde empezar.</p>
 </div>
</section>
<section class="alt">
 <div class="wrap contact-grid">
  <div class="form-wrap">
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
    <div class="field"><label for="c-tipo">Tu empresa es…</label><select id="c-tipo" name="tipo_empresa" required>{opt(TIPOS)}</select></div>
    <div class="two">
     <div class="field"><label for="c-necesidad">Qué necesitas</label><select id="c-necesidad" name="necesidad" required>{opt(NECESIDADES)}</select></div>
     <div class="field"><label for="c-plazo">Plazo</label><select id="c-plazo" name="plazo">{opt(PLAZOS)}</select></div>
    </div>
    <div class="field"><label for="c-mensaje">Cuéntanos un poco más <span class="hint">(opcional)</span></label><textarea id="c-mensaje" name="mensaje" placeholder="Qué te han enviado, quién es tu cliente (tipo de entidad, no hace falta el nombre) y para cuándo lo necesitan."></textarea></div>
    <label class="check"><input type="checkbox" name="llamada"> <span>Quiero una llamada de 30 minutos (gratis).</span></label>
    <label class="check"><input type="checkbox" name="novedades"> <span>Quiero recibir por email las novedades DORA para proveedores (como mucho una vez al mes).</span></label>
    <label class="check"><input type="checkbox" name="privacidad" required> <span>He leído la <a href="/privacidad.html">política de privacidad</a>.</span></label>
    <div><button class="btn btn-primary" type="submit">Enviar</button></div>
    <p class="legal-mini">{LEGAL_MINI}</p>
   </form>
   <div class="form-msg" role="status" aria-live="polite"><h3></h3><p></p></div>
  </div>
  <aside class="contact-aside">
   {reserva}
   <div class="card"><h3>Por correo</h3><p><a href="mailto:{EMAIL}">{EMAIL}</a><br>Respondemos en un máximo de 2 días laborables.</p></div>
   <div class="card"><h3>Confidencialidad</h3><p>No hace falta que nos digas el nombre de tu cliente. Si seguimos adelante, firmamos un acuerdo de confidencialidad antes de ver ningún documento.</p></div>
  </aside>
 </div>
</section>
"""
    out += footer()
    write("/contacto/index.html", out)

# ---------------------------------------------------------------- blog
def blog():
    cards = "".join(post_card(a) for a in ARTICULOS)
    ld = [{"@context": "https://schema.org", "@type": "Blog", "name": "Blog de Roura Consulting", "url": SITE + "/blog/", "inLanguage": "es",
           "blogPost": [{"@type": "BlogPosting", "headline": a["title"], "url": f"{SITE}/blog/{a['slug']}/", "datePublished": a["date"]} for a in ARTICULOS]}]
    out = head("Blog · DORA para proveedores tecnológicos · Roura Consulting",
               "Artículos prácticos sobre DORA para proveedores que venden a entidades financieras: cuestionarios, art. 30, registro de información, auditorías y subcontratación.",
               "/blog/", jsonld=ld)
    out += header("/blog/")
    out += f"""<section class="page-hero">
 <div class="wrap">
  <p class="crumbs"><a href="/">Inicio</a><span>/</span>Blog</p>
  <h1>DORA, explicado para proveedores.</h1>
  <p class="lead">Lo que de verdad te van a pedir tus clientes financieros, con las fuentes enlazadas y sin jerga innecesaria.</p>
 </div>
</section>
<section class="alt" style="padding-top:56px">
 <div class="wrap">
  <div class="posts" style="margin-top:0">{cards}</div>
 </div>
</section>
<section id="novedades">
 <div class="wrap cols2">
  <div><p class="eyebrow">Novedades por email</p><h2>Un email al mes, como mucho.</h2><p class="lead">Cuando salga algo que cambie tu trabajo con clientes financieros, te lo contamos en cinco minutos de lectura.</p></div>
  {form_novedades("blog")}
 </div>
</section>
"""
    out += footer()
    write("/blog/index.html", out)

def articulo(a):
    by = {x["slug"]: x for x in ARTICULOS}
    rel = "".join(post_card(by[s]) for s in a["related"] if s in by)
    src = "".join(f'<li><a href="{u}" rel="noopener">{esc(t)}</a></li>' for t, u in a["sources"])
    if a["cta"] == "checklist":
        cta_box = '<div class="card"><p class="eyebrow" style="margin-bottom:8px">Gratis</p><h3>Checklist del art. 30</h3><p>Las 15 cláusulas explicadas para proveedores, con autoevaluación en 15 minutos.</p><a class="btn btn-primary" href="/checklist-art-30-dora-proveedores.pdf" download data-track="download_checklist">Descargar PDF</a></div>'
    else:
        cta_box = f'<div class="card"><p class="eyebrow" style="margin-bottom:8px">30 minutos, gratis</p><h3>¿Te ha llegado algo de esto?</h3><p>Cuéntanos qué te han pedido y con qué plazo. Sabrás qué hacer primero.</p><a class="btn btn-primary" href="{booking()}" data-track="click_booking">Reserva una llamada</a></div>'
    ld = [{"@context": "https://schema.org", "@type": "BlogPosting", "headline": a["title"], "description": a["desc"], "datePublished": a["date"], "dateModified": a["date"],
           "inLanguage": "es", "mainEntityOfPage": f"{SITE}/blog/{a['slug']}/", "image": SITE + "/assets/img/og-image.png",
           "author": {"@type": "Person", "name": "Josep Roura Fernández", "url": SITE + "/sobre/"}, "publisher": {"@id": SITE + "/#org"}},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "Inicio", "item": SITE + "/"},
              {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog/"},
              {"@type": "ListItem", "position": 3, "name": a["card"], "item": f"{SITE}/blog/{a['slug']}/"}]}]
    out = head(f"{a['title']} · Roura Consulting", a["desc"], f"/blog/{a['slug']}/", jsonld=ld, og_type="article")
    out += header("/blog/")
    out += f"""<article>
<section class="post-hero">
 <div class="wrap">
  <p class="crumbs"><a href="/">Inicio</a><span>/</span><a href="/blog/">Blog</a><span>/</span>{esc(a['category'])}</p>
  <h1>{esc(a['title'])}</h1>
  <p class="lead">{esc(a['desc'])}</p>
  <p class="byline mono">Josep Roura · {fecha_es(a['date'])} · {a['minutes']} min de lectura</p>
 </div>
</section>
<div class="wrap article">
 <div class="prose">
  {a['body'].strip()}
  <div class="sources"><h2>Fuentes</h2><ol>{src}</ol></div>
  <div class="author"><img src="/assets/img/favicon.svg" alt="" width="64" height="64"><p><b>Josep Roura</b> · Roura Consulting. Especialista en riesgo de terceros TIC y DORA. Este artículo es informativo y no sustituye al asesoramiento jurídico.</p></div>
 </div>
 <aside class="aside">
  {cta_box}
  <div class="card"><h3>Novedades DORA</h3><p>Como mucho un email al mes, escrito para proveedores.</p><a class="btn btn-ghost" href="/blog/#novedades">Apúntate</a></div>
 </aside>
</div>
</article>
<section class="alt">
 <div class="wrap">
  <div class="section-head"><div><p class="eyebrow">Sigue leyendo</p><h2>Relacionado.</h2></div><a class="more" href="/blog/">Todos los artículos</a></div>
  <div class="posts two">{rel}</div>
 </div>
</section>
{section_cta_final()}
"""
    out += footer()
    write(f"/blog/{a['slug']}/index.html", out)

def feed():
    items = ""
    for a in ARTICULOS:
        d = datetime.datetime.fromisoformat(a["date"] + "T09:00:00+01:00")
        items += f"""<item><title>{esc(a['title'])}</title><link>{SITE}/blog/{a['slug']}/</link><guid>{SITE}/blog/{a['slug']}/</guid><pubDate>{d.strftime('%a, %d %b %Y %H:%M:%S +0100')}</pubDate><description>{esc(a['desc'])}</description></item>\n"""
    write("/blog/feed.xml", f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0"><channel><title>Blog de Roura Consulting</title><link>{SITE}/blog/</link><description>DORA, explicado para proveedores tecnológicos.</description><language>es</language>
{items}</channel></rss>
""")

# ---------------------------------------------------------------- inglés
def english():
    out = head("Roura Consulting · DORA, from the supplier side",
               "We prepare technology suppliers to pass the DORA due diligence of banks, insurers and payment institutions. Diagnostic in 2–3 weeks at a fixed price.",
               "/en/", lang="en", jsonld=[ORG], alternates=[("es", "/"), ("en", "/en/"), ("x-default", "/")])
    out += header(lang="en")
    out += f"""<section class="hero">
 <div class="wrap grid">
  <div>
   <p class="eyebrow">DORA, from the supplier side</p>
   <h1>Pass your financial client's DORA due diligence.</h1>
   <p class="lead">We help SaaS companies, MSPs and technology suppliers answer the questionnaires, audits and contract annexes that banks, insurers and payment institutions now require. No GRC hire, in weeks, at a fixed price.</p>
   <div class="cta"><a class="btn btn-primary" href="{booking('en')}" data-track="click_booking">Book a 30-min call</a><a class="btn btn-ghost" href="#checklist">Get the Article 30 checklist</a></div>
   <p class="trust">Diagnostic in 2–3 weeks · Fixed price from €2,900 · English, Spanish and Catalan</p>
  </div>
  <div class="hero-art"><div class="panel" aria-hidden="true"><span class="b1"></span><span class="b2"></span><span class="b3"></span></div><div class="card-q" aria-label="Sample gap matrix">
   <p class="title">Sample gap matrix</p>
   <div class="row"><span>Service description and subcontracting</span><span class="pill ok">Covered</span></div>
   <div class="row"><span>Data and service locations</span><span class="pill ok">Covered</span></div>
   <div class="row"><span>Incident assistance at a pre-agreed cost</span><span class="pill mid">Partial</span></div>
   <div class="row"><span>Tested contingency plans</span><span class="pill mid">Partial</span></div>
   <div class="row"><span>Access, inspection and audit rights</span><span class="pill no">Missing</span></div>
   <div class="row"><span>Exit strategy and transition</span><span class="pill no">Missing</span></div>
  </div></div>
 </div>
 <div class="wrap"><div class="covers"><span class="k">What we cover</span><span>Art. 28 · ICT third-party risk</span><span>Art. 30 · contract clauses</span><span>Register of information</span><span>Subcontracting</span></div></div>
</section>
<section>
 <div class="wrap">
  <p class="eyebrow">The problem</p>
  <h2>DORA belongs to the bank. The work lands on you.</h2>
  <p class="lead">Since January 2025, EU financial entities answer to their supervisor for the risk of their technology suppliers. That work ends up in your inbox.</p>
  <div class="cols3">
   <div class="box"><p class="num">01</p><h3>Endless questionnaires</h3><p>Hundreds of questions on security, continuity, incidents and subcontracting. Every bank has its own.</p></div>
   <div class="box"><p class="num">02</p><h3>DORA annexes</h3><p>Audit, notification, testing and exit clauses that bind your team for years.</p></div>
   <div class="box"><p class="num">03</p><h3>Stalled deals</h3><p>Until the due diligence is closed, the contract is not signed. And nobody on your team has time for this.</p></div>
  </div>
 </div>
</section>
<section id="services" class="alt">
 <div class="wrap">
  <p class="eyebrow">Services</p>
  <h2>Fixed-scope packages. No hourly billing.</h2>
  <div class="cols3 svc">
   <div class="box featured"><span class="tag">The first step</span><h3>DORA Diagnostic</h3><p>Know exactly what your client will ask for, what you are missing and what to do first.</p><p class="price">€2,900 <small>excl. VAT</small></p><ul class="ticks"><li>Review of your contracts against Article 30</li><li>Questionnaire mapped to DORA and ISO 27001</li><li>Prioritised gap matrix</li><li>Report and 90-day action plan</li></ul><p class="meta">2–3 weeks · 4–6 h of your team's time</p></div>
   <div class="box"><h3>Questionnaire and evidence kit</h3><p>Answer once and reuse it with the next bank.</p><p class="price">€1,900 <small>excl. VAT</small></p><ul class="ticks"><li>Tailored answer library</li><li>Baseline policies: security, continuity, incidents, subcontracting and exit</li><li>Evidence index</li><li>Data sheet for your client's register of information</li></ul><p class="meta">2–3 weeks · Bundle with the diagnostic: €4,400</p></div>
   <div class="box"><h3>Fractional GRC</h3><p>Your external third-party risk lead, without a new hire.</p><p class="price">€750 <small>/ month, excl. VAT</small></p><ul class="ticks"><li>New questionnaires and requests</li><li>Evidence kept up to date</li><li>Support during your clients' audits</li><li>Quarterly report for management</li></ul><p class="meta">6-month minimum · up to 10 h a month</p></div>
  </div>
  <p class="note"><b>Extended DORA + ISO 27001 Diagnostic (€3,900):</b> the diagnostic plus a check against Annex A of ISO/IEC 27001:2022 and a roadmap towards certification. <b>DORA annex support (€950):</b> an operational review of the clauses and workable counter-proposals. Legal drafting is done by a partner lawyer, who invoices separately.</p>
 </div>
</section>
<section id="how">
 <div class="wrap">
  <p class="eyebrow">How we work</p>
  <h2>From the first call to the report in 2–3 weeks.</h2>
  <div class="steps">
   <div class="step"><b>1. Fit call</b><span>30 min, free. What you received and the deadline.</span></div>
   <div class="step"><b>2. Proposal</b><span>Scope, price and delivery date within 48 hours.</span></div>
   <div class="step"><b>3. Analysis</b><span>Contracts, two interviews and our questionnaire.</span></div>
   <div class="step"><b>4. Delivery</b><span>Gap matrix, report and 90-day plan.</span></div>
   <div class="step"><b>5. Follow-up</b><span>30-day review and the bank's follow-up questions answered.</span></div>
  </div>
 </div>
</section>
<section class="dark">
 <div class="wrap cols2">
  <div><p class="eyebrow">Why Roura Consulting</p><h2>We know what the assessor looks for.</h2><p class="lead">The difference between an answer that closes the topic and one that opens ten more questions is not the wording. It is judgement.</p></div>
  <div class="stack">
   <div class="box"><h3>An assessor's eye</h3><p>Hands-on experience assessing ICT suppliers inside the financial sector.</p></div>
   <div class="box"><h3>Outcomes, not hours</h3><p>Scope, timeline and price agreed before we start.</p></div>
   <div class="box"><h3>Proportionate</h3><p>What your client requires, done well. No paperwork you will never use.</p></div>
   <div class="box"><h3>Neutral</h3><p>We work with your platform (Vanta, Drata or another) or with none.</p></div>
  </div>
 </div>
</section>
<section>
 <div class="wrap founder">
  <div class="avatar"><img src="/assets/img/favicon.svg" alt="" width="150" height="150"></div>
  <div><p class="eyebrow">Who is behind it</p><h2>Josep Roura</h2><p class="lead">ICT third-party risk and DORA specialist, with experience assessing technology suppliers in the financial sector. BEng in Telecommunication Network Engineering (Universitat Pompeu Fabra). I founded Roura Consulting to help the other side of the table: the suppliers who have to pass those assessments.</p><div class="cta" style="margin-top:20px"><a class="btn btn-ghost" href="{LINKEDIN}" rel="noopener">Follow us on LinkedIn</a></div></div>
 </div>
</section>
<section id="checklist" class="alt">
 <div class="wrap">
  <div class="lead-magnet">
   <div><p class="eyebrow">Free resource</p><h2>DORA Article 30 checklist for suppliers</h2><p class="lead">The clauses your financial client must include in your contract, explained from the supplier's point of view, with what you should have ready for each one.</p><div class="cta"><a class="btn btn-primary" href="/en/dora-article-30-checklist-suppliers.pdf" download data-track="download_checklist_en">Download PDF</a></div></div>
   <div class="doc"><p><b>Inside</b></p><p class="li">The 9 clauses required in every contract</p><p class="li">The 6 extra ones if you support critical or important functions</p><p class="li">What evidence to prepare for each</p><p class="li">A 15-minute self-assessment</p></div>
  </div>
 </div>
</section>
<section id="faq">
 <div class="wrap faq">
  <p class="eyebrow">FAQ</p>
  <h2>What suppliers usually ask</h2>
  <details><summary>Does DORA apply to my company?</summary><p>DORA applies to financial entities, but they must pass contractual and control requirements on to their ICT suppliers. If your client is an EU financial entity, they will ask you anyway.</p></details>
  <details><summary>I already have ISO 27001 or SOC 2. Does it help?</summary><p>It saves a lot of work. We start from what you have and focus on what DORA adds: subcontracting, exit, incident assistance, access and audit, data location and testing.</p></details>
  <details><summary>Do you certify that I comply with DORA?</summary><p>No, and nobody should promise that: the regulated entity is your client. We prepare you to pass their assessment with solid answers, evidence and contracts.</p></details>
  <details><summary>How much of my team's time do you need?</summary><p>About 4–6 hours for the diagnostic: kick-off, two interviews and the closing session.</p></details>
  <details><summary>How do you handle our information?</summary><p>We sign an NDA from day one and work in your own secure workspace. We only use enterprise AI tools that do not train on your data, and a consultant reviews everything.</p></details>
  <details><summary>Do you work outside Spain?</summary><p>Yes, in English, Spanish and Catalan, with suppliers from any country that sell to EU financial entities.</p></details>
 </div>
</section>
<section id="contact" class="dark">
 <div class="wrap cols2">
  <div><p class="eyebrow">Next step</p><h2>Received a DORA questionnaire or annex?</h2><p class="lead">Tell us what you were asked for and the deadline. In 30 minutes you will know what to do first. Free, no strings attached.</p></div>
  <div class="form-wrap">
   <form class="form" data-form="contacto" novalidate>
    <div class="hp" aria-hidden="true"><label>Leave empty <input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>
    <div class="two"><div class="field"><label for="e-nombre">Name</label><input id="e-nombre" type="text" name="nombre" autocomplete="name" required></div><div class="field"><label for="e-email">Work email</label><input id="e-email" type="email" name="email" autocomplete="email" required></div></div>
    <div class="field"><label for="e-empresa">Company</label><input id="e-empresa" type="text" name="empresa" autocomplete="organization" required></div>
    <div class="field"><label for="e-mensaje">What did you receive, and when is it due?</label><textarea id="e-mensaje" name="mensaje" required></textarea></div>
    <label class="check"><input type="checkbox" name="llamada" checked> <span>I would like a free 30-minute call.</span></label>
    <label class="check"><input type="checkbox" name="privacidad" required> <span>I have read the <a href="/privacidad.html">privacy policy</a> (in Spanish).</span></label>
    <div><button class="btn btn-primary" type="submit">Send</button></div>
    <p class="legal-mini" style="color:var(--niebla);border-color:var(--filete-osc)">Controller: Josep Roura Fernández (Roura Consulting). Purpose: to answer your enquiry. Basis: your request. Processors: Zapier and Notion, which may process data in the US with safeguards. Rights: access, rectification, erasure and others at hola@rouraconsulting.es.</p>
   </form>
   <div class="form-msg" role="status" aria-live="polite"><h3></h3><p></p></div>
  </div>
 </div>
</section>
"""
    out += footer("en")
    write("/en/index.html", out)

# ---------------------------------------------------------------- legales
def legal_page(path, title, desc, body):
    out = head(f"{title} · Roura Consulting", desc, path, noindex=True)
    out += header()
    out += f"""<section class="page-hero"><div class="wrap"><p class="crumbs"><a href="/">Inicio</a><span>/</span>{esc(title)}</p><h1>{esc(title)}</h1><p class="lead mono" style="font-size:.85rem">Última actualización: {fecha_es(TODAY.isoformat())}</p></div></section>
<section class="alt"><div class="wrap legal">{body}</div></section>
"""
    out += footer()
    write(path, out)

TITULAR = """<p>Titular: Josep Roura Fernández (nombre comercial: Roura Consulting)<br>NIF: 41667443E<br>Domicilio: Madrid y Barcelona (España)<br>Correo electrónico: <a href="mailto:hola@rouraconsulting.es">hola@rouraconsulting.es</a></p>"""

def legales():
    legal_page("/aviso-legal.html", "Aviso legal", "Datos identificativos del titular de rouraconsulting.es y condiciones de uso.", f"""
<h2>1. Datos identificativos</h2><p>En cumplimiento del artículo 10 de la Ley 34/2002, de servicios de la sociedad de la información y de comercio electrónico (LSSI-CE), se informa de los datos del titular de este sitio web:</p>{TITULAR}
<h2>2. Objeto</h2><p>Este sitio web informa sobre los servicios de consultoría de riesgo de terceros TIC que presta Roura Consulting a proveedores tecnológicos que trabajan con entidades financieras. El uso del sitio implica la aceptación de este aviso legal.</p>
<h2>3. Naturaleza de la información</h2><p>Los contenidos de este sitio, incluido el blog, tienen carácter informativo y general. No constituyen asesoramiento jurídico ni certifican el cumplimiento de ninguna norma por parte de terceros. Las referencias a normativa se basan en fuentes públicas y pueden quedar desactualizadas.</p>
<h2>4. Propiedad intelectual e industrial</h2><p>Los textos, el logotipo, el diseño y los materiales descargables de este sitio pertenecen a su titular o se usan con licencia. Se permite su consulta y descarga para uso interno; no se permite su reproducción, distribución o transformación con fines comerciales sin autorización escrita.</p>
<h2>5. Responsabilidad</h2><p>El titular no se hace responsable de los daños derivados del uso de la información de este sitio ni de los contenidos de sitios de terceros enlazados.</p>
<h2>6. Legislación aplicable</h2><p>Este aviso se rige por la legislación española. Para cualquier controversia, las partes se someten a los juzgados y tribunales que correspondan conforme a la normativa aplicable.</p>""")

    legal_page("/privacidad.html", "Política de privacidad", "Cómo trata Roura Consulting los datos personales de quienes contactan a través de rouraconsulting.es.", f"""
<h2>1. Responsable del tratamiento</h2>{TITULAR}
<h2>2. Qué datos tratamos y para qué</h2><ul>
<li><b>Formulario de contacto y reservas de llamada:</b> nombre, correo, empresa, cargo, tipo de empresa, qué necesitas, plazo y el contenido de tu mensaje, para responderte y preparar la llamada. Base jurídica: tu solicitud y nuestro interés legítimo en atenderla (art. 6.1.b y 6.1.f RGPD).</li>
<li><b>Novedades por email:</b> nombre y correo, para enviarte como mucho un email al mes con novedades sobre DORA para proveedores. Base jurídica: tu consentimiento (art. 6.1.a RGPD y art. 21 LSSI-CE), que puedes retirar en cualquier momento respondiendo a cualquier email o escribiendo a hola@rouraconsulting.es.</li>
<li><b>Clientes:</b> datos de contacto profesional de las personas que intervienen en un encargo, para prestar el servicio y facturar. Base jurídica: ejecución del contrato y obligaciones legales (art. 6.1.b y 6.1.c RGPD).</li>
<li><b>Portal de clientes:</b> nombre, correo, cargo, respuestas, documentos y mensajes que se comparten en un encargo, persona de contacto en sus clientes financieros si la indican, y registro de accesos, entregas, descargas y aprobaciones, para prestar el servicio y proteger la información. Solo se accede por invitación. Base jurídica: ejecución del contrato e interés legítimo en la seguridad (art. 6.1.b y 6.1.f RGPD).</li>
<li><b>Contactos profesionales:</b> datos públicos de perfil profesional (nombre, cargo, empresa) para comunicaciones relacionadas con nuestros servicios, siempre que la normativa lo permita y con opción de oposición en cada comunicación. Base jurídica: interés legítimo (art. 6.1.f RGPD).</li>
<li><b>Analítica web:</b> solo si aceptas las cookies, datos de navegación agregados mediante Google Analytics para saber qué páginas son útiles. Base jurídica: tu consentimiento (art. 6.1.a RGPD y art. 22.2 LSSI-CE). Más detalle en la <a href="/cookies.html">política de cookies</a>.</li></ul>
<h2>3. Conservación</h2><p>Los datos de contacto se conservan mientras dure la relación y, después, durante los plazos legales de prescripción. Los datos para las novedades, hasta que te des de baja. Los datos de facturación, durante los plazos que fija la normativa fiscal y mercantil. Los datos del portal, hasta el cierre del encargo; después se borran y entregamos un certificado.</p>
<h2>4. Destinatarios y encargados</h2><p>No cedemos tus datos a terceros salvo obligación legal. Usamos proveedores que tratan datos por nuestra cuenta con contrato de encargo:</p><ul>
<li><b>Google (Google Workspace):</b> correo electrónico, calendario y almacenamiento de documentos.</li>
<li><b>Zapier:</b> recibe los formularios de la web y los guarda en nuestra herramienta de seguimiento.</li>
<li><b>Notion:</b> registro de contactos, reuniones y encargos.</li>
<li><b>Cal.com:</b> reserva de llamadas.</li>
<li><b>Google Analytics (Google Ireland Limited):</b> analítica web, solo con tu consentimiento.</li>
<li><b>GitHub:</b> alojamiento de esta web.</li>
<li><b>Supabase:</b> base de datos, acceso y archivos del portal de clientes, alojados en la Unión Europea (París).</li>
<li>Una gestoría, cuando se contrate, para la contabilidad y la facturación.</li></ul>
<p>Algunos de estos proveedores pueden tratar datos fuera del Espacio Económico Europeo, en particular en Estados Unidos. En ese caso, la transferencia se ampara en una decisión de adecuación de la Comisión Europea (como el Marco de Privacidad de Datos UE-EE. UU.) o en cláusulas contractuales tipo.</p>
<h2>5. Tus derechos</h2><p>Puedes ejercer tus derechos de acceso, rectificación, supresión, oposición, limitación del tratamiento y portabilidad, y retirar tu consentimiento, escribiendo a <a href="mailto:hola@rouraconsulting.es">hola@rouraconsulting.es</a>. Si consideras que no hemos atendido correctamente tu solicitud, puedes reclamar ante la Agencia Española de Protección de Datos (<a href="https://www.aepd.es">www.aepd.es</a>).</p>
<h2>6. Seguridad</h2><p>Aplicamos medidas técnicas y organizativas adecuadas: cifrado, doble factor de autenticación y acceso restringido. La información de los clientes se trabaja preferentemente en sus propios espacios.</p>""")

    legal_page("/cookies.html", "Política de cookies", "Qué cookies usa rouraconsulting.es y cómo aceptarlas, rechazarlas o cambiar de opinión.", """
<h2>¿Qué cookies usa esta web?</h2><p>Esta web solo usa cookies de analítica de Google Analytics, y <b>solo si las aceptas</b> en el aviso que aparece en tu primera visita. Si las rechazas o no respondes, no se instala ninguna. No usamos cookies de publicidad ni de redes sociales.</p>
<div class="table-wrap"><table><thead><tr><th>Cookie</th><th>Proveedor</th><th>Finalidad</th><th>Duración</th></tr></thead><tbody>
<tr><td class="n">_ga</td><td>Google Analytics</td><td>Distinguir visitantes de forma anónima para contar visitas.</td><td>2 años</td></tr>
<tr><td class="n">_ga_7KHDB3LSTW</td><td>Google Analytics</td><td>Mantener el estado de la sesión de analítica.</td><td>2 años</td></tr>
</tbody></table></div>
<p style="margin-top:1em">Además, la web guarda en tu navegador (almacenamiento local, no es una cookie) tu decisión sobre las cookies durante 12 meses, para no volver a preguntarte. Es necesario para que el aviso funcione y no se usa para nada más. El portal de clientes guarda la sesión en la propia pestaña del navegador, solo para mantenerte dentro; desaparece al cerrarla. En el portal no hay analítica.</p>
<h2>¿Cómo cambio de opinión?</h2><p>Pulsa <button class="linkbtn" type="button" data-cookie-settings style="color:var(--l);text-decoration:underline">Configurar cookies</button> (también al pie de todas las páginas) y elige de nuevo. Si las rechazas después de haberlas aceptado, borramos las cookies de Google Analytics de este sitio. También puedes borrarlas o bloquearlas desde la configuración de tu navegador.</p>
<h2>Más información</h2><p>Google Analytics lo presta Google Ireland Limited. Puedes consultar cómo trata Google los datos en <a href="https://policies.google.com/technologies/partner-sites" rel="noopener">policies.google.com</a>. Para todo lo demás, consulta nuestra <a href="/privacidad.html">política de privacidad</a>.</p>""")

# ---------------------------------------------------------------- otros
def notfound():
    out = head("Página no encontrada · Roura Consulting", "Esta página no existe.", "/404.html", noindex=True)
    out += header()
    out += """<section class="page-hero"><div class="wrap"><p class="eyebrow">Error 404</p><h1>Esta página no existe.</h1><p class="lead">Puede que el enlace esté mal escrito o que la hayamos movido.</p><div class="cta" style="margin-left:calc(var(--h1)*.535)"><a class="btn btn-primary" href="/">Ir al inicio</a><a class="btn btn-ghost" href="/blog/">Ver el blog</a></div></div></section>
"""
    out += footer()
    write("/404.html", out)

def sitemap():
    urls = ["/", "/servicios/", "/checklist-art-30/", "/blog/", "/sobre/", "/contacto/", "/en/"] + [f"/blog/{a['slug']}/" for a in ARTICULOS]
    body = "".join(f"<url><loc>{SITE}{u}</loc><lastmod>{TODAY.isoformat()}</lastmod></url>\n" for u in urls)
    write("/sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{body}</urlset>\n')
    write("/robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")

def js():
    with open(os.path.join(ROOT, "_fuente", "site.template.js"), encoding="utf-8") as f:
        src = f.read()
    write("/assets/js/site.js", src.replace("__CONFIG__", json.dumps(CONFIG)))

if __name__ == "__main__":
    js(); home(); servicios(); checklist(); sobre(); contacto(); blog()
    for a in ARTICULOS:
        articulo(a)
    feed(); english(); legales(); notfound(); sitemap()
    print("Web generada.")
