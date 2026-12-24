# -*- coding: utf-8 -*-
"""Artículos del blog de rouraconsulting.es.

Cada artículo sale de una publicación de LinkedIn con «Datos comprobados» en Notion
(Contenido LinkedIn). Regla 4: solo fuentes públicas, y cada una enlazada en «Fuentes».
Para añadir un artículo: copia un bloque, cambia los campos y ejecuta build.py.
"""

DORA = ("Reglamento (UE) 2022/2554 sobre la resiliencia operativa digital del sector financiero (DORA)", "https://eur-lex.europa.eu/eli/reg/2022/2554/oj")
RD_1773 = ("Reglamento Delegado (UE) 2024/1773: política sobre acuerdos contractuales TIC que soportan funciones esenciales o importantes", "https://eur-lex.europa.eu/eli/reg_del/2024/1773/oj")
RD_532 = ("Reglamento Delegado (UE) 2025/532: subcontratación de servicios TIC que soportan funciones esenciales o importantes", "https://eur-lex.europa.eu/eli/reg_del/2025/532/oj")
RE_2956 = ("Reglamento de Ejecución (UE) 2024/2956: plantillas del registro de información", "https://eur-lex.europa.eu/eli/reg_impl/2024/2956/oj")
# Fuentes de los artículos programados (dic 2026 – feb 2027)
BDE_REDSYS = ("Banco de España, nota de prensa del 16 de diciembre de 2026: orientaciones para la protección de la clientela ante ciberincidentes", "https://www.bde.es/f/webbe/GAP/Secciones/SalaPrensa/NotasInformativas/26/presbe2026-120.pdf")
ELPAIS_REDSYS = ("El País, 14 de diciembre de 2026: Redsys reconoce un ciberataque que habría comprometido datos de tarjetas bancarias", "https://elpais.com/economia/2026-12-14/redsys-reconoce-un-ciberataque-que-habria-comprometido-los-datos-de-hasta-tres-millones-de-tarjetas-bancarias.html")
XATAKA_REDSYS = ("Xataka: Redsys confirma un ciberataque con unas 500.000 tarjetas bancarias potencialmente afectadas", "https://www.xataka.com/seguridad/redsys-confirma-ciberataque-unas-500-000-tarjetas-bancarias-potencialmente-afectadas-espana")
ELDIARIO_REDSYS = ("elDiario.es, 14 de diciembre de 2026: un ciberataque contra Redsys roba los datos de al menos medio millón de tarjetas", "https://www.eldiario.es/1_d199e7")
THINKBIG_REDSYS = ("Think Big (Telefónica): ciberataque a Redsys en pleno Black Friday, qué ha pasado", "https://blogthinkbig.com/ciberataque-redsys-tarjetas-bancarias-espana")
CNMV_2025 = ("CNMV, guía de reporte del registro de información de proveedores TIC (20 de febrero de 2025)", "https://cnmv.es/DocPortal/Ciberseguridad/Comunicacion_registro_proveedores_es.pdf")
CNMV_2026 = ("CNMV, guía operativa de reporte del registro de información de proveedores TIC (2026)", "https://internet.cnmv.es/DocPortal/Ciberseguridad/ProcOperRepRegProvDORA2026.pdf")
BDE_VALIDACIONES = ("Banco de España, cuadernillo de validaciones del registro de información DORA (taxonomía DORA 4.0)", "https://www.bde.es/f/webbe/INF/MenuVertical/Supervision/Normativa_y_criterios/informacion/info_reg_DORA/Cuadernillo_Validaciones_DORA.pdf")
ESAS_INCIDENTES = ("EBA, EIOPA y ESMA, informe conjunto de 3 de junio de 2026 sobre los incidentes TIC graves de 2025 (JC 2026 16)", "https://eba.europa.eu/sites/default/files/2026-06/29b60c21-4ff3-4e1e-9308-7c8225d5cc01/ESAs%202025%20report%20on%20major%20ICT-related%20incidents.pdf")
RD_301 = ("Reglamento Delegado (UE) 2025/301: contenido y plazos de la notificación de incidentes TIC graves", "https://eur-lex.europa.eu/eli/reg_del/2025/301/oj")
RD_1772 = ("Reglamento Delegado (UE) 2024/1772: criterios de clasificación de los incidentes TIC", "https://eur-lex.europa.eu/eli/reg_del/2024/1772/oj")
ISO_27001 = ("ISO/IEC 27001:2022, Organización Internacional de Normalización", "https://www.iso.org/standard/27001")
CRA = ("Reglamento (UE) 2024/2847 de ciberresiliencia (Cyber Resilience Act)", "https://eur-lex.europa.eu/eli/reg/2024/2847/oj")
CRA_NOTIF = ("Comisión Europea: Cyber Resilience Act, obligaciones de notificación", "https://digital-strategy.ec.europa.eu/en/policies/cra-reporting")
AI_ACT = ("Reglamento (UE) 2024/1689 de inteligencia artificial (AI Act)", "https://eur-lex.europa.eu/eli/reg/2024/1689/oj")
AI_OMNIBUS_WC = ("White & Case, 2026: el AI Omnibus (Reglamento (UE) 2026/1744) entra en vigor y modifica el AI Act", "https://www.whitecase.com/insight-alert/eu-ai-omnibus-enters-force-amending-ai-act")
AI_OMNIBUS_OR = ("Orrick, 29 de julio de 2026: el AI Omnibus fija el 2 de diciembre de 2027 para los sistemas de alto riesgo del anexo III", "https://www.orrick.com/en/Insights/2026/07/EU-AI-Act-Update-Digital-Omnibus-Finalizes-8-Compliance-Changes")
GCP_TECHREPUBLIC = ("TechRepublic, 21 de octubre de 2026: la caída de Google Cloud en Londres afecta a servicios bancarios", "https://www.techrepublic.com/article/news-google-cloud-london-outage-emea-uk/")
GCP_ITPRO = ("ITPro: la caída de Google Cloud explicada (zona europe-west2-b, Londres)", "https://www.itpro.com/infrastructure/the-google-cloud-outage-explained-what-happened-who-was-affected-and-what-can-we-learn-from-the-incident")
ESAS_2027 = ("EBA, EIOPA y ESMA, nota de prensa del 16 de diciembre de 2026 con la designación de 19 proveedores TIC críticos", "https://www.eba.europa.eu/publications-and-media/press-releases/eba-eiopa-and-esma-designate-19-ict-third-party-providers-critical-based-their-2026-dora-designation")

