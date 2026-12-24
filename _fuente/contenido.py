# -*- coding: utf-8 -*-
"""Contenido de rouraconsulting.es: configuración, servicios, preguntas, cláusulas y textos legales.

Lo usa _fuente/build.py, que genera la web. Cambia aquí el contenido y vuelve a generar.
"""
import datetime, os

# ---------------------------------------------------------------- configuración
CONFIG = {
    "ga": "G-7KHDB3LSTW",   # Google Analytics 4 (solo se carga si el visitante acepta)
    "altas": "https://nkwtmxppztvunrphwnpx.supabase.co/rest/v1/rpc/alta_novedades",  # altas al correo semanal (Supabase, París)
    "altas_key": "sb_publishable_DAOQTLYNxgG2OiHoo9Y0ZQ_k9hnYSXj",                    # clave pública: solo permite dar de alta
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

LEGAL_MINI = ("Responsable: Josep Roura Fernández (Roura Consulting). Finalidad: responder a tu consulta y, solo si lo marcas, enviarte novedades. "
              "Base: tu solicitud y tu consentimiento. Encargados: Zapier y Notion, que pueden tratar datos en EE. UU. con garantías. "
              "Derechos: acceso, rectificación, supresión y otros en hola@rouraconsulting.es. Más información en la <a href=\"/privacidad.html\">política de privacidad</a>.")

LEGAL_NEWS = ("Responsable: Josep Roura Fernández (Roura Consulting). Finalidad: enviarte el correo semanal. Base: tu consentimiento. "
              "Encargado: Supabase, con los datos en la Unión Europea. Derechos y baja en hola@rouraconsulting.es.")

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
       "address": {"@type": "PostalAddress", "addressLocality": "Madrid", "addressCountry": "ES"}}

SERVICIOS = [
    {"id": "diagnostico", "tag": "El primer paso", "name": "Diagnóstico DORA para proveedores",
     "pitch": "Sabes exactamente qué te va a pedir tu cliente, qué te falta y qué hacer primero.",
     "para": "Te ha llegado un cuestionario o un anexo DORA, renuevas contrato con una entidad financiera o quieres entrar en su panel de proveedores.",
     "incluye": ["Revisión de tus contratos frente al art. 30 de DORA", "Dos entrevistas con tu equipo (dirección y técnico)", "Nuestro cuestionario propio, mapeado a DORA e ISO 27001", "Matriz de brechas priorizada por impacto en tu cliente", "Informe ejecutivo y plan de acción a 90 días", "Sesión de cierre y revisión a los 30 días"],
     "plazo": "2–3 semanas", "equipo": "4–6 horas de tu equipo",
     "nota": "Si tienes ISO 27001 o SOC 2, partimos de ahí y nos centramos en lo que DORA pide además."},
    {"id": "ampliado", "tag": "Si buscas ISO 27001", "name": "Diagnóstico ampliado DORA + ISO 27001",
     "pitch": "El diagnóstico DORA más tu punto de partida hacia ISO 27001, en un solo trabajo.",
     "para": "Quieres certificarte en ISO 27001 en los próximos meses, o tus clientes empiezan a pedirlo además de DORA.",
     "incluye": ["Todo lo del Diagnóstico DORA", "Contraste con los controles del Anexo A de ISO/IEC 27001:2022", "Hoja de ruta hacia la certificación, con prioridades compartidas con DORA"],
     "plazo": "Se concreta en la propuesta (en 48 horas)", "equipo": "Algo más que el Diagnóstico DORA: se concreta en la propuesta",
     "nota": "No certificamos: eso lo hace una entidad de certificación acreditada. Te dejamos preparado para ir a por ella."},
    {"id": "kit", "tag": "Reutilizable", "name": "Kit de cuestionarios y evidencias",
     "pitch": "Responde una vez y reutilízalo con el siguiente banco.",
     "para": "Recibes cuestionarios parecidos de varios clientes y cada vez empiezas de cero.",
     "incluye": ["Biblioteca de respuestas adaptada a tu servicio", "Políticas mínimas: seguridad, continuidad, incidentes, subcontratación y salida", "Índice de evidencias: qué documento demuestra cada respuesta", "Ficha de datos para el registro de información de tus clientes"],
     "plazo": "2–3 semanas", "equipo": "Se concreta en la propuesta",
     "nota": "Pack Proveedor Listo: diagnóstico y kit juntos, con alcance y precio cerrados en la propuesta."},
    {"id": "anexo", "tag": "Negociación", "name": "Apoyo en el anexo DORA",
     "pitch": "Firmas un anexo que puedes cumplir, sin bloquear la venta.",
     "para": "Tu cliente te ha enviado un anexo DORA para firmar y no sabes qué aceptar, qué matizar y qué contraproponer.",
     "incluye": ["Revisión operativa de cada cláusula frente a lo que de verdad puedes cumplir", "Contrapropuestas viables: auditoría, preavisos, asistencia en incidentes, salida", "Argumentos para la reunión con tu cliente"],
     "plazo": "A medida del calendario de tu negociación", "equipo": "Se concreta en la propuesta",
     "nota": "La redacción legal la hace un abogado aliado, que factura aparte."},
    {"id": "grc", "tag": "Continuo", "name": "GRC a tiempo parcial",
     "pitch": "Tu responsable externo de riesgo de terceros, sin contratar a nadie.",
     "para": "Vendes a varias entidades financieras y las peticiones no paran: cuestionarios, datos para el registro, auditorías.",
     "incluye": ["Cuestionarios y peticiones nuevas de tus clientes", "Evidencias y políticas siempre al día", "Acompañamiento en las auditorías de tus clientes", "Informe trimestral para dirección"],
     "plazo": "Mínimo 6 meses", "equipo": "Hasta 10 horas al mes de nuestro tiempo",
     "nota": "Lo habitual es empezar con un diagnóstico y seguir con la cuota."},
]

