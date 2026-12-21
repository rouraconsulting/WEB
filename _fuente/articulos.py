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
]