ARTICULOS = [
    {
        "slug": "dora-no-es-tu-reglamento",
        "title": "DORA no es tu reglamento (pero sí tu problema)",
        "card": "DORA no es tu reglamento (pero sí tu problema)",
        "desc": "Si vendes tecnología a bancos, aseguradoras o entidades de pago, DORA no te regula directamente. Te llega por cuatro vías. Cuáles son y qué tener preparado.",
        "category": "DORA para proveedores",
        "big": "4 vías",
        "date": "2026-12-21",
        "minutes": 5,
        "cta": "reserva",
        "related": ["funcion-esencial-o-importante", "registro-de-informacion-datos-proveedor"],
        "sources": [DORA, ESAS_2027, RE_2956],
        "body": """
<p>«DORA no nos aplica, no somos un banco.» Técnicamente, es verdad. Comercialmente, es una de las frases más caras que puede decir un proveedor tecnológico.</p>

<h2>Quién está obligado de verdad</h2>
<p>DORA, el Reglamento (UE) 2022/2554, se aplica desde el 17 de enero de 2025 a las entidades financieras de la Unión: bancos, aseguradoras, entidades de pago, gestoras y el resto de la lista del reglamento. Ellas son las reguladas.</p>
<p>Los proveedores tecnológicos solo quedan bajo supervisión europea directa si los designan como críticos. Para 2027 son 19, y en esa lista están nombres como Amazon Web Services, Google Cloud, Microsoft, SAP o IBM. Si eres una empresa SaaS de 30 personas, no vas a estar.</p>
<p>Pero DORA deja claro que la entidad financiera sigue siendo plenamente responsable de cumplir aunque contrate servicios TIC con terceros. Y tiene que poder demostrárselo a su supervisor. Ahí entras tú.</p>

<h2>Las cuatro vías por las que DORA llega a tu bandeja de entrada</h2>
<ol>
<li><strong>Un cuestionario de due diligence antes de firmar.</strong> Antes de contratarte, tu cliente tiene que evaluar los riesgos de hacerlo. Lo hace con preguntas: seguridad, continuidad, incidentes, subcontratación, ubicación de los datos.</li>
<li><strong>Un anexo al contrato con las cláusulas del art. 30.</strong> Nueve son obligatorias en cualquier contrato de servicios TIC. Si tu servicio soporta una función esencial o importante de tu cliente, se añaden seis más.</li>
<li><strong>Una petición de datos para su registro de información.</strong> Cada entidad mantiene un inventario de todos sus contratos TIC, con plantillas oficiales, y lo entrega a su supervisor. Muchos de esos datos solo los tienes tú.</li>
<li><strong>Derechos de auditoría y participación en pruebas.</strong> Si soportas una función esencial o importante, tu cliente necesita derechos de acceso, inspección y auditoría sobre ti, y puede pedirte que participes en sus pruebas de penetración basadas en amenazas.</li>
</ol>

<h2>Por qué «no nos aplica» alarga la venta</h2>
<p>Tu cliente no puede firmar un contrato que no incluya lo que DORA le exige, ni cerrar una due diligence con respuestas vagas. Así que la conversación no termina: se alarga. Llegan más preguntas, el departamento de compras para el expediente y la fecha de firma se mueve.</p>
<p>Mientras tanto, el proveedor que llega con las respuestas preparadas acorta su ciclo de venta. Desde fuera parece burocracia. Desde dentro del banco, es la diferencia entre un expediente que se cierra y uno que se queda abierto.</p>

<blockquote>A los proveedores críticos los supervisa Europa. A ti te evalúa tu cliente, porque responde de ti.</blockquote>

<h2>Qué tener preparado</h2>
<div class="callout"><span class="k">Lista corta</span>
<ul>
<li>Una descripción clara de tu servicio y de qué partes subcontratas.</li>
<li>Los países desde los que prestas el servicio y donde guardas los datos.</li>
<li>Una ficha de datos para el registro de información de tus clientes.</li>
<li>Políticas mínimas al día: seguridad, continuidad, incidentes, subcontratación y salida.</li>
<li>Una postura sobre auditorías y sobre el coste de tu asistencia en incidentes.</li>
<li>La respuesta a una pregunta: ¿tu servicio soporta una función esencial o importante de tu cliente? Si no la sabes, pregúntala.</li>
</ul></div>
<p>Nada de esto te convierte en entidad regulada. Te convierte en el proveedor fácil de contratar.</p>
""",
    },
    {
        "slug": "funcion-esencial-o-importante",
        "title": "Función esencial o importante: la pregunta que decide si tu contrato lleva 9 cláusulas DORA o 15",
        "card": "Función esencial o importante: ¿9 cláusulas o 15?",
        "desc": "El art. 30 de DORA marca 9 cláusulas mínimas en cualquier contrato TIC y 6 más si tu servicio soporta una función esencial o importante. Quién lo decide y qué cambia.",
        "category": "Contratos y art. 30",
        "big": "9 o 15",
        "date": "2026-12-21",
        "minutes": 6,
        "cta": "checklist",
        "related": ["derechos-de-auditoria-dora", "dora-no-es-tu-reglamento"],
        "sources": [DORA],
        "body": """
<p>Hay una pregunta que decide si tu contrato con un banco lleva nueve cláusulas DORA o quince. Y casi ningún proveedor se la hace a su cliente: <strong>¿mi servicio soporta una función esencial o importante?</strong></p>

<h2>Qué es una función esencial o importante</h2>
<p>DORA la define, en resumen, como una función cuya interrupción perjudicaría de forma importante los resultados financieros de la entidad, su solidez, la continuidad de sus servicios o su capacidad de cumplir con la normativa. Una plataforma que gestiona siniestros en una aseguradora, el núcleo de pagos de una entidad de pago o el sistema de originación de préstamos de un banco suelen entrar. La herramienta de encuestas internas, normalmente no.</p>
<p>Lo importante: <strong>esa clasificación no la decides tú.</strong> La decide tu cliente, según sus propias funciones. El mismo producto puede ser esencial para un cliente y secundario para otro.</p>

<h2>Lo mínimo para cualquier contrato TIC (art. 30.2)</h2>
<p>Si tu servicio no soporta una función esencial o importante, el contrato tiene que incluir, como mínimo, nueve elementos:</p>
<ol>
<li>Una descripción clara de los servicios, indicando si se puede subcontratar y en qué condiciones.</li>
<li>Los lugares desde los que se presta el servicio y se tratan los datos, con obligación de avisar si cambian.</li>
<li>Disposiciones sobre disponibilidad, autenticidad, integridad y confidencialidad de los datos.</li>
<li>Garantías de acceso, recuperación y devolución de los datos si el contrato termina o el proveedor quiebra.</li>
<li>La descripción de los niveles de servicio.</li>
<li>La obligación de ayudar en incidentes TIC sin coste adicional o a un coste fijado de antemano.</li>
<li>La obligación de cooperar con las autoridades competentes.</li>
<li>Derechos de terminación y plazos mínimos de preaviso.</li>
<li>Las condiciones para participar en los programas de concienciación y formación de la entidad.</li>
</ol>

<h2>Las seis que se añaden si es esencial o importante (art. 30.3)</h2>
<ul>
<li><strong>Niveles de servicio con objetivos medibles</strong>, cuantitativos y cualitativos, que permitan a tu cliente vigilarte.</li>
<li><strong>Preavisos y obligación de informar</strong> de cualquier cambio que pueda afectar al servicio.</li>
<li><strong>Planes de contingencia implantados y probados</strong>, y medidas de seguridad acordes.</li>
<li><strong>Participación en las pruebas de penetración basadas en amenazas</strong> (TLPT) de tu cliente.</li>
<li><strong>Derechos de acceso, inspección y auditoría</strong>, para la entidad, quien ella designe y su supervisor.</li>
<li><strong>Una estrategia de salida</strong> con un periodo de transición adecuado.</li>
</ul>

<h2>Por qué te conviene preguntarlo pronto</h2>
<p>Cambia el alcance de todo lo demás: del cuestionario que vas a contestar, del anexo que vas a firmar y de los compromisos que vas a asumir durante años. Contestar un cuestionario pensando en el mínimo y descubrir después que eres esencial significa rehacer el trabajo, y a veces renegociar el precio.</p>
<div class="callout"><span class="k">Cómo preguntarlo</span>
<p>«Para preparar bien la documentación DORA, ¿nos podéis confirmar si, según vuestra clasificación, nuestro servicio soporta una función esencial o importante? Nos ayuda a proponeros desde el principio los niveles de servicio, el modelo de auditoría y el plan de salida adecuados.»</p></div>
<p>Si la respuesta es «sí», prepárate para las quince. Si es «no», céntrate en las nueve y deja por escrito la clasificación. Y si tu cliente no lo sabe todavía, propón tú los dos escenarios: queda como el proveedor que entiende cómo funciona la evaluación.</p>
""",
    },
    {
        "slug": "derechos-de-auditoria-dora",
        "title": "Derechos de auditoría DORA: cómo ordenarlos sin pasar el año recibiendo auditores",
        "card": "Derechos de auditoría sin pasar el año recibiendo auditores",
        "desc": "Si soportas funciones esenciales o importantes, tu cliente necesita derechos de auditoría sobre ti. No se pueden quitar, pero sí ordenar. Qué permite la norma técnica y qué proponer.",
        "category": "Contratos y art. 30",
        "big": "1 cliente o 5",
        "date": "2026-12-21",
        "minutes": 6,
        "cta": "reserva",
        "related": ["funcion-esencial-o-importante", "subcontratistas-dora"],
        "sources": [DORA, RD_1773],
        "body": """
<p>Un cliente con derecho a auditarte es asumible. Cinco son un trabajo a tiempo completo.</p>

<h2>Qué exige DORA</h2>
<p>Si tu servicio soporta funciones esenciales o importantes de una entidad financiera, el contrato tiene que dar a la entidad derechos de acceso, inspección y auditoría sobre ti. Para ella, para quien ella designe y para su supervisor.</p>
<p>Esa cláusula no se negocia: es obligatoria para la entidad, que no puede firmar sin ella. Pedir que la quiten no funciona y transmite justo lo contrario de lo que quieres transmitir.</p>

<h2>Lo que sí se puede ordenar: cómo se ejerce</h2>
<p>La norma técnica sobre contratos, el Reglamento Delegado (UE) 2024/1773 en su artículo 8, prevé que la entidad pueda apoyarse también en:</p>
<ul>
<li>certificaciones de terceros,</li>
<li>informes de auditoría internos o de terceros, como un SOC 2 o un ISAE 3000,</li>
<li>auditorías conjuntas con otros clientes que usan tu mismo servicio.</li>
</ul>
<p>Con condiciones: tienen que cubrir los sistemas y controles que importan para el servicio contratado, estar al día y venir de alguien competente. Y el cliente conserva su derecho a auditarte si lo necesita.</p>

<blockquote>La diferencia entre un año lleno de auditores y un año tranquilo suele estar en quién llega a la negociación con una propuesta.</blockquote>

<h2>Qué proponer</h2>
<p>Un buen modelo de auditoría cabe en una página y contesta seis preguntas:</p>
<ol>
<li><strong>Primero, evidencias.</strong> Qué informes y certificados entregas de entrada, y con qué frecuencia los actualizas.</li>
<li><strong>Preaviso.</strong> Con cuánta antelación se anuncia una auditoría in situ, salvo urgencia o petición del supervisor.</li>
<li><strong>Alcance.</strong> Limitado a los sistemas, ubicaciones y controles del servicio contratado.</li>
<li><strong>Frecuencia.</strong> Cuántas auditorías ordinarias al año, y cómo se coordinan si varios clientes quieren auditar lo mismo.</li>
<li><strong>Costes.</strong> Quién paga qué, especialmente si la auditoría va más allá de lo pactado.</li>
<li><strong>Confidencialidad.</strong> Cómo se protegen los datos de tus otros clientes, sobre todo en servicios compartidos.</li>
</ol>
<div class="callout"><span class="k">Ojo</span>
<p>Ninguna de estas condiciones puede impedir de verdad que tu cliente, o su supervisor, ejerza sus derechos cuando lo necesite. Proponer cómo es razonable. Bloquearlo, no.</p></div>
<p>El efecto práctico es grande: con un buen paquete de evidencias, la mayoría de las peticiones se resuelven sin que nadie venga a tu oficina. Y cuando alguien viene, sabe qué mirar.</p>
""",
    },
    {
        "slug": "subcontratistas-dora",
        "title": "Tus subcontratistas ya son asunto de tu cliente: qué te van a preguntar",
        "card": "Tus subcontratistas ya son asunto de tu cliente",
        "desc": "Desde el 22 de julio de 2025 está en vigor la norma técnica de DORA sobre subcontratación. Las cuatro preguntas que te llegarán y la lista que conviene tener hecha.",
        "category": "DORA para proveedores",
        "big": "4 preguntas",
        "date": "2026-12-21",
        "minutes": 5,
        "cta": "checklist",
        "related": ["registro-de-informacion-datos-proveedor", "proveedores-criticos-dora-2027"],
        "sources": [RD_532, DORA],
        "body": """
<p>Tu proveedor de hosting no ha firmado nada con tu cliente financiero. Y aun así, tu cliente te va a preguntar por él.</p>

<h2>Qué ha cambiado</h2>
<p>Desde el 22 de julio de 2025 está en vigor la norma técnica de DORA sobre subcontratación, el Reglamento Delegado (UE) 2025/532. Si subcontratas parte de un servicio que soporta una función esencial o importante de tu cliente, tu cliente tiene que evaluar esa cadena de subcontratación y vigilarla durante todo el contrato.</p>
<p>La norma no te regula a ti: regula a tu cliente. Pero la única forma que tiene tu cliente de cumplirla es preguntándote.</p>

<h2>Las cuatro preguntas que te llegarán</h2>
<ol>
<li><strong>Qué subcontratas, a quién y desde dónde.</strong> Qué partes del servicio dependen de otros, qué empresas son y en qué países operan.</li>
<li><strong>Cómo eliges y vigilas a esos subcontratistas.</strong> Qué due diligence haces antes de contratarlos y cómo los sigues después.</li>
<li><strong>Si les trasladas tus obligaciones.</strong> Si lo que te comprometes a hacer con tu cliente (seguridad, auditoría, incidentes, continuidad) está también en tus contratos con ellos.</li>
<li><strong>Con qué antelación avisas si cambias alguno.</strong> Y qué puede hacer tu cliente si el cambio no le convence.</li>
</ol>

<h2>Qué cuenta como subcontratista</h2>
<p>Más de lo que parece. La nube donde corre tu producto, el proveedor de correo o de mensajería, el centro de datos de las copias de seguridad, el soporte externo de fin de semana, el servicio de monitorización… Todo lo que participa en prestar el servicio que tu cliente ha contratado puede formar parte de la cadena.</p>

<blockquote>Una lista de subcontratistas bien hecha sirve para todos tus clientes y para su registro de información.</blockquote>

<h2>La lista que conviene tener hecha</h2>
<div class="callout"><span class="k">Por cada subcontratista</span>
<ul>
<li>Nombre legal y país de su sede.</li>
<li>Qué parte del servicio presta.</li>
<li>Desde dónde la presta y dónde están los datos.</li>
<li>Qué contrato tenéis y si incluye tus obligaciones con clientes financieros.</li>
<li>Cómo lo evaluaste y cuándo lo revisas.</li>
<li>Con qué preaviso comunicas un cambio a tus clientes.</li>
</ul></div>
<p>En la mayoría de empresas esta información existe, pero está repartida entre tres personas. Ponerla en un solo sitio lleva una tarde y ahorra semanas de idas y venidas con cada banco.</p>
""",
    },
    {
        "slug": "registro-de-informacion-datos-proveedor",
        "title": "Registro de información DORA: los seis datos que tu cliente te va a pedir",
        "card": "Registro de información: los seis datos que te van a pedir",
        "desc": "Tu cliente financiero entrega a su supervisor un inventario de todos sus contratos TIC con plantillas oficiales. Seis datos que solo tienes tú y cómo enviarlos siempre igual.",
        "category": "Registro de información",
        "big": "6 datos",
        "date": "2026-12-21",
        "minutes": 5,
        "cta": "reserva",
        "related": ["subcontratistas-dora", "proveedores-criticos-dora-2027"],
        "sources": [RE_2956, DORA],
        "body": """
<p>«Hola. Para nuestro registro de información necesitamos estos datos. ¿Nos los podéis enviar antes del viernes?» Si vendes tecnología a una entidad financiera, es probable que este correo te llegue cada año.</p>

<h2>Qué es el registro de información</h2>
<p>DORA obliga a cada entidad financiera a mantener un inventario de todos sus contratos de servicios TIC y a entregarlo a su supervisor. No es un formato libre: las plantillas son oficiales y están en el Reglamento de Ejecución (UE) 2024/2956.</p>
<p>No es burocracia caprichosa. Con esos registros los supervisores ven de quién depende el sector financiero, y de ahí sale, por ejemplo, la designación de los proveedores críticos. A tu cliente le faltan datos que solo tienes tú.</p>

<h2>Los seis datos que te van a pedir</h2>
<ol>
<li><strong>Tu identificador legal y el país de tu sede.</strong> El código LEI o, en su defecto, el EUID del registro mercantil.</li>
<li><strong>Qué servicio TIC prestas</strong>, clasificado según la taxonomía oficial de las plantillas.</li>
<li><strong>Desde qué país lo prestas y dónde guardas los datos.</strong></li>
<li><strong>Las fechas del contrato y los plazos de preaviso.</strong></li>
<li><strong>Tus subcontratistas en la cadena de ese servicio.</strong></li>
<li><strong>Tu empresa matriz última</strong>, si perteneces a un grupo.</li>
</ol>

<blockquote>Si cada cliente recibe los mismos datos, nadie te vuelve a escribir para aclarar.</blockquote>

<h2>El truco que más tiempo ahorra: una ficha de proveedor</h2>
<p>Prepara una ficha con estos campos y envíala siempre igual, a todos tus clientes financieros. Ventajas:</p>
<ul>
<li>Contestas en minutos, no en días.</li>
<li>Evitas que dos personas de tu empresa den datos distintos a dos clientes.</li>
<li>Cuando cambia algo, como un subcontratista o una ubicación, actualizas un documento y avisas a todos a la vez.</li>
</ul>
<div class="callout"><span class="k">Consejo</span>
<p>Si todavía no tienes código LEI, mira cuánto tarda en emitirse antes de que llegue la temporada de peticiones. Y comparte la ficha con quien en tu empresa contesta los correos de «necesitamos esto para el registro». Te lo agradecerá.</p></div>
""",
    },
    {
        "slug": "proveedores-criticos-dora-2027",
        "title": "Los 19 proveedores TIC críticos de 2027 y por qué te afectan aunque no estés en la lista",
        "card": "Los 19 proveedores críticos de 2027 y por qué te afectan",
        "desc": "El 16 de diciembre de 2026, EBA, EIOPA y ESMA designaron 19 proveedores TIC críticos del sector financiero para 2027. De dónde sale la lista y qué significa para ti.",
        "category": "Actualidad",
        "big": "19",
        "date": "2026-12-21",
        "minutes": 4,
        "cta": "reserva",
        "related": ["registro-de-informacion-datos-proveedor", "dora-no-es-tu-reglamento"],
        "sources": [ESAS_2027, DORA],
        "body": """
<p>Amazon Web Services, Google Cloud, Microsoft, SAP, IBM… y catorce más. El 16 de diciembre de 2026, las tres autoridades europeas de supervisión (EBA, EIOPA y ESMA) publicaron los 19 proveedores TIC críticos del sector financiero europeo para 2027. Estarán bajo supervisión europea directa.</p>
<p>Si diriges una empresa SaaS de 30 personas, esa lista no va contigo. Pero fíjate de dónde sale.</p>

<h2>La lista sale de los registros de información</h2>
<p>Cada banco, aseguradora y entidad de pago entrega a su supervisor un inventario con todos sus contratos de servicios TIC: el registro de información. Con esos inventarios, las autoridades ven de qué proveedores depende el sector y cuáles serían un problema si fallaran.</p>
<p>Si das un servicio TIC a una entidad financiera, tu empresa está en ese inventario. Con tu identificación, tu servicio, tu país y tus subcontratistas.</p>

<blockquote>A los 19 de la lista los supervisa Europa. A ti te evalúa tu cliente, porque responde de ti.</blockquote>

<h2>Qué significa para un proveedor que no está en la lista</h2>
<ul>
<li><strong>Tu cliente te sigue evaluando.</strong> De ahí vienen los cuestionarios, los anexos DORA y los correos de «necesitamos estos datos antes del viernes».</li>
<li><strong>Si tu producto corre sobre uno de los 19, te preguntarán por él.</strong> Para tu cliente es un subcontratista de tu cadena y un posible riesgo de concentración. Ten clara tu respuesta sobre regiones, copias de seguridad y qué pasaría si ese proveedor fallara.</li>
<li><strong>Tus datos alimentan decisiones de supervisión.</strong> Datos incompletos o distintos según el cliente generan preguntas. Una ficha de proveedor única evita la mayoría.</li>
</ul>

<h2>Qué hacer ahora</h2>
<p>Ten preparada la ficha de datos que tu cliente te pedirá para su registro y una lista actualizada de tus subcontratistas. En enero empieza la temporada de peticiones, y quien contesta rápido y siempre igual se convierte en el proveedor que nadie tiene que perseguir.</p>
""",
    },
    # ---------------------------------------------------------------- programados: se publican solos en su fecha (build.py)
    {
        "slug": "ataque-redsys-preguntas-a-proveedores",
        "title": "El ataque a Redsys y las preguntas que tus clientes financieros te harán en 2027",
        "card": "Redsys: las preguntas que te harán tus clientes en 2027",
        "desc": "Un incidente en un proveedor que usan casi todos los bancos obliga a revisar a todos los demás. Qué se sabe, qué ha pedido el Banco de España y qué preguntas te llegarán.",
        "category": "Actualidad",
        "big": "2 semanas",
        "date": "2026-12-29",
        "minutes": 5,
        "cta": "reserva",
        "related": ["incidentes-dora-plazos-proveedor", "derechos-de-auditoria-dora"],
        "sources": [ELPAIS_REDSYS, XATAKA_REDSYS, ELDIARIO_REDSYS, THINKBIG_REDSYS, BDE_REDSYS, DORA],
        "body": """
<p>El 14 de diciembre, Redsys, la plataforma que procesa los pagos con tarjeta de la práctica totalidad de los bancos españoles, reconoció un ciberataque en su pasarela de comercio electrónico. Según la compañía, lo detectó y lo neutralizó el 30 de noviembre, en pleno Cyber Monday, y unas 500.000 tarjetas pudieron verse afectadas. Otras informaciones de prensa elevan la cifra hasta tres millones.</p>
<p>Este artículo no va de cómo ocurrió: la investigación sigue abierta y no hay un informe técnico público. Va de lo que un incidente así cambia en la relación entre un banco y todos sus proveedores tecnológicos, empezando por el tuyo.</p>

<h2>Lo que se sabe, con fecha</h2>
<ul>
<li><strong>Del 27 al 30 de noviembre:</strong> según la prensa, el periodo en el que se sustrajeron datos de tarjetas usadas en compras por internet.</li>
<li><strong>30 de noviembre:</strong> Redsys detecta y neutraliza el incidente, según la propia compañía.</li>
<li><strong>Desde el 9 de diciembre:</strong> Visa y Mastercard avisan a las entidades financieras.</li>
<li><strong>14 de diciembre:</strong> Redsys lo hace público.</li>
<li><strong>16 de diciembre:</strong> el Banco de España publica orientaciones para los bancos que emiten tarjetas.</li>
</ul>

<h2>Qué ha pedido el Banco de España</h2>
<p>Las orientaciones del 16 de diciembre se dirigen a los bancos emisores, no a Redsys ni a otros proveedores. Pero describen muy bien lo que un supervisor espera ver después de un incidente en un tercero:</p>
<ul>
<li>Evaluar el riesgo <strong>en coordinación con el proveedor</strong>: qué tarjetas, qué datos y qué riesgo de fraude.</li>
<li>Clasificar el incidente según DORA y, si es grave, notificarlo al supervisor.</li>
<li>Decidir si se informa a los clientes y, si no se hace, dejar por escrito el porqué.</li>
<li>Guardar un registro de la evolución del incidente: cuándo se supo, qué se decidió y con qué resultado.</li>
</ul>
<p>Casi todo eso depende de información que, cuando el fallo está en un tercero, solo tiene el tercero.</p>

<blockquote>Cuando el incidente es de un proveedor, el banco tiene que responder ante su supervisor con datos que no son suyos.</blockquote>

<h2>Las preguntas que te llegarán</h2>
<p>Después de un incidente con tanta repercusión, los bancos no revisan solo al proveedor afectado: revisan a todos. Si vendes tecnología a una entidad financiera, prepárate para estas preguntas en el próximo cuestionario o en la próxima renovación:</p>
<ol>
<li><strong>¿En cuánto tiempo nos avisas de un incidente que nos afecte?</strong> Por qué canal, a quién y con qué información mínima.</li>
<li><strong>¿Qué datos nuestros tratas y dónde?</strong> Sobre todo, datos de pago o de clientes finales.</li>
<li><strong>¿Qué registros guardas y durante cuánto tiempo?</strong> Los necesitarán para reconstruir qué pasó y explicárselo a su supervisor.</li>
<li><strong>¿Cómo nos ayudarías a informar a nuestros clientes?</strong> Qué datos se han visto afectados, qué mensaje y en qué plazo.</li>
<li><strong>¿Quién más está en tu cadena?</strong> Un incidente en tu subcontratista también es un incidente para ellos.</li>
</ol>
<p>DORA ya obliga a que tu contrato con una entidad financiera incluya tu asistencia en incidentes TIC, sin coste adicional o a un coste fijado de antemano. Después de Redsys, la pregunta ya no es si esa cláusula existe, sino si funciona.</p>

<h2>Qué tener listo</h2>
<div class="callout"><span class="k">Lista corta</span>
<ul>
<li>Un procedimiento de aviso a clientes financieros, con plazos, contactos y la información que mandarás en cada fase.</li>
<li>Un mapa de los datos de cada cliente: qué tratas, dónde y quién más interviene.</li>
<li>Una política de conservación de registros que puedas enseñar.</li>
<li>Un borrador de comunicación a clientes finales que tu cliente pueda adaptar.</li>
</ul></div>
<p>No hace falta haber sufrido un incidente para tenerlo. Hace falta tenerlo para que, si llega, tu cliente pueda cerrar su expediente a tiempo.</p>
""",
    },
    {
        "slug": "registro-de-informacion-2027-calendario",
        "title": "Registro de información 2027: por qué tu cliente te escribirá en enero",
        "card": "Registro de información 2027: por qué te escribirán en enero",
        "desc": "Bancos, aseguradoras y gestoras entregan cada año su registro de información con datos a 31 de diciembre. Qué calendario siguió 2026, qué te pedirán y cómo contestar en un día.",
        "category": "Registro de información",
        "big": "31 dic",
        "date": "2027-01-05",
        "minutes": 5,
        "cta": "reserva",
        "related": ["registro-de-informacion-datos-proveedor", "subcontratistas-dora"],
        "sources": [CNMV_2026, CNMV_2025, RE_2956, BDE_VALIDACIONES, DORA],
        "body": """
<p>Si en enero te llega un correo de un banco pidiéndote «datos para el registro», no es casualidad. Es el calendario.</p>

<h2>Un inventario anual, con foto a 31 de diciembre</h2>
<p>DORA obliga a cada entidad financiera a mantener un registro de información con todos sus contratos de servicios TIC y a entregarlo a su supervisor: en España, el Banco de España, la CNMV o la Dirección General de Seguros y Fondos de Pensiones, según el tipo de entidad. Las plantillas son oficiales y están en el Reglamento de Ejecución (UE) 2024/2956.</p>
<p>El primer año, la foto se tomó a 31 de marzo de 2025. Desde 2026, se toma a 31 de diciembre del año anterior. Por ejemplo, la CNMV pidió a sus entidades el registro en marzo de 2026, con datos a 31 de diciembre de 2025, y dejó hasta el 22 de abril para corregir errores.</p>

<h2>Por qué te afecta en enero</h2>
<p>Para entregar en marzo, tu cliente tiene que reunir y revisar los datos antes. Y muchos de esos datos solo los tienes tú. Si el calendario de 2027 se parece al de 2026, las peticiones a proveedores se concentrarán en enero y febrero.</p>
<p>Además, los supervisores pasan cada registro por reglas de validación automáticas (el Banco de España publica las suyas). Un identificador mal escrito o un país que no cuadra puede devolverle el registro a tu cliente. Por eso revisará con lupa lo que le mandes.</p>

<blockquote>El registro no lo rellenas tú. Pero si tus datos llegan tarde o mal, el problema lo tiene tu cliente. Y después, tú.</blockquote>

<h2>Lo que te van a pedir</h2>
<ol>
<li><strong>Tu identificador:</strong> el código LEI o, si no lo tienes, el EUID del registro mercantil.</li>
<li><strong>Tu nombre legal, el país de tu sede y tu empresa matriz última</strong>, si perteneces a un grupo.</li>
<li><strong>El servicio TIC que prestas</strong>, según la taxonomía de las plantillas.</li>
<li><strong>Desde dónde lo prestas y dónde guardas los datos.</strong></li>
<li><strong>Tus subcontratistas</strong> en la cadena de ese servicio.</li>
<li><strong>Datos del contrato:</strong> fechas y plazos de preaviso.</li>
</ol>

<h2>Cómo contestar en un día</h2>
<div class="callout"><span class="k">Antes de que llegue el correo</span>
<ul>
<li>Saca el código LEI si no lo tienes: es la forma más directa de que tu cliente te identifique.</li>
<li>Prepara una ficha de proveedor con todos los campos y nombra a una persona responsable de mantenerla.</li>
<li>Revisa tu lista de subcontratistas: ubicaciones, servicios y cambios del último año.</li>
<li>Envía siempre los mismos datos a todos tus clientes, con la fecha de actualización.</li>
</ul></div>
<p>Quien contesta en un día, con datos que pasan la validación a la primera, se convierte en el proveedor al que nadie tiene que perseguir. Y en enero, eso se nota.</p>
""",
    },
    {
        "slug": "responder-cuestionario-dora-proveedor",
        "title": "Cómo responder un cuestionario DORA de 200 preguntas sin parar a tu equipo",
        "card": "Un cuestionario DORA de 200 preguntas, sin parar a tu equipo",
        "desc": "Los cuestionarios de due diligence de bancos y aseguradoras se parecen más de lo que parece. Un método en cinco pasos para contestarlos bien, rápido y una sola vez.",
        "category": "Cuestionarios",
        "big": "200",
        "date": "2027-01-07",
        "minutes": 6,
        "cta": "checklist",
        "related": ["funcion-esencial-o-importante", "dora-no-es-tu-reglamento"],
        "sources": [DORA, RD_1773],
        "body": """
<p>Llega un viernes. Un Excel con varias pestañas, unas 200 preguntas y dos semanas de plazo. Lo envía el departamento de compras de un banco y la venta depende de él.</p>
<p>La reacción habitual es repartirlo entre tres personas y que cada una conteste como pueda. El resultado también es habitual: respuestas que no cuadran entre sí, evidencias que no se adjuntan y una segunda ronda de preguntas que lo alarga todo un mes.</p>

<h2>Por qué te lo envían</h2>
<p>DORA obliga a la entidad financiera a evaluar los riesgos antes de contratar un servicio TIC y a vigilar después al proveedor. La norma técnica sobre la política de contratos, el Reglamento Delegado (UE) 2024/1773, detalla esa diligencia debida. El cuestionario es la forma práctica de hacerla. Por eso no se puede «saltar»: tu cliente tiene que dejar constancia de lo que le has contestado.</p>

<h2>Un método en cinco pasos</h2>
<ol>
<li><strong>Clasifica antes de contestar.</strong> Separa las preguntas por bloques (seguridad, continuidad, incidentes, subcontratación, datos y contrato) y marca las que dependen de si tu servicio soporta una función esencial o importante. Si no sabes esa clasificación, pregúntala.</li>
<li><strong>Una persona, una voz.</strong> Nombra a un responsable que coordine y revise todas las respuestas. Los técnicos aportan; esa persona decide el texto final.</li>
<li><strong>Responde con hechos, no con intenciones.</strong> «Tenemos un plan de continuidad, probado por última vez en octubre» vale más que «nos comprometemos a garantizar la continuidad». Si algo no lo tienes, dilo y añade cuándo lo tendrás.</li>
<li><strong>Cada respuesta, su evidencia.</strong> Indica qué documento la demuestra: una política, un informe, un certificado o un registro. Si no puedes compartirlo, explica cómo se puede consultar.</li>
<li><strong>Guárdalo todo en una biblioteca.</strong> Pregunta, respuesta, evidencia, fecha y quién la aprobó. El siguiente cuestionario será, en buena parte, el mismo.</li>
</ol>

<blockquote>El primer cuestionario cuesta semanas. El tercero, con una buena biblioteca de respuestas, cuesta días.</blockquote>

<h2>Los errores que más alargan la evaluación</h2>
<ul>
<li>Contestar «sí» sin evidencia: genera una petición de documentos.</li>
<li>Contradecirse entre bloques, como dar un tiempo de recuperación en continuidad y otro distinto en el anexo del contrato.</li>
<li>Dejar en blanco las preguntas sobre subcontratistas o sobre la ubicación de los datos.</li>
<li>Prometer lo que no cumples: lo que contestas puede acabar en el contrato.</li>
</ul>
<div class="callout"><span class="k">Si te ha llegado uno ahora</span>
<p>Empieza por las preguntas que más tarda tu equipo en contestar: subcontratación, ubicación de los datos, incidentes y salida. Lo demás suele salir de tus políticas y certificados.</p></div>
""",
    },
    {
        "slug": "incidentes-dora-plazos-proveedor",
        "title": "Si el incidente es tuyo, el reloj es de tu cliente: plazos de notificación DORA",
        "card": "Si el incidente es tuyo, el reloj es de tu cliente",
        "desc": "Casi un tercio de los incidentes TIC graves de 2025 en el sector financiero vino de un fallo de un proveedor. Qué plazos tiene tu cliente para notificar y qué necesita de ti en cada uno.",
        "category": "Incidentes",
        "big": "4 h",
        "date": "2027-01-12",
        "minutes": 5,
        "cta": "reserva",
        "related": ["ataque-redsys-preguntas-a-proveedores", "subcontratistas-dora"],
        "sources": [ESAS_INCIDENTES, RD_301, RD_1772, DORA],
        "body": """
<p>En 2025, las entidades financieras de la UE notificaron 3.383 incidentes TIC graves. Según el primer informe anual de las autoridades europeas de supervisión (EBA, EIOPA y ESMA), el 29 % se debió a un fallo atribuible a un proveedor tercero.</p>
<p>Dicho de otra forma: en casi uno de cada tres incidentes graves, el banco tuvo que explicar a su supervisor algo que había pasado en casa de otro.</p>

<h2>Los plazos de tu cliente</h2>
<p>La norma técnica sobre notificación de incidentes, el Reglamento Delegado (UE) 2025/301, fija tres momentos:</p>
<ol>
<li><strong>Notificación inicial:</strong> lo antes posible, como máximo 4 horas después de clasificar el incidente como grave y no más de 24 horas después de conocerlo.</li>
<li><strong>Informe intermedio:</strong> como máximo 72 horas después de la notificación inicial.</li>
<li><strong>Informe final:</strong> como máximo un mes después del último informe intermedio.</li>
</ol>
<p>Para clasificar un incidente como grave, tu cliente mira, entre otras cosas, a cuántos clientes afecta, cuánto dura, qué datos se han visto comprometidos y si toca servicios críticos. Son los criterios del Reglamento Delegado (UE) 2024/1772. Si el fallo está en tu servicio, casi todo eso lo sabes tú antes que él.</p>

<blockquote>Tu cliente tiene 4 horas desde que clasifica el incidente. Si tú tardas un día en avisar, su plazo ya no depende de él.</blockquote>

<h2>Qué necesita de ti en cada fase</h2>
<ul>
<li><strong>Primeras horas:</strong> qué ha pasado, desde cuándo, qué servicios y qué datos afecta, y un contacto disponible.</li>
<li><strong>Primeros días:</strong> la causa probable, las medidas tomadas, una estimación de recuperación y si afecta a otros clientes.</li>
<li><strong>Cierre:</strong> la causa raíz, el impacto final y las medidas para que no se repita.</li>
</ul>
<p>Además, DORA obliga a que tu contrato con una entidad financiera incluya tu asistencia en incidentes TIC relacionados con el servicio, sin coste adicional o a un coste fijado de antemano.</p>

<h2>Qué preparar</h2>
<div class="callout"><span class="k">Antes del próximo incidente</span>
<ul>
<li>Un procedimiento de aviso a clientes financieros con plazos en horas, no en «días hábiles».</li>
<li>Una plantilla de aviso con los datos que tu cliente necesitará para su notificación.</li>
<li>Un contacto disponible a cualquier hora o, al menos, una guardia para incidentes graves.</li>
<li>Un simulacro al año con un cliente, aunque sea sobre el papel.</li>
</ul></div>
<p>El mismo informe recuerda que la mitad de los incidentes graves de 2025 se debió a fallos o mal funcionamiento de sistemas, y que solo el 10 % estuvo relacionado con la ciberseguridad. Tu procedimiento tiene que servir también para una caída sin atacantes.</p>
""",
    },
    {
        "slug": "iso-27001-soc-2-dora-diferencias",
        "title": "Tengo ISO 27001 o SOC 2: ¿qué me falta para DORA?",
        "card": "Tengo ISO 27001 o SOC 2: ¿qué me falta para DORA?",
        "desc": "Una certificación ISO 27001 o un informe SOC 2 te ahorran mucho trabajo con tus clientes financieros, pero no todo. Las siete cosas que DORA pide además.",
        "category": "DORA para proveedores",
        "big": "+7",
        "date": "2027-01-14",
        "minutes": 6,
        "cta": "reserva",
        "related": ["dora-no-es-tu-reglamento", "derechos-de-auditoria-dora"],
        "sources": [DORA, RD_1773, RD_532, RE_2956, ISO_27001],
        "body": """
<p>«Tenemos ISO 27001, así que DORA lo tenemos cubierto.» Es una de las frases que más oímos. Y es verdad a medias: la base está, pero DORA mira cosas que una certificación no mira.</p>

<h2>Lo que ya tienes</h2>
<p>Un sistema de gestión de la seguridad certificado con ISO/IEC 27001:2022, o un informe SOC 2 de tipo II, demuestra que tienes políticas, controles, gestión de riesgos, gestión de incidentes, continuidad y revisión periódica. Para tu cliente financiero es una evidencia valiosa: muchas preguntas de su cuestionario se contestan con ella, y la norma técnica sobre contratos le permite apoyarse en certificaciones e informes de terceros para ejercer sus derechos de auditoría.</p>

<h2>Las siete cosas que DORA pide además</h2>
<ol>
<li><strong>Cláusulas concretas en el contrato.</strong> El art. 30 fija nueve como mínimo y seis más si soportas funciones esenciales o importantes. ISO no dice qué tiene que llevar tu contrato con un banco.</li>
<li><strong>Derechos de auditoría para tu cliente y su supervisor.</strong> Tu auditor de certificación no es el único que puede llamar a la puerta.</li>
<li><strong>Asistencia en incidentes con plazos en horas.</strong> Tu cliente tiene que notificar a su supervisor en plazos muy cortos y necesita tus datos para hacerlo.</li>
<li><strong>Una estrategia de salida.</strong> Cómo devolverías los datos y ayudarías a migrar el servicio si el contrato termina.</li>
<li><strong>Control de la cadena de subcontratación.</strong> Desde julio de 2025 hay una norma técnica específica, el Reglamento Delegado (UE) 2025/532, para los servicios que soportan funciones esenciales o importantes.</li>
<li><strong>Datos para el registro de información.</strong> Identificador LEI o EUID, servicio según la taxonomía oficial, países y subcontratistas.</li>
<li><strong>Participación en pruebas.</strong> Si soportas funciones esenciales o importantes, tu cliente puede pedirte que participes en sus pruebas de penetración basadas en amenazas (TLPT).</li>
</ol>

<blockquote>ISO 27001 demuestra que gestionas tu seguridad. DORA pide además que tu cliente pueda demostrar que te controla a ti.</blockquote>

<h2>Cómo aprovechar lo que ya tienes</h2>
<ul>
<li>Cruza tus controles de ISO, o tus criterios de SOC 2, con las preguntas típicas de un cuestionario DORA. Lo que coincida, contéstalo citando tu evidencia.</li>
<li>Comprueba que el alcance de tu certificación incluye el servicio que vendes al banco. Un certificado de otra línea de negocio no sirve.</li>
<li>Completa solo lo que falta: anexo contractual, procedimiento de aviso de incidentes, plan de salida, lista de subcontratistas y ficha para el registro.</li>
</ul>
<div class="callout"><span class="k">Lo que no conviene hacer</span>
<p>Contestar todo el cuestionario con «ver certificado ISO 27001». Tu cliente necesita respuestas a sus preguntas, no a las del auditor de certificación.</p></div>
""",
    },
    {
        "slug": "dora-dos-anos-proveedores",
        "title": "DORA cumple dos años: lo que ya se pide a los proveedores",
        "card": "DORA cumple dos años: lo que ya se pide a los proveedores",
        "desc": "El 17 de enero de 2027 DORA cumplió dos años de aplicación. Lo que ha cambiado en la relación entre entidades financieras y proveedores tecnológicos, con fechas y fuentes.",
        "category": "Actualidad",
        "big": "2 años",
        "date": "2027-01-19",
        "minutes": 5,
        "cta": "reserva",
        "related": ["registro-de-informacion-2027-calendario", "proveedores-criticos-dora-2027"],
        "sources": [DORA, CNMV_2025, RD_532, ESAS_INCIDENTES, ESAS_2027],
        "body": """
<p>DORA empezó a aplicarse en toda la Unión el 17 de enero de 2025, así que el pasado 17 de enero cumplió dos años. Para los proveedores tecnológicos que venden a bancos, aseguradoras o entidades de pago, han sido los dos años en los que DORA pasó del papel a la bandeja de entrada.</p>

<h2>Dos años en cinco fechas</h2>
<ul>
<li><strong>17 de enero de 2025:</strong> DORA se aplica a las entidades financieras de la UE.</li>
<li><strong>Abril de 2025:</strong> primeros registros de información; la CNMV los pidió con datos a 31 de marzo.</li>
<li><strong>22 de julio de 2025:</strong> entra en vigor la norma técnica sobre subcontratación.</li>
<li><strong>3 de junio de 2026:</strong> primer informe europeo de incidentes graves: 3.383 en 2025, el 29 % por fallos atribuibles a proveedores.</li>
<li><strong>16 de diciembre de 2026:</strong> las autoridades europeas designan 19 proveedores TIC críticos para 2027.</li>
</ul>

<h2>Lo que ya es normal pedir a un proveedor</h2>
<ol>
<li><strong>Un anexo DORA</strong> en los contratos nuevos y en las renovaciones.</li>
<li><strong>Datos para el registro de información</strong> cada año, con identificador LEI o EUID.</li>
<li><strong>La lista de subcontratistas</strong>, con ubicaciones y preavisos de cambio.</li>
<li><strong>Un procedimiento de aviso de incidentes</strong> con plazos en horas.</li>
<li><strong>Evidencias:</strong> certificaciones, informes de auditoría y resultados de pruebas de continuidad.</li>
<li><strong>Un plan de salida</strong> si el servicio soporta funciones esenciales o importantes.</li>
</ol>

<blockquote>Dos años después, «DORA no nos aplica» ya no cierra ninguna conversación. La abre.</blockquote>

<h2>Lo que viene en 2027</h2>
<p>Más de lo mismo, con más exigencia. El registro de 2027 llevará datos a 31 de diciembre de 2026, los supervisores ya tienen un año completo de incidentes notificados para comparar y la vigilancia de los proveedores críticos sigue en marcha. Para un proveedor, eso se traduce en preguntas más concretas y en menos paciencia con las respuestas vagas.</p>
<div class="callout"><span class="k">Para empezar el tercer año</span>
<ul>
<li>Revisa qué contratos con entidades financieras renuevas en 2027 y si llevan anexo DORA.</li>
<li>Pon al día tu ficha para el registro antes de febrero.</li>
<li>Comprueba que tu procedimiento de incidentes cumple los plazos de tus clientes.</li>
</ul></div>
""",
    },
    {
        "slug": "estrategia-de-salida-dora-proveedor",
        "title": "Estrategia de salida DORA: la cláusula que casi ningún proveedor tiene preparada",
        "card": "Estrategia de salida: la cláusula que casi nadie tiene preparada",
        "desc": "Si soportas funciones esenciales o importantes, tu cliente necesita poder dejarte sin interrumpir su negocio. Qué exige DORA y las seis piezas de un buen plan de salida.",
        "category": "Contratos y art. 30",
        "big": "6 piezas",
        "date": "2027-01-21",
        "minutes": 5,
        "cta": "checklist",
        "related": ["funcion-esencial-o-importante", "derechos-de-auditoria-dora"],
        "sources": [DORA, RD_1773],
        "body": """
<p>A ningún proveedor le gusta hablar de cómo le dejarán. Pero si tu servicio soporta una función esencial o importante de una entidad financiera, es una pregunta que antes o después te harán.</p>

<h2>Qué exige DORA</h2>
<p>DORA pide a las entidades financieras estrategias de salida para los servicios TIC que soportan funciones esenciales o importantes (art. 28.8), y planes de salida documentados y suficientemente probados. Además, el contrato tiene que recoger esa estrategia con un periodo de transición obligatorio y adecuado, durante el cual el proveedor sigue prestando el servicio para que la entidad pueda migrar a otro proveedor o asumirlo con medios propios (art. 30.3).</p>
<p>La estrategia es de tu cliente. Pero no puede escribirla sin ti: necesita saber qué datos le devolverás, en qué formato, en cuánto tiempo y qué ayuda le darás mientras migra.</p>

<h2>Cuándo se activa</h2>
<ul>
<li>Cuando el contrato termina, por cualquier motivo, incluido un incumplimiento.</li>
<li>Cuando la calidad de tu servicio se deteriora de forma importante.</li>
<li>Cuando tú, como proveedor, fallas: por ejemplo, si cierras o dejas de poder prestar el servicio.</li>
</ul>

<blockquote>Un buen plan de salida no hace más fácil que te dejen. Hace más fácil que te contraten.</blockquote>

<h2>Las seis piezas de un buen plan de salida</h2>
<ol>
<li><strong>Inventario:</strong> qué datos, configuraciones e integraciones del cliente tienes.</li>
<li><strong>Formato y entrega:</strong> en qué formatos devuelves los datos y por qué vía segura.</li>
<li><strong>Periodo de transición:</strong> cuánto tiempo sigues prestando el servicio y en qué condiciones.</li>
<li><strong>Asistencia:</strong> qué ayuda das en la migración y cómo se factura.</li>
<li><strong>Borrado:</strong> cuándo y cómo eliminas los datos después, con certificado.</li>
<li><strong>Prueba:</strong> cómo se ha comprobado que el plan funciona, aunque sea con una exportación de prueba.</li>
</ol>
<div class="callout"><span class="k">Ojo</span>
<p>«Le entregaremos sus datos en un formato estándar» no es un plan. Tu cliente necesita plazos, formatos y responsables, porque tiene que poder demostrar que su salida es viable.</p></div>
""",
    },
    {
        "slug": "cyber-resilience-act-proveedores-banca",
        "title": "Cyber Resilience Act: si vendes software a bancos, ya tienes que notificar vulnerabilidades",
        "card": "Cyber Resilience Act: ya tienes que notificar vulnerabilidades",
        "desc": "Desde el 11 de septiembre de 2026, los fabricantes de productos con elementos digitales notifican las vulnerabilidades explotadas y los incidentes graves. Si tu producto entra, tus clientes financieros lo preguntarán.",
        "category": "Actualidad",
        "big": "24 h",
        "date": "2027-01-26",
        "minutes": 5,
        "cta": "reserva",
        "related": ["incidentes-dora-plazos-proveedor", "dora-no-es-tu-reglamento"],
        "sources": [CRA, CRA_NOTIF, DORA],
        "body": """
<p>DORA no es la única norma europea que llega a la mesa de un proveedor tecnológico. Desde el 11 de septiembre de 2026 se aplican las obligaciones de notificación del Reglamento (UE) 2024/2847 de ciberresiliencia, más conocido como Cyber Resilience Act o CRA.</p>

<h2>A quién afecta</h2>
<p>A los fabricantes de productos con elementos digitales que se comercializan en la UE: software y hardware que se conectan directa o indirectamente a un dispositivo o a una red, incluidas sus soluciones de tratamiento remoto de datos. Una aplicación móvil, un software instalable, un agente o un componente que se vende por separado pueden entrar.</p>
<p>El software como servicio puro queda en general fuera, salvo que sea la parte remota sin la que un producto con elementos digitales no puede funcionar. Si vendes SaaS y, además, una aplicación o un componente que tu cliente instala, analiza cada producto por separado.</p>

<h2>Qué hay que notificar y cuándo</h2>
<p>Las vulnerabilidades explotadas activamente y los incidentes graves que afecten a la seguridad del producto se notifican a través de la plataforma única de notificación, en tres pasos:</p>
<ol>
<li><strong>Alerta temprana:</strong> en 24 horas.</li>
<li><strong>Notificación:</strong> en 72 horas.</li>
<li><strong>Informe final:</strong> en las vulnerabilidades, a más tardar 14 días después de que haya una medida correctora; en los incidentes, un mes después de la notificación.</li>
</ol>
<p>El resto de obligaciones del CRA, como los requisitos de ciberseguridad del producto, se aplican desde el 11 de diciembre de 2027.</p>

<blockquote>Para tu cliente financiero, una vulnerabilidad explotada en tu producto puede ser un incidente suyo. Querrá saberlo tan pronto como lo sepas tú.</blockquote>

<h2>Qué preguntarán tus clientes financieros</h2>
<ul>
<li>¿Tu producto entra en el ámbito del CRA? ¿Lo has analizado por escrito?</li>
<li>¿Tienes un proceso para detectar y notificar en 24 horas una vulnerabilidad explotada?</li>
<li>¿Nos avisarás a nosotros a la vez que a la autoridad?</li>
<li>¿Publicas una política de divulgación de vulnerabilidades y un contacto de seguridad?</li>
<li>¿Mantienes una lista de los componentes de software de tu producto?</li>
</ul>
<div class="callout"><span class="k">Si tu producto entra</span>
<p>Une los dos relojes: el aviso que te exige el CRA y el que tus clientes financieros te piden por DORA. Un solo procedimiento de incidentes, con dos listas de destinatarios, es más fácil de cumplir que dos procedimientos distintos.</p></div>
""",
    },
    {
        "slug": "ia-producto-banca-ai-act-dora",
        "title": "IA en tu producto para banca o seguros: lo que cambia con el AI Act (y lo que no)",
        "card": "IA en tu producto para banca: lo que cambia con el AI Act",
        "desc": "El AI Omnibus retrasó al 2 de diciembre de 2027 las obligaciones de los sistemas de alto riesgo, entre ellos la evaluación de solvencia. Lo que tu cliente financiero ya te pregunta sobre IA.",
        "category": "IA y DORA",
        "big": "2027",
        "date": "2027-01-28",
        "minutes": 6,
        "cta": "reserva",
        "related": ["subcontratistas-dora", "iso-27001-soc-2-dora-diferencias"],
        "sources": [AI_ACT, AI_OMNIBUS_WC, AI_OMNIBUS_OR, DORA],
        "body": """
<p>Si tu producto usa inteligencia artificial y lo vendes a bancos o aseguradoras, este año te van a preguntar por ella en dos frentes: el del AI Act y el de DORA.</p>

<h2>El AI Act: qué es alto riesgo en el sector financiero</h2>
<p>El Reglamento (UE) 2024/1689, de inteligencia artificial, considera de alto riesgo, entre otros, los sistemas que evalúan la solvencia de personas físicas o fijan su calificación crediticia (salvo los que detectan fraude) y los que evalúan riesgos y fijan precios de seguros de vida y de salud de personas físicas.</p>
<p>Las obligaciones de esos sistemas iban a aplicarse el 2 de agosto de 2026. El llamado AI Omnibus, el Reglamento (UE) 2026/1744, publicado en julio de 2026, las retrasó al 2 de diciembre de 2027.</p>
<p>Que se haya retrasado no significa que puedas esperar. Si desarrollas el sistema, para el AI Act eres su proveedor, y tendrás que tener gestión de riesgos, gobierno de datos, documentación técnica, registros, supervisión humana y evaluación de la conformidad. Eso no se prepara en un trimestre.</p>

<h2>DORA: la IA también es un servicio TIC</h2>
<p>Aunque tu sistema no sea de alto riesgo, para tu cliente sigue siendo un servicio TIC sujeto a DORA. Y si usas un modelo de un tercero, ese tercero forma parte de tu cadena de subcontratación.</p>

<h2>Las preguntas que ya llegan</h2>
<ol>
<li><strong>¿Dónde usas IA en el servicio que nos prestas?</strong> Funciones concretas, no mensajes comerciales.</li>
<li><strong>¿Qué modelos usas y de quién son?</strong> Proveedor, versión y dónde se tratan los datos.</li>
<li><strong>¿Se usan nuestros datos para entrenar?</strong> Y, si no, cómo lo garantizas por contrato.</li>
<li><strong>¿Quién revisa los resultados?</strong> Supervisión humana y cómo se corrigen los errores.</li>
<li><strong>¿Qué pasa si el proveedor del modelo falla o cambia sus condiciones?</strong> Alternativa y salida.</li>
<li><strong>¿Tu sistema es de alto riesgo según el AI Act?</strong> Y, si lo es, qué plan tienes hasta diciembre de 2027.</li>
</ol>

<blockquote>Para tu cliente, el modelo que usas es un subcontratista más. Con la diferencia de que cambia cada pocos meses.</blockquote>

<div class="callout"><span class="k">Para tener preparado</span>
<ul>
<li>Un inventario de las funciones de tu producto que usan IA.</li>
<li>Una ficha por modelo: proveedor, ubicación, uso de los datos y contrato.</li>
<li>Tu análisis, por escrito, de si algún sistema es de alto riesgo.</li>
<li>Una política de uso de IA que puedas compartir con tus clientes.</li>
</ul></div>
""",
    },
    {
        "slug": "caida-nube-riesgo-concentracion-dora",
        "title": "Una zona de la nube cae ocho horas: cómo contestar a la pregunta de concentración",
        "card": "Una zona de la nube cae ocho horas: la pregunta de concentración",
        "desc": "El 20 de octubre de 2026, un fallo eléctrico en una zona de Google Cloud en Londres afectó a bancos británicos durante casi ocho horas. Por qué tu cliente te preguntará dónde corre tu servicio.",
        "category": "Riesgo de concentración",
        "big": "8 horas",
        "date": "2027-02-02",
        "minutes": 5,
        "cta": "reserva",
        "related": ["proveedores-criticos-dora-2027", "estrategia-de-salida-dora-proveedor"],
        "sources": [GCP_TECHREPUBLIC, GCP_ITPRO, DORA, ESAS_2027],
        "body": """
<p>El 20 de octubre de 2026, un fallo eléctrico en una de las zonas de disponibilidad de Google Cloud en Londres provocó una interrupción de casi ocho horas. Según la prensa británica, afectó a las aplicaciones y los servicios de varios bancos, además de a servicios públicos y empresas de otros sectores.</p>
<p>No fue el primer caso ni será el último. Lo importante para un proveedor es la pregunta que viene detrás: si tu servicio corre en esa nube, ¿qué le pasa a tu cliente financiero cuando esa nube falla?</p>

<h2>Por qué tu cliente te lo pregunta</h2>
<p>Antes de contratar servicios TIC que soporten funciones esenciales o importantes, DORA obliga a las entidades financieras a valorar el riesgo de concentración (art. 29): contratar a un proveedor difícil de sustituir o acumular varios contratos con el mismo proveedor o con proveedores estrechamente vinculados.</p>
<p>Google Cloud está, además, entre los 19 proveedores TIC críticos que las autoridades europeas designaron para 2027. Para tu cliente, la nube en la que corres es un subcontratista de tu cadena y, muchas veces, también un proveedor suyo directo.</p>

<blockquote>Que tu proveedor de nube sea crítico no te quita la pregunta. Te la hace más probable.</blockquote>

<h2>Las cuatro respuestas que conviene tener</h2>
<ol>
<li><strong>Dónde corres:</strong> proveedor, regiones y zonas, y dónde están las copias de seguridad.</li>
<li><strong>Qué pasa si cae una zona:</strong> si tu servicio está repartido en varias y qué has probado.</li>
<li><strong>Qué pasa si cae una región entera:</strong> un tiempo de recuperación realista y la pérdida de datos máxima, con el resultado de la última prueba.</li>
<li><strong>Qué depende de terceros:</strong> correo, autenticación, pagos o monitorización que también corren en la misma nube.</li>
</ol>
<div class="callout"><span class="k">Lo que no conviene contestar</span>
<p>«Nuestro proveedor de nube garantiza un 99,99 % de disponibilidad.» Tu cliente no te pregunta por el acuerdo de nivel de servicio de tu proveedor, sino por el tuyo y por lo que harás cuando ese acuerdo no se cumpla.</p></div>
<p>Una respuesta clara, con datos de pruebas reales, convierte una pregunta incómoda en un argumento de venta.</p>
""",
    },
]