ART30_2 = ["Descripción clara de los servicios y condiciones de subcontratación", "Lugares de prestación del servicio y de tratamiento de los datos", "Disponibilidad, autenticidad, integridad y confidencialidad de los datos", "Acceso, recuperación y devolución de los datos al terminar", "Descripción de los niveles de servicio", "Asistencia en incidentes TIC sin coste adicional o a coste fijado", "Cooperación con las autoridades competentes", "Derechos de terminación y plazos mínimos de preaviso", "Participación en programas de concienciación y formación"]
ART30_3 = ["Niveles de servicio con objetivos medibles", "Preavisos y obligación de informar de cambios", "Planes de contingencia implantados y probados", "Participación en las pruebas TLPT del cliente", "Derechos de acceso, inspección y auditoría", "Estrategia de salida con periodo de transición"]

NECESIDADES = ["Me ha llegado un cuestionario DORA", "Me han pedido un anexo DORA", "Datos para el registro de información", "Una auditoría de un cliente", "Prepararme antes de que me lo pidan", "Otra cosa"]
PLAZOS = ["Esta semana", "Este mes", "Este trimestre", "Sin fecha"]
TIPOS = ["Proveedor tecnológico (SaaS / MSP / hosting / consultora IT)", "Entidad financiera", "Otro"]

# ---------------------------------------------------------------- legales
# build.py asigna aquí su plantilla antes de llamar a legales().
legal_page = None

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
<li><b>Novedades por email:</b> tu correo, para enviarte como mucho un correo a la semana sobre DORA para proveedores. Guardamos también la fecha y el texto de tu consentimiento, el idioma y la página o campaña desde la que te apuntas, para poder demostrarlo y saber qué contenidos son útiles. Base jurídica: tu consentimiento (art. 6.1.a RGPD y art. 21 LSSI-CE), que puedes retirar en cualquier momento respondiendo a cualquier email o escribiendo a hola@rouraconsulting.es.</li>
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
<li><b>Supabase:</b> base de datos, acceso y archivos del portal de clientes, y altas al correo semanal, alojados en la Unión Europea (París).</li>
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
<h2>¿Cómo cambio de opinión?</h2><p>Pulsa <button class="linkbtn" type="button" data-cookie-settings>Configurar cookies</button> (también al pie de todas las páginas) y elige de nuevo. Si las rechazas después de haberlas aceptado, borramos las cookies de Google Analytics de este sitio. También puedes borrarlas o bloquearlas desde la configuración de tu navegador.</p>
<h2>Más información</h2><p>Google Analytics lo presta Google Ireland Limited. Puedes consultar cómo trata Google los datos en <a href="https://policies.google.com/technologies/partner-sites" rel="noopener">policies.google.com</a>. Para todo lo demás, consulta nuestra <a href="/privacidad.html">política de privacidad</a>.</p>""")

