# -*- coding: utf-8 -*-
"""English content of rouraconsulting.es (/en/): the same pages as the Spanish site.

Every Spanish page has its English twin. build.py pairs them (PARES) for the ES/EN switch and hreflang.
Keep this file in step with contenido.py and articulos.py: when a Spanish text changes, change it here too.
"""
import datetime

MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
def date_en(iso):
    d = datetime.date.fromisoformat(iso)
    return f"{d.day} {MONTHS[d.month-1]} {d.year}"

LEGAL_NEWS = ("Controller: Josep Roura Fernández (Roura Consulting). Purpose: to send you the weekly email. Basis: your consent. "
              "Processor: Supabase, with data held in the European Union. Rights and unsubscribing: hola@rouraconsulting.es.")
LEGAL_MINI = ("Controller: Josep Roura Fernández (Roura Consulting). Purpose: to answer your enquiry and, only if you tick the box, to send you updates. "
              "Basis: your request and your consent. Processors: Zapier and Notion, which may process data in the US with safeguards. "
              "Rights: access, rectification, erasure and others at hola@rouraconsulting.es. More information in the <a href=\"/en/privacy/\">privacy policy</a>.")

FAQ = [
    ("Does DORA apply to my company?", "DORA applies to financial entities, but they must pass contractual and control requirements on to their ICT suppliers. If your client is an EU financial entity, they will ask you anyway."),
    ("I already have ISO 27001 or SOC 2. Does it help?", "It saves a lot of work. We start from what you already have and focus on what DORA adds: subcontracting, exit, incident assistance, access and audit, data location and testing."),
    ("Do you certify that I comply with DORA?", "No, and nobody should promise you that: the regulated entity is your client. What we do is prepare you to pass their assessment with solid answers, evidence and contracts."),
    ("How much of my team’s time do you need?", "About 4–6 hours for the diagnostic: kick-off, two interviews and the closing session."),
    ("How do you handle our information?", "We sign an NDA from day one and work in your own secure workspace. We only use enterprise AI tools that do not train on your data, and a consultant reviews everything."),
    ("Do you work with financial entities?", "Not as clients. We work for technology suppliers that sell to financial entities: that is our whole focus."),
    ("Do you work outside Spain?", "Yes, in English, Spanish and Catalan, with suppliers from any country that sell to EU financial entities."),
]

SERVICES = [
    {"id": "diagnostic", "es": "diagnostico", "tag": "The first step", "name": "DORA Diagnostic for suppliers",
     "pitch": "Know exactly what your client will ask for, what you are missing and what to do first.",
     "para": "You have received a DORA questionnaire or annex, you are renewing a contract with a financial entity, or you want to join its supplier panel.",
     "includes": ["Review of your contracts against DORA Article 30", "Two interviews with your team (management and technical)", "Our own questionnaire, mapped to DORA and ISO 27001", "Gap matrix prioritised by impact on your client", "Executive report and 90-day action plan", "Closing session and 30-day review"],
     "time": "2–3 weeks", "team": "4–6 hours of your team’s time",
     "note": "If you have ISO 27001 or SOC 2, we start from there and focus on what DORA adds."},
    {"id": "extended", "es": "ampliado", "tag": "If you are aiming for ISO 27001", "name": "Extended DORA + ISO 27001 Diagnostic",
     "pitch": "The DORA diagnostic plus your starting point towards ISO 27001, in a single engagement.",
     "para": "You want to get ISO 27001 certified in the coming months, or your clients are starting to ask for it on top of DORA.",
     "includes": ["Everything in the DORA Diagnostic", "Check against the Annex A controls of ISO/IEC 27001:2022", "Roadmap towards certification, with priorities shared with DORA"],
     "time": "Set out in the proposal (within 48 hours)", "team": "A little more than the DORA Diagnostic: set out in the proposal",
     "note": "We do not certify: an accredited certification body does that. We get you ready to go for it."},
    {"id": "kit", "es": "kit", "tag": "Reusable", "name": "Questionnaire and evidence kit",
     "pitch": "Answer once and reuse it with the next bank.",
     "para": "You receive similar questionnaires from several clients and start from scratch every time.",
     "includes": ["Answer library tailored to your service", "Baseline policies: security, continuity, incidents, subcontracting and exit", "Evidence index: which document backs up each answer", "Data sheet for your clients’ register of information"],
     "time": "2–3 weeks", "team": "Set out in the proposal",
     "note": "Supplier Ready bundle: diagnostic and kit together, with scope and price fixed in the proposal."},
    {"id": "annex", "es": "anexo", "tag": "Negotiation", "name": "DORA annex support",
     "pitch": "Sign an annex you can actually comply with, without stalling the sale.",
     "para": "Your client has sent you a DORA annex to sign and you are not sure what to accept, what to qualify and what to counter-propose.",
     "includes": ["Operational review of each clause against what you can really deliver", "Workable counter-proposals: audit, notice periods, incident assistance, exit", "Arguments for the meeting with your client"],
     "time": "Fitted to your negotiation timeline", "team": "Set out in the proposal",
     "note": "Legal drafting is done by a partner lawyer, who invoices separately."},
    {"id": "grc", "es": "grc", "tag": "Ongoing", "name": "Fractional GRC",
     "pitch": "Your external third-party risk lead, without a new hire.",
     "para": "You sell to several financial entities and the requests never stop: questionnaires, register data, audits.",
     "includes": ["New questionnaires and requests from your clients", "Evidence and policies always up to date", "Support during your clients’ audits", "Quarterly report for management"],
     "time": "Minimum 6 months", "team": "Up to 10 hours a month of our time",
     "note": "Most clients start with a diagnostic and continue with the monthly fee."},
]

ART30_2 = ["Clear description of the services and the conditions for subcontracting", "Locations where the service is provided and data is processed", "Availability, authenticity, integrity and confidentiality of data", "Access, recovery and return of data on termination", "Description of the service levels", "Assistance with ICT incidents at no extra cost or at a cost set in advance", "Cooperation with the competent authorities", "Termination rights and minimum notice periods", "Participation in security awareness and training programmes"]
ART30_3 = ["Service levels with measurable targets", "Notice periods and duty to report changes", "Contingency plans implemented and tested", "Participation in the client’s TLPT", "Rights of access, inspection and audit", "Exit strategy with a transition period"]

NEEDS = ["I have received a DORA questionnaire", "I have been sent a DORA annex", "Data for the register of information", "An audit by a client", "Getting ready before I am asked", "Something else"]
DEADLINES = ["This week", "This month", "This quarter", "No date"]
TYPES = ["Technology supplier (SaaS / MSP / hosting / IT consultancy)", "Financial entity", "Other"]

# ---------------------------------------------------------------- blog
DORA = ("Regulation (EU) 2022/2554 on digital operational resilience for the financial sector (DORA)", "https://eur-lex.europa.eu/eli/reg/2022/2554/oj")
DR_1773 = ("Commission Delegated Regulation (EU) 2024/1773: policy on contractual arrangements for ICT services supporting critical or important functions", "https://eur-lex.europa.eu/eli/reg_del/2024/1773/oj")
DR_532 = ("Commission Delegated Regulation (EU) 2025/532: subcontracting of ICT services supporting critical or important functions", "https://eur-lex.europa.eu/eli/reg_del/2025/532/oj")
IR_2956 = ("Commission Implementing Regulation (EU) 2024/2956: templates for the register of information", "https://eur-lex.europa.eu/eli/reg_impl/2024/2956/oj")
ESAS_2027 = ("EBA, EIOPA and ESMA press release of 16 December 2026 designating 19 critical ICT third-party providers", "https://www.eba.europa.eu/publications-and-media/press-releases/eba-eiopa-and-esma-designate-19-ict-third-party-providers-critical-based-their-2026-dora-designation")

# Sources of the scheduled articles (Dec 2026 – Feb 2027)
BDE_REDSYS = ("Banco de España press release of 16 December 2026: guidance on protecting customers after cyber incidents (in Spanish)", "https://www.bde.es/f/webbe/GAP/Secciones/SalaPrensa/NotasInformativas/26/presbe2026-120.pdf")
ELPAIS_REDSYS = ("El País, 14 December 2026: Redsys acknowledges a cyberattack that may have compromised bank card data (in Spanish)", "https://elpais.com/economia/2026-12-14/redsys-reconoce-un-ciberataque-que-habria-comprometido-los-datos-de-hasta-tres-millones-de-tarjetas-bancarias.html")
XATAKA_REDSYS = ("Xataka: Redsys confirms a cyberattack with around 500,000 bank cards potentially affected (in Spanish)", "https://www.xataka.com/seguridad/redsys-confirma-ciberataque-unas-500-000-tarjetas-bancarias-potencialmente-afectadas-espana")
ELDIARIO_REDSYS = ("elDiario.es, 14 December 2026: a cyberattack on Redsys steals data from at least half a million cards (in Spanish)", "https://www.eldiario.es/1_d199e7")
THINKBIG_REDSYS = ("Think Big (Telefónica): the Redsys cyberattack during Black Friday, what happened (in Spanish)", "https://blogthinkbig.com/ciberataque-redsys-tarjetas-bancarias-espana")
CNMV_2025 = ("CNMV, guide to reporting the register of information on ICT service providers (20 February 2025)", "https://cnmv.es/DocPortal/Ciberseguridad/Comunicacion_registro_proveedores_en.pdf")
CNMV_2026 = ("CNMV, operations guide to report the register of information on ICT service providers (2026)", "https://www.cnmv.es/DocPortal/Ciberseguridad/ProcOperRepRegProvDORA2026en.pdf")
BDE_VALIDATIONS = ("Banco de España, validation rules for the DORA register of information, DORA 4.0 taxonomy (in Spanish)", "https://www.bde.es/f/webbe/INF/MenuVertical/Supervision/Normativa_y_criterios/informacion/info_reg_DORA/Cuadernillo_Validaciones_DORA.pdf")
ESAS_INCIDENTS = ("EBA, EIOPA and ESMA, joint report of 3 June 2026 on major ICT-related incidents in 2025 (JC 2026 16)", "https://eba.europa.eu/sites/default/files/2026-06/29b60c21-4ff3-4e1e-9308-7c8225d5cc01/ESAs%202025%20report%20on%20major%20ICT-related%20incidents.pdf")
DR_301 = ("Commission Delegated Regulation (EU) 2025/301: content and time limits for reporting major ICT-related incidents", "https://eur-lex.europa.eu/eli/reg_del/2025/301/oj")
DR_1772 = ("Commission Delegated Regulation (EU) 2024/1772: criteria for classifying ICT-related incidents", "https://eur-lex.europa.eu/eli/reg_del/2024/1772/oj")
ISO_27001 = ("ISO/IEC 27001:2022, International Organization for Standardization", "https://www.iso.org/standard/27001")
CRA = ("Regulation (EU) 2024/2847 on horizontal cybersecurity requirements for products with digital elements (Cyber Resilience Act)", "https://eur-lex.europa.eu/eli/reg/2024/2847/oj")
CRA_REPORTING = ("European Commission: Cyber Resilience Act, reporting obligations", "https://digital-strategy.ec.europa.eu/en/policies/cra-reporting")
AI_ACT = ("Regulation (EU) 2024/1689 on artificial intelligence (AI Act)", "https://eur-lex.europa.eu/eli/reg/2024/1689/oj")
AI_OMNIBUS_WC = ("White & Case, 2026: the AI Omnibus (Regulation (EU) 2026/1744) enters into force, amending the AI Act", "https://www.whitecase.com/insight-alert/eu-ai-omnibus-enters-force-amending-ai-act")
AI_OMNIBUS_OR = ("Orrick, 29 July 2026: the AI Omnibus sets 2 December 2027 for Annex III high-risk systems", "https://www.orrick.com/en/Insights/2026/07/EU-AI-Act-Update-Digital-Omnibus-Finalizes-8-Compliance-Changes")
GCP_TECHREPUBLIC = ("TechRepublic, 21 October 2026: Google Cloud London outage disrupts banking and business services", "https://www.techrepublic.com/article/news-google-cloud-london-outage-emea-uk/")
GCP_ITPRO = ("ITPro: the Google Cloud outage explained (europe-west2-b zone, London)", "https://www.itpro.com/infrastructure/the-google-cloud-outage-explained-what-happened-who-was-affected-and-what-can-we-learn-from-the-incident")

ARTICLES = [
    {
        "slug": "dora-is-not-your-regulation", "es": "dora-no-es-tu-reglamento",
        "title": "DORA is not your regulation (but it is your problem)",
        "card": "DORA is not your regulation (but it is your problem)",
        "desc": "If you sell technology to banks, insurers or payment institutions, DORA does not regulate you directly. It reaches you through four routes. What they are and what to have ready.",
        "category": "DORA for suppliers", "big": "4 routes", "date": "2026-12-21", "minutes": 5, "cta": "booking",
        "related": ["critical-or-important-function", "register-of-information-supplier-data"],
        "sources": [DORA, ESAS_2027, IR_2956],
        "body": """
<p>“DORA doesn’t apply to us, we’re not a bank.” Technically, that is true. Commercially, it is one of the most expensive things a technology supplier can say.</p>

<h2>Who is actually bound by it</h2>
<p>DORA, Regulation (EU) 2022/2554, has applied since 17 January 2025 to financial entities in the Union: banks, insurers, payment institutions, asset managers and the rest of the list in the regulation. They are the regulated ones.</p>
<p>Technology suppliers only come under direct European oversight if they are designated as critical. For 2027 there are 19, and the list includes names such as Amazon Web Services, Google Cloud, Microsoft, SAP and IBM. If you run a 30-person SaaS company, you will not be on it.</p>
<p>But DORA makes it clear that the financial entity remains fully responsible for compliance even when it buys ICT services from third parties. And it has to be able to prove that to its supervisor. That is where you come in.</p>

<h2>The four routes by which DORA reaches your inbox</h2>
<ol>
<li><strong>A due diligence questionnaire before signing.</strong> Before hiring you, your client has to assess the risks of doing so. It does that with questions: security, continuity, incidents, subcontracting, data location.</li>
<li><strong>A contract annex with the Article 30 clauses.</strong> Nine are mandatory in any contract for ICT services. If your service supports a critical or important function of your client, six more are added.</li>
<li><strong>A request for data for their register of information.</strong> Every entity keeps an inventory of all its ICT contracts, using official templates, and submits it to its supervisor. Much of that data only you have.</li>
<li><strong>Audit rights and participation in testing.</strong> If you support a critical or important function, your client needs rights of access, inspection and audit over you, and may ask you to take part in its threat-led penetration testing.</li>
</ol>

<h2>Why “it doesn’t apply to us” drags out the sale</h2>
<p>Your client cannot sign a contract that leaves out what DORA requires of it, nor close a due diligence with vague answers. So the conversation does not end: it drags on. More questions arrive, procurement puts the file on hold and the signing date slips.</p>
<p>Meanwhile, the supplier that turns up with its answers ready shortens its sales cycle. From the outside it looks like red tape. From inside the bank, it is the difference between a file that gets closed and one that stays open.</p>

<blockquote>Critical providers are overseen by Europe. You are assessed by your client, because your client answers for you.</blockquote>

<h2>What to have ready</h2>
<div class="callout"><span class="k">Short list</span>
<ul>
<li>A clear description of your service and of which parts you subcontract.</li>
<li>The countries you provide the service from and where you store data.</li>
<li>A data sheet for your clients’ register of information.</li>
<li>Up-to-date baseline policies: security, continuity, incidents, subcontracting and exit.</li>
<li>A position on audits and on the cost of your incident assistance.</li>
<li>The answer to one question: does your service support a critical or important function of your client? If you don’t know, ask.</li>
</ul></div>
<p>None of this turns you into a regulated entity. It turns you into the supplier that is easy to hire.</p>
""",
    },
    {
        "slug": "critical-or-important-function", "es": "funcion-esencial-o-importante",
        "title": "Critical or important function: the question that decides whether your contract has 9 DORA clauses or 15",
        "card": "Critical or important function: 9 clauses or 15?",
        "desc": "DORA Article 30 sets 9 minimum clauses for any ICT contract and 6 more if your service supports a critical or important function. Who decides, and what changes.",
        "category": "Contracts and Article 30", "big": "9 or 15", "date": "2026-12-21", "minutes": 6, "cta": "checklist",
        "related": ["dora-audit-rights", "dora-is-not-your-regulation"],
        "sources": [DORA],
        "body": """
<p>One question decides whether your contract with a bank has nine DORA clauses or fifteen. And hardly any supplier asks its client: <strong>does my service support a critical or important function?</strong></p>

<h2>What a critical or important function is</h2>
<p>In short, DORA defines it as a function whose disruption would materially impair the entity’s financial performance, its soundness, the continuity of its services or its ability to comply with regulation. A claims-handling platform at an insurer, the payments core of a payment institution or a bank’s loan origination system usually qualify. An internal survey tool, normally not.</p>
<p>The key point: <strong>that classification is not yours to make.</strong> Your client makes it, based on its own functions. The same product can be critical for one client and secondary for another.</p>

<h2>The minimum for any ICT contract (Article 30(2))</h2>
<p>If your service does not support a critical or important function, the contract must still include at least nine elements:</p>
<ol>
<li>A clear description of the services, stating whether they may be subcontracted and on what conditions.</li>
<li>The locations from which the service is provided and data is processed, with a duty to give notice if they change.</li>
<li>Provisions on the availability, authenticity, integrity and confidentiality of data.</li>
<li>Guarantees of access, recovery and return of data if the contract ends or the provider becomes insolvent.</li>
<li>A description of the service levels.</li>
<li>The obligation to assist with ICT incidents at no extra cost or at a cost set in advance.</li>
<li>The obligation to cooperate with the competent authorities.</li>
<li>Termination rights and minimum notice periods.</li>
<li>The conditions for taking part in the entity’s security awareness and training programmes.</li>
</ol>

<h2>The six added if it is critical or important (Article 30(3))</h2>
<ul>
<li><strong>Service levels with measurable targets</strong>, quantitative and qualitative, so your client can monitor you.</li>
<li><strong>Notice periods and a duty to report</strong> any change that could affect the service.</li>
<li><strong>Contingency plans implemented and tested</strong>, and matching security measures.</li>
<li><strong>Participation in your client’s threat-led penetration testing</strong> (TLPT).</li>
<li><strong>Rights of access, inspection and audit</strong>, for the entity, whoever it appoints and its supervisor.</li>
<li><strong>An exit strategy</strong> with an adequate transition period.</li>
</ul>

<h2>Why it pays to ask early</h2>
<p>It changes the scope of everything else: the questionnaire you will answer, the annex you will sign and the commitments you will carry for years. Answering a questionnaire with the minimum in mind and finding out later that you are critical means redoing the work, and sometimes renegotiating the price.</p>
<div class="callout"><span class="k">How to ask</span>
<p>“To prepare the DORA documentation properly, could you confirm whether, under your classification, our service supports a critical or important function? It helps us propose the right service levels, audit model and exit plan from the start.”</p></div>
<p>If the answer is “yes”, get ready for all fifteen. If it is “no”, focus on the nine and get the classification in writing. And if your client does not know yet, propose both scenarios yourself: you come across as the supplier that understands how the assessment works.</p>
""",
    },
    {
        "slug": "dora-audit-rights", "es": "derechos-de-auditoria-dora",
        "title": "DORA audit rights: how to organise them without spending the year hosting auditors",
        "card": "Audit rights without spending the year hosting auditors",
        "desc": "If you support critical or important functions, your client needs audit rights over you. They cannot be removed, but they can be organised. What the technical standard allows and what to propose.",
        "category": "Contracts and Article 30", "big": "1 client or 5", "date": "2026-12-21", "minutes": 6, "cta": "booking",
        "related": ["critical-or-important-function", "dora-subcontractors"],
        "sources": [DORA, DR_1773],
        "body": """
<p>One client with the right to audit you is manageable. Five is a full-time job.</p>

<h2>What DORA requires</h2>
<p>If your service supports critical or important functions of a financial entity, the contract must give the entity rights of access, inspection and audit over you. For the entity, for whoever it appoints and for its supervisor.</p>
<p>That clause is not up for negotiation: it is mandatory for the entity, which cannot sign without it. Asking for it to be removed does not work, and it signals exactly the opposite of what you want to signal.</p>

<h2>What you can organise: how the rights are exercised</h2>
<p>The technical standard on contracts, Commission Delegated Regulation (EU) 2024/1773, Article 8, allows the entity to rely also on:</p>
<ul>
<li>third-party certifications,</li>
<li>internal or third-party audit reports, such as a SOC 2 or an ISAE 3000,</li>
<li>pooled audits with other clients that use the same service.</li>
</ul>
<p>With conditions: they must cover the systems and controls that matter for the contracted service, be up to date and come from someone competent. And the client keeps its right to audit you if it needs to.</p>

<blockquote>The difference between a year full of auditors and a quiet year is usually who comes to the negotiation with a proposal.</blockquote>

<h2>What to propose</h2>
<p>A good audit model fits on one page and answers six questions:</p>
<ol>
<li><strong>Evidence first.</strong> Which reports and certificates you provide up front, and how often you refresh them.</li>
<li><strong>Notice.</strong> How far in advance an on-site audit is announced, except in an emergency or at the supervisor’s request.</li>
<li><strong>Scope.</strong> Limited to the systems, locations and controls of the contracted service.</li>
<li><strong>Frequency.</strong> How many ordinary audits a year, and how they are coordinated if several clients want to audit the same thing.</li>
<li><strong>Costs.</strong> Who pays for what, especially if the audit goes beyond what was agreed.</li>
<li><strong>Confidentiality.</strong> How your other clients’ data is protected, above all in shared services.</li>
</ol>
<div class="callout"><span class="k">Watch out</span>
<p>None of these conditions may in practice prevent your client, or its supervisor, from exercising its rights when it needs to. Proposing how is reasonable. Blocking it is not.</p></div>
<p>The practical effect is large: with a good evidence pack, most requests are settled without anyone visiting your office. And when someone does come, they know what to look at.</p>
""",
    },
    {
        "slug": "dora-subcontractors", "es": "subcontratistas-dora",
        "title": "Your subcontractors are now your client’s business: what they will ask you",
        "card": "Your subcontractors are now your client’s business",
        "desc": "The DORA technical standard on subcontracting has been in force since 22 July 2025. The four questions you will get and the list worth having ready.",
        "category": "DORA for suppliers", "big": "4 questions", "date": "2026-12-21", "minutes": 5, "cta": "checklist",
        "related": ["register-of-information-supplier-data", "critical-ict-providers-dora-2027"],
        "sources": [DR_532, DORA],
        "body": """
<p>Your hosting provider has not signed anything with your financial client. Even so, your client is going to ask you about it.</p>

<h2>What has changed</h2>
<p>The DORA technical standard on subcontracting, Commission Delegated Regulation (EU) 2025/532, has been in force since 22 July 2025. If you subcontract part of a service that supports a critical or important function of your client, your client has to assess that subcontracting chain and monitor it for the whole life of the contract.</p>
<p>The standard does not regulate you: it regulates your client. But the only way your client can comply with it is by asking you.</p>

<h2>The four questions you will get</h2>
<ol>
<li><strong>What you subcontract, to whom and from where.</strong> Which parts of the service depend on others, which companies they are and in which countries they operate.</li>
<li><strong>How you choose and monitor those subcontractors.</strong> What due diligence you carry out before hiring them and how you follow up afterwards.</li>
<li><strong>Whether you pass your obligations on to them.</strong> Whether what you commit to with your client (security, audit, incidents, continuity) is also in your contracts with them.</li>
<li><strong>How much notice you give if you change one.</strong> And what your client can do if it is not happy with the change.</li>
</ol>

<h2>What counts as a subcontractor</h2>
<p>More than you might think. The cloud your product runs on, the email or messaging provider, the data centre holding your backups, the outsourced weekend support, the monitoring service… Anything involved in delivering the service your client has bought can be part of the chain.</p>

<blockquote>A well-built subcontractor list works for all your clients and for their register of information.</blockquote>

<h2>The list worth having ready</h2>
<div class="callout"><span class="k">For each subcontractor</span>
<ul>
<li>Legal name and country of its head office.</li>
<li>Which part of the service it provides.</li>
<li>Where it provides it from and where the data is.</li>
<li>Which contract you have with it and whether it includes your obligations to financial clients.</li>
<li>How you assessed it and when you review it.</li>
<li>How much notice you give your clients of a change.</li>
</ul></div>
<p>In most companies this information exists, but it is spread across three people. Putting it in one place takes an afternoon and saves weeks of back-and-forth with every bank.</p>
""",
    },
    {
        "slug": "register-of-information-supplier-data", "es": "registro-de-informacion-datos-proveedor",
        "title": "DORA register of information: the six data points your client will ask you for",
        "card": "Register of information: the six data points you will be asked for",
        "desc": "Your financial client submits an inventory of all its ICT contracts to its supervisor, using official templates. Six data points only you have, and how to send them the same way every time.",
        "category": "Register of information", "big": "6 fields", "date": "2026-12-21", "minutes": 5, "cta": "booking",
        "related": ["dora-subcontractors", "critical-ict-providers-dora-2027"],
        "sources": [IR_2956, DORA],
        "body": """
<p>“Hello. For our register of information we need the following data. Could you send it to us by Friday?” If you sell technology to a financial entity, you will probably get this email every year.</p>

<h2>What the register of information is</h2>
<p>DORA requires every financial entity to keep an inventory of all its contracts for ICT services and to submit it to its supervisor. It is not a free format: the templates are official and set out in Commission Implementing Regulation (EU) 2024/2956.</p>
<p>It is not red tape for its own sake. These registers show supervisors who the financial sector depends on, and that is where, for example, the designation of critical providers comes from. Your client is missing data that only you have.</p>

<h2>The six data points you will be asked for</h2>
<ol>
<li><strong>Your legal identifier and the country of your head office.</strong> The LEI code or, failing that, the EUID from the business register.</li>
<li><strong>Which ICT service you provide</strong>, classified according to the official taxonomy in the templates.</li>
<li><strong>Which country you provide it from and where you store the data.</strong></li>
<li><strong>The contract dates and notice periods.</strong></li>
<li><strong>Your subcontractors in the chain for that service.</strong></li>
<li><strong>Your ultimate parent company</strong>, if you belong to a group.</li>
</ol>

<blockquote>If every client receives the same data, nobody writes back asking for clarification.</blockquote>

<h2>The trick that saves the most time: a supplier data sheet</h2>
<p>Prepare a sheet with these fields and always send it the same way, to all your financial clients. The advantages:</p>
<ul>
<li>You answer in minutes, not days.</li>
<li>You avoid two people in your company giving two clients different data.</li>
<li>When something changes, such as a subcontractor or a location, you update one document and tell everyone at once.</li>
</ul>
<div class="callout"><span class="k">Tip</span>
<p>If you do not have an LEI code yet, check how long it takes to be issued before the request season starts. And share the sheet with whoever in your company answers the “we need this for the register” emails. They will thank you.</p></div>
""",
    },
    {
        "slug": "critical-ict-providers-dora-2027", "es": "proveedores-criticos-dora-2027",
        "title": "The 19 critical ICT providers for 2027, and why they affect you even if you are not on the list",
        "card": "The 19 critical providers for 2027 and why they affect you",
        "desc": "On 16 December 2026, the EBA, EIOPA and ESMA designated 19 critical ICT third-party providers to the financial sector for 2027. Where the list comes from and what it means for you.",
        "category": "News", "big": "19", "date": "2026-12-21", "minutes": 4, "cta": "booking",
        "related": ["register-of-information-supplier-data", "dora-is-not-your-regulation"],
        "sources": [ESAS_2027, DORA],
        "body": """
<p>Amazon Web Services, Google Cloud, Microsoft, SAP, IBM… and fourteen more. On 16 December 2026, the three European supervisory authorities (the EBA, EIOPA and ESMA) published the 19 critical ICT third-party providers to the European financial sector for 2027. They will be under direct European oversight.</p>
<p>If you run a 30-person SaaS company, that list is not about you. But look at where it comes from.</p>

<h2>The list comes from the registers of information</h2>
<p>Every bank, insurer and payment institution submits to its supervisor an inventory of all its contracts for ICT services: the register of information. From those inventories, the authorities can see which providers the sector depends on and which would be a problem if they failed.</p>
<p>If you provide an ICT service to a financial entity, your company is in that inventory. With your identifier, your service, your country and your subcontractors.</p>

<blockquote>The 19 on the list are overseen by Europe. You are assessed by your client, because your client answers for you.</blockquote>

<h2>What it means for a supplier that is not on the list</h2>
<ul>
<li><strong>Your client keeps assessing you.</strong> That is where the questionnaires, the DORA annexes and the “we need this data by Friday” emails come from.</li>
<li><strong>If your product runs on one of the 19, you will be asked about it.</strong> For your client it is a subcontractor in your chain and a possible concentration risk. Be clear on your answer about regions, backups and what would happen if that provider failed.</li>
<li><strong>Your data feeds supervisory decisions.</strong> Incomplete data, or data that differs from client to client, raises questions. A single supplier data sheet prevents most of them.</li>
</ul>

<h2>What to do now</h2>
<p>Have ready the data sheet your client will ask you for its register, and an up-to-date list of your subcontractors. The request season starts in January, and whoever answers fast and consistently becomes the supplier nobody has to chase.</p>
""",
    },
    # ---------------------------------------------------------------- scheduled: published automatically on their date (build.py)
    {
        "slug": "redsys-attack-questions-for-suppliers", "es": "ataque-redsys-preguntas-a-proveedores",
        "title": "The Redsys attack and the questions your financial clients will ask you in 2027",
        "card": "Redsys: the questions your clients will ask you in 2027",
        "desc": "An incident at a provider used by almost every Spanish bank forces banks to review all their other providers too. What is known, what the Banco de España asked for and which questions you will get.",
        "category": "News", "big": "2 weeks", "date": "2026-12-29", "minutes": 5, "cta": "booking",
        "related": ["dora-incident-reporting-deadlines-supplier", "dora-audit-rights"],
        "sources": [ELPAIS_REDSYS, XATAKA_REDSYS, ELDIARIO_REDSYS, THINKBIG_REDSYS, BDE_REDSYS, DORA],
        "body": """
<p>On 14 December, Redsys, the platform that processes card payments for practically every bank in Spain, acknowledged a cyberattack on its e-commerce payment gateway. According to the company, it detected and neutralised the attack on 30 November, on Cyber Monday, and around 500,000 cards may have been affected. Other press reports put the figure as high as three million.</p>
<p>This article is not about how it happened: the investigation is still open and no technical report has been published. It is about what an incident like this changes in the relationship between a bank and all its technology suppliers, starting with you.</p>

<h2>What is known, with dates</h2>
<ul>
<li><strong>27 to 30 November:</strong> according to the press, the period in which data from cards used for online purchases was stolen.</li>
<li><strong>30 November:</strong> Redsys detects and neutralises the incident, according to the company.</li>
<li><strong>From 9 December:</strong> Visa and Mastercard alert financial institutions.</li>
<li><strong>14 December:</strong> Redsys makes it public.</li>
<li><strong>16 December:</strong> the Banco de España publishes guidance for card-issuing banks.</li>
</ul>

<h2>What the Banco de España asked for</h2>
<p>The guidance of 16 December is addressed to card-issuing banks, not to Redsys or other providers. But it describes very well what a supervisor expects to see after an incident at a third party:</p>
<ul>
<li>Assess the risk <strong>in coordination with the provider</strong>: which cards, which data and what risk of fraud.</li>
<li>Classify the incident under DORA and, if it is major, report it to the supervisor.</li>
<li>Decide whether to inform customers and, if not, record why in writing.</li>
<li>Keep a record of how the incident evolved: when it became known, what was decided and with what result.</li>
</ul>
<p>Almost all of that depends on information that, when the failure is at a third party, only the third party has.</p>

<blockquote>When the incident is at a supplier, the bank has to answer to its supervisor with data that is not its own.</blockquote>

<h2>The questions you will get</h2>
<p>After an incident with this much impact, banks do not just review the provider involved: they review all of them. If you sell technology to a financial entity, get ready for these questions in the next questionnaire or at the next renewal:</p>
<ol>
<li><strong>How quickly will you tell us about an incident that affects us?</strong> Through which channel, to whom and with what minimum information.</li>
<li><strong>Which of our data do you process, and where?</strong> Above all, payment data or end-customer data.</li>
<li><strong>Which logs do you keep, and for how long?</strong> They will need them to reconstruct what happened and explain it to their supervisor.</li>
<li><strong>How would you help us inform our customers?</strong> Which data was affected, what message and by when.</li>
<li><strong>Who else is in your chain?</strong> An incident at your subcontractor is also an incident for them.</li>
</ol>
<p>DORA already requires your contract with a financial entity to include your assistance with ICT incidents, at no extra cost or at a cost set in advance. After Redsys, the question is no longer whether that clause exists, but whether it works.</p>

<h2>What to have ready</h2>
<div class="callout"><span class="k">Short list</span>
<ul>
<li>A procedure for notifying financial clients, with deadlines, contacts and the information you will send at each stage.</li>
<li>A map of each client’s data: what you process, where, and who else is involved.</li>
<li>A log retention policy you can show.</li>
<li>A draft end-customer notice that your client can adapt.</li>
</ul></div>
<p>You do not need to have suffered an incident to have this ready. You need to have it ready so that, if one comes, your client can close its file on time.</p>
""",
    },
    {
        "slug": "register-of-information-2027-timeline", "es": "registro-de-informacion-2027-calendario",
        "title": "Register of information 2027: why your client will email you in January",
        "card": "Register of information 2027: why they will email you in January",
        "desc": "Banks, insurers and asset managers submit their register of information every year, with data as at 31 December. The 2026 timeline, what you will be asked for and how to answer in a day.",
        "category": "Register of information", "big": "31 Dec", "date": "2027-01-05", "minutes": 5, "cta": "booking",
        "related": ["register-of-information-supplier-data", "dora-subcontractors"],
        "sources": [CNMV_2026, CNMV_2025, IR_2956, BDE_VALIDATIONS, DORA],
        "body": """
<p>If a bank emails you in January asking for “data for the register”, it is not a coincidence. It is the calendar.</p>

<h2>An annual inventory, with a snapshot at 31 December</h2>
<p>DORA requires every financial entity to keep a register of information covering all its contracts for ICT services and to submit it to its supervisor: in Spain, the Banco de España, the CNMV or the Directorate-General for Insurance and Pension Funds, depending on the type of entity. The templates are official and set out in Commission Implementing Regulation (EU) 2024/2956.</p>
<p>In the first year, the snapshot was taken at 31 March 2025. Since 2026, it is taken at 31 December of the previous year. For example, the CNMV asked its entities for the register in March 2026, with data as at 31 December 2025, and allowed corrections until 22 April.</p>

<h2>Why it affects you in January</h2>
<p>To submit in March, your client has to gather and check the data beforehand. And much of that data only you have. If the 2027 timeline looks like 2026, requests to suppliers will be concentrated in January and February.</p>
<p>On top of that, supervisors run every register through automated validation rules (the Banco de España publishes its own). A mistyped identifier or a country that does not match can get your client’s register sent back. So it will check what you send very carefully.</p>

<blockquote>You do not fill in the register. But if your data arrives late or wrong, your client has a problem. And then so do you.</blockquote>

<h2>What you will be asked for</h2>
<ol>
<li><strong>Your identifier:</strong> the LEI code or, if you do not have one, the EUID from the business register.</li>
<li><strong>Your legal name, the country of your head office and your ultimate parent company</strong>, if you belong to a group.</li>
<li><strong>The ICT service you provide</strong>, according to the taxonomy in the templates.</li>
<li><strong>Where you provide it from and where you store the data.</strong></li>
<li><strong>Your subcontractors</strong> in the chain for that service.</li>
<li><strong>Contract details:</strong> dates and notice periods.</li>
</ol>

<h2>How to answer in a day</h2>
<div class="callout"><span class="k">Before the email arrives</span>
<ul>
<li>Get an LEI code if you do not have one: it is the most direct way for your client to identify you.</li>
<li>Prepare a supplier data sheet with every field and name one person responsible for keeping it up to date.</li>
<li>Review your subcontractor list: locations, services and changes over the last year.</li>
<li>Always send the same data to all your clients, with the date it was last updated.</li>
</ul></div>
<p>Whoever answers in a day, with data that passes validation first time, becomes the supplier nobody has to chase. And in January, that shows.</p>
""",
    },
    {
        "slug": "answer-dora-questionnaire-supplier", "es": "responder-cuestionario-dora-proveedor",
        "title": "How to answer a 200-question DORA questionnaire without stopping your team",
        "card": "A 200-question DORA questionnaire, without stopping your team",
        "desc": "Due diligence questionnaires from banks and insurers are more alike than they look. A five-step method to answer them well, fast and only once.",
        "category": "Questionnaires", "big": "200", "date": "2027-01-07", "minutes": 6, "cta": "checklist",
        "related": ["critical-or-important-function", "dora-is-not-your-regulation"],
        "sources": [DORA, DR_1773],
        "body": """
<p>It arrives on a Friday. A spreadsheet with several tabs, around 200 questions and two weeks to answer. It comes from a bank’s procurement team, and the sale depends on it.</p>
<p>The usual reaction is to split it between three people and let each one answer as best they can. The result is usual too: answers that contradict each other, evidence that never gets attached and a second round of questions that drags everything out by a month.</p>

<h2>Why they send it</h2>
<p>DORA requires the financial entity to assess the risks before contracting an ICT service and to monitor the supplier afterwards. The technical standard on contractual policy, Commission Delegated Regulation (EU) 2024/1773, sets out that due diligence. The questionnaire is the practical way of doing it. That is why it cannot be “skipped”: your client has to keep a record of what you answered.</p>

<h2>A five-step method</h2>
<ol>
<li><strong>Sort before you answer.</strong> Group the questions into blocks (security, continuity, incidents, subcontracting, data and contract) and flag the ones that depend on whether your service supports a critical or important function. If you do not know that classification, ask.</li>
<li><strong>One owner, one voice.</strong> Appoint one person to coordinate and review every answer. Technical staff contribute; that person decides the final wording.</li>
<li><strong>Answer with facts, not intentions.</strong> “We have a continuity plan, last tested in October” is worth more than “we are committed to ensuring continuity”. If you do not have something, say so and add when you will.</li>
<li><strong>Every answer, its evidence.</strong> State which document proves it: a policy, a report, a certificate or a log. If you cannot share it, explain how it can be reviewed.</li>
<li><strong>Keep everything in a library.</strong> Question, answer, evidence, date and who approved it. The next questionnaire will largely be the same.</li>
</ol>

<blockquote>The first questionnaire takes weeks. The third, with a good answer library, takes days.</blockquote>

<h2>The mistakes that drag out the assessment</h2>
<ul>
<li>Answering “yes” without evidence: it triggers a request for documents.</li>
<li>Contradicting yourself across blocks, such as giving one recovery time in continuity and another in the contract annex.</li>
<li>Leaving the questions on subcontractors or data location blank.</li>
<li>Promising what you do not deliver: what you answer can end up in the contract.</li>
</ul>
<div class="callout"><span class="k">If you have just received one</span>
<p>Start with the questions your team takes longest to answer: subcontracting, data location, incidents and exit. The rest usually comes out of your policies and certificates.</p></div>
""",
    },
    {
        "slug": "dora-incident-reporting-deadlines-supplier", "es": "incidentes-dora-plazos-proveedor",
        "title": "If the incident is yours, the clock is your client’s: DORA reporting deadlines",
        "card": "If the incident is yours, the clock is your client’s",
        "desc": "Almost a third of major ICT incidents in the financial sector in 2025 came from a supplier failure. The deadlines your client has to report, and what it needs from you at each one.",
        "category": "Incidents", "big": "4 h", "date": "2027-01-12", "minutes": 5, "cta": "booking",
        "related": ["redsys-attack-questions-for-suppliers", "dora-subcontractors"],
        "sources": [ESAS_INCIDENTS, DR_301, DR_1772, DORA],
        "body": """
<p>In 2025, EU financial entities reported 3,383 major ICT-related incidents. According to the first annual report by the European supervisory authorities (the EBA, EIOPA and ESMA), 29% were caused by a failure attributable to a third-party provider.</p>
<p>In other words: in almost one in three major incidents, the bank had to explain to its supervisor something that had happened somewhere else.</p>

<h2>Your client’s deadlines</h2>
<p>The technical standard on incident reporting, Commission Delegated Regulation (EU) 2025/301, sets three moments:</p>
<ol>
<li><strong>Initial notification:</strong> as early as possible, within 4 hours of classifying the incident as major and no later than 24 hours after becoming aware of it.</li>
<li><strong>Intermediate report:</strong> within 72 hours of the initial notification.</li>
<li><strong>Final report:</strong> no later than one month after the latest intermediate report.</li>
</ol>
<p>To classify an incident as major, your client looks at, among other things, how many clients are affected, how long it lasts, which data has been compromised and whether critical services are hit. These are the criteria in Commission Delegated Regulation (EU) 2024/1772. If the failure is in your service, you know almost all of that before your client does.</p>

<blockquote>Your client has 4 hours from classifying the incident. If you take a day to tell them, their deadline no longer depends on them.</blockquote>

<h2>What your client needs from you at each stage</h2>
<ul>
<li><strong>First hours:</strong> what happened, since when, which services and which data are affected, and a contact who is available.</li>
<li><strong>First days:</strong> the likely cause, the measures taken, an estimated recovery time and whether other clients are affected.</li>
<li><strong>Closure:</strong> the root cause, the final impact and the measures to stop it happening again.</li>
</ul>
<p>DORA also requires your contract with a financial entity to include your assistance with ICT incidents related to the service, at no extra cost or at a cost set in advance.</p>

<h2>What to prepare</h2>
<div class="callout"><span class="k">Before the next incident</span>
<ul>
<li>A procedure for notifying financial clients, with deadlines in hours, not “working days”.</li>
<li>A notification template with the data your client will need for its own report.</li>
<li>A contact available at any hour or, at least, an on-call rota for major incidents.</li>
<li>One exercise a year with a client, even a tabletop one.</li>
</ul></div>
<p>The same report notes that half of the major incidents in 2025 were caused by system failures or malfunctions, and that only 10% were related to cybersecurity. Your procedure has to work for an outage with no attacker, too.</p>
""",
    },
    {
        "slug": "iso-27001-soc-2-vs-dora", "es": "iso-27001-soc-2-dora-diferencias",
        "title": "I have ISO 27001 or SOC 2: what am I missing for DORA?",
        "card": "I have ISO 27001 or SOC 2: what am I missing for DORA?",
        "desc": "An ISO 27001 certificate or a SOC 2 report saves you a lot of work with your financial clients, but not all of it. The seven things DORA asks for on top.",
        "category": "DORA for suppliers", "big": "+7", "date": "2027-01-14", "minutes": 6, "cta": "booking",
        "related": ["dora-is-not-your-regulation", "dora-audit-rights"],
        "sources": [DORA, DR_1773, DR_532, IR_2956, ISO_27001],
        "body": """
<p>“We have ISO 27001, so DORA is covered.” It is one of the things we hear most. And it is half true: the foundation is there, but DORA looks at things a certificate does not.</p>

<h2>What you already have</h2>
<p>An information security management system certified to ISO/IEC 27001:2022, or a SOC 2 Type II report, shows that you have policies, controls, risk management, incident management, continuity and regular review. For your financial client it is valuable evidence: many questions in its questionnaire can be answered with it, and the technical standard on contracts lets it rely on third-party certifications and reports when exercising its audit rights.</p>

<h2>The seven things DORA asks for on top</h2>
<ol>
<li><strong>Specific clauses in the contract.</strong> Article 30 sets at least nine, and six more if you support critical or important functions. ISO does not say what your contract with a bank must contain.</li>
<li><strong>Audit rights for your client and its supervisor.</strong> Your certification auditor is not the only one who can knock on your door.</li>
<li><strong>Incident assistance with deadlines in hours.</strong> Your client has to report to its supervisor within very short deadlines and needs your data to do so.</li>
<li><strong>An exit strategy.</strong> How you would return the data and help migrate the service if the contract ends.</li>
<li><strong>Control of the subcontracting chain.</strong> Since July 2025 there has been a specific technical standard, Commission Delegated Regulation (EU) 2025/532, for services supporting critical or important functions.</li>
<li><strong>Data for the register of information.</strong> LEI or EUID identifier, service according to the official taxonomy, countries and subcontractors.</li>
<li><strong>Participation in testing.</strong> If you support critical or important functions, your client may ask you to take part in its threat-led penetration testing (TLPT).</li>
</ol>

<blockquote>ISO 27001 shows that you manage your security. DORA also asks that your client can show it keeps you under control.</blockquote>

<h2>How to make the most of what you have</h2>
<ul>
<li>Map your ISO controls, or your SOC 2 criteria, against the typical questions in a DORA questionnaire. Where they match, answer by citing your evidence.</li>
<li>Check that the scope of your certification covers the service you sell to the bank. A certificate for another business line does not help.</li>
<li>Fill in only what is missing: contract annex, incident notification procedure, exit plan, subcontractor list and register data sheet.</li>
</ul>
<div class="callout"><span class="k">What not to do</span>
<p>Answer the whole questionnaire with “see ISO 27001 certificate”. Your client needs answers to its own questions, not to the certification auditor’s.</p></div>
""",
    },
    {
        "slug": "dora-two-years-suppliers", "es": "dora-dos-anos-proveedores",
        "title": "DORA turns two: what is now asked of suppliers",
        "card": "DORA turns two: what is now asked of suppliers",
        "desc": "On 17 January 2027, DORA completed two years of application. What has changed between financial entities and their technology suppliers, with dates and sources.",
        "category": "News", "big": "2 years", "date": "2027-01-19", "minutes": 5, "cta": "booking",
        "related": ["register-of-information-2027-timeline", "critical-ict-providers-dora-2027"],
        "sources": [DORA, CNMV_2025, DR_532, ESAS_INCIDENTS, ESAS_2027],
        "body": """
<p>DORA started to apply across the Union on 17 January 2025, so on 17 January it turned two. For technology suppliers that sell to banks, insurers or payment institutions, these have been the two years in which DORA moved from paper to their inbox.</p>

<h2>Two years in five dates</h2>
<ul>
<li><strong>17 January 2025:</strong> DORA applies to EU financial entities.</li>
<li><strong>April 2025:</strong> first registers of information; the CNMV asked for them with data as at 31 March.</li>
<li><strong>22 July 2025:</strong> the technical standard on subcontracting comes into force.</li>
<li><strong>3 June 2026:</strong> first European report on major incidents: 3,383 in 2025, 29% caused by failures attributable to providers.</li>
<li><strong>16 December 2026:</strong> the European authorities designate 19 critical ICT third-party providers for 2027.</li>
</ul>

<h2>What is now normal to ask a supplier</h2>
<ol>
<li><strong>A DORA annex</strong> in new contracts and renewals.</li>
<li><strong>Data for the register of information</strong> every year, with an LEI or EUID identifier.</li>
<li><strong>The subcontractor list</strong>, with locations and notice of changes.</li>
<li><strong>An incident notification procedure</strong> with deadlines in hours.</li>
<li><strong>Evidence:</strong> certifications, audit reports and continuity test results.</li>
<li><strong>An exit plan</strong> if the service supports critical or important functions.</li>
</ol>

<blockquote>Two years on, “DORA doesn’t apply to us” no longer ends a conversation. It starts one.</blockquote>

<h2>What 2027 brings</h2>
<p>More of the same, with higher expectations. The 2027 register will carry data as at 31 December 2026, supervisors now have a full year of reported incidents to compare, and oversight of critical providers continues. For a supplier, that means more specific questions and less patience with vague answers.</p>
<div class="callout"><span class="k">To start year three</span>
<ul>
<li>Check which contracts with financial entities you renew in 2027 and whether they include a DORA annex.</li>
<li>Update your register data sheet before February.</li>
<li>Check that your incident procedure meets your clients’ deadlines.</li>
</ul></div>
""",
    },
    {
        "slug": "dora-exit-strategy-supplier", "es": "estrategia-de-salida-dora-proveedor",
        "title": "DORA exit strategy: the clause hardly any supplier has ready",
        "card": "Exit strategy: the clause hardly anyone has ready",
        "desc": "If you support critical or important functions, your client needs to be able to leave you without disrupting its business. What DORA requires and the six parts of a good exit plan.",
        "category": "Contracts and Article 30", "big": "6 parts", "date": "2027-01-21", "minutes": 5, "cta": "checklist",
        "related": ["critical-or-important-function", "dora-audit-rights"],
        "sources": [DORA, DR_1773],
        "body": """
<p>No supplier likes talking about how a client will leave. But if your service supports a critical or important function of a financial entity, it is a question you will be asked sooner or later.</p>

<h2>What DORA requires</h2>
<p>DORA requires financial entities to have exit strategies for ICT services supporting critical or important functions (Article 28(8)), and exit plans that are documented and sufficiently tested. The contract must also set out that strategy, with a mandatory and adequate transition period during which the supplier keeps providing the service so the entity can migrate to another provider or bring it in-house (Article 30(3)).</p>
<p>The strategy is your client’s. But it cannot write it without you: it needs to know which data you will return, in what format, how quickly and what help you will give while it migrates.</p>

<h2>When it is triggered</h2>
<ul>
<li>When the contract ends, for any reason, including a breach.</li>
<li>When the quality of your service deteriorates significantly.</li>
<li>When you, as the supplier, fail: for example, if you close down or can no longer provide the service.</li>
</ul>

<blockquote>A good exit plan does not make it easier to leave you. It makes it easier to hire you.</blockquote>

<h2>The six parts of a good exit plan</h2>
<ol>
<li><strong>Inventory:</strong> which client data, configurations and integrations you hold.</li>
<li><strong>Format and delivery:</strong> in which formats you return the data and through which secure channel.</li>
<li><strong>Transition period:</strong> how long you keep providing the service and on what terms.</li>
<li><strong>Assistance:</strong> what help you give with the migration and how it is invoiced.</li>
<li><strong>Deletion:</strong> when and how you erase the data afterwards, with a certificate.</li>
<li><strong>Testing:</strong> how you have checked that the plan works, even if only with a test export.</li>
</ol>
<div class="callout"><span class="k">Watch out</span>
<p>“We will hand over your data in a standard format” is not a plan. Your client needs deadlines, formats and owners, because it has to be able to show that its exit is viable.</p></div>
""",
    },
    {
        "slug": "cyber-resilience-act-suppliers-to-banks", "es": "cyber-resilience-act-proveedores-banca",
        "title": "Cyber Resilience Act: if you sell software to banks, you now have to report vulnerabilities",
        "card": "Cyber Resilience Act: you now have to report vulnerabilities",
        "desc": "Since 11 September 2026, manufacturers of products with digital elements must report actively exploited vulnerabilities and severe incidents. If your product is in scope, your financial clients will ask.",
        "category": "News", "big": "24 h", "date": "2027-01-26", "minutes": 5, "cta": "booking",
        "related": ["dora-incident-reporting-deadlines-supplier", "dora-is-not-your-regulation"],
        "sources": [CRA, CRA_REPORTING, DORA],
        "body": """
<p>DORA is not the only European law that lands on a technology supplier’s desk. Since 11 September 2026, the reporting obligations of the Cyber Resilience Act (CRA), Regulation (EU) 2024/2847, have applied.</p>

<h2>Who it affects</h2>
<p>Manufacturers of products with digital elements placed on the EU market: software and hardware that connect directly or indirectly to a device or a network, including their remote data processing solutions. A mobile app, installable software, an agent or a component sold separately can all be in scope.</p>
<p>Pure software as a service is generally out of scope, unless it is the remote part without which a product with digital elements cannot work. If you sell SaaS and also an app or a component your client installs, assess each product separately.</p>

<h2>What has to be reported, and when</h2>
<p>Actively exploited vulnerabilities and severe incidents affecting the security of the product are reported through the single reporting platform, in three steps:</p>
<ol>
<li><strong>Early warning:</strong> within 24 hours.</li>
<li><strong>Notification:</strong> within 72 hours.</li>
<li><strong>Final report:</strong> for vulnerabilities, no later than 14 days after a corrective measure is available; for incidents, within one month of the notification.</li>
</ol>
<p>The rest of the CRA, such as the cybersecurity requirements for products, applies from 11 December 2027.</p>

<blockquote>For your financial client, an exploited vulnerability in your product may be an incident of its own. It will want to know as soon as you do.</blockquote>

<h2>What your financial clients will ask</h2>
<ul>
<li>Is your product within the scope of the CRA? Have you assessed it in writing?</li>
<li>Do you have a process to detect and report an exploited vulnerability within 24 hours?</li>
<li>Will you tell us at the same time as the authority?</li>
<li>Do you publish a vulnerability disclosure policy and a security contact?</li>
<li>Do you keep a list of the software components in your product?</li>
</ul>
<div class="callout"><span class="k">If your product is in scope</span>
<p>Join up the two clocks: the notice the CRA requires of you and the one your financial clients ask for because of DORA. A single incident procedure with two recipient lists is easier to follow than two separate procedures.</p></div>
""",
    },
    {
        "slug": "ai-in-your-product-ai-act-dora", "es": "ia-producto-banca-ai-act-dora",
        "title": "AI in your product for banks or insurers: what changes with the AI Act (and what does not)",
        "card": "AI in your product for banks: what changes with the AI Act",
        "desc": "The AI Omnibus pushed the obligations for high-risk systems, including creditworthiness assessment, back to 2 December 2027. What your financial client is already asking you about AI.",
        "category": "AI and DORA", "big": "2027", "date": "2027-01-28", "minutes": 6, "cta": "booking",
        "related": ["dora-subcontractors", "iso-27001-soc-2-vs-dora"],
        "sources": [AI_ACT, AI_OMNIBUS_WC, AI_OMNIBUS_OR, DORA],
        "body": """
<p>If your product uses artificial intelligence and you sell it to banks or insurers, this year you will be asked about it on two fronts: the AI Act and DORA.</p>

<h2>The AI Act: what counts as high-risk in financial services</h2>
<p>Regulation (EU) 2024/1689 on artificial intelligence classifies as high-risk, among others, systems that evaluate the creditworthiness of natural persons or establish their credit score (except those used to detect fraud), and systems used for risk assessment and pricing of life and health insurance for natural persons.</p>
<p>The obligations for those systems were due to apply on 2 August 2026. The so-called AI Omnibus, Regulation (EU) 2026/1744, published in July 2026, pushed them back to 2 December 2027.</p>
<p>The delay does not mean you can wait. If you develop the system, under the AI Act you are its provider, and you will need risk management, data governance, technical documentation, logging, human oversight and a conformity assessment. That cannot be put together in a quarter.</p>

<h2>DORA: AI is also an ICT service</h2>
<p>Even if your system is not high-risk, for your client it is still an ICT service subject to DORA. And if you use a third party’s model, that third party is part of your subcontracting chain.</p>

<h2>The questions that are already arriving</h2>
<ol>
<li><strong>Where do you use AI in the service you provide to us?</strong> Specific functions, not marketing.</li>
<li><strong>Which models do you use, and whose are they?</strong> Provider, version and where the data is processed.</li>
<li><strong>Is our data used for training?</strong> And if not, how you guarantee that in the contract.</li>
<li><strong>Who reviews the outputs?</strong> Human oversight and how errors are corrected.</li>
<li><strong>What happens if the model provider fails or changes its terms?</strong> Alternative and exit.</li>
<li><strong>Is your system high-risk under the AI Act?</strong> And if so, what your plan is until December 2027.</li>
</ol>

<blockquote>For your client, the model you use is one more subcontractor. Except that it changes every few months.</blockquote>

<div class="callout"><span class="k">To have ready</span>
<ul>
<li>An inventory of the functions in your product that use AI.</li>
<li>A sheet per model: provider, location, data use and contract.</li>
<li>Your written assessment of whether any system is high-risk.</li>
<li>An AI use policy you can share with your clients.</li>
</ul></div>
""",
    },
    {
        "slug": "cloud-outage-concentration-risk-dora", "es": "caida-nube-riesgo-concentracion-dora",
        "title": "A cloud zone goes down for eight hours: how to answer the concentration question",
        "card": "A cloud zone goes down for eight hours: the concentration question",
        "desc": "On 20 October 2026, a power failure in a Google Cloud zone in London affected UK banks for almost eight hours. Why your client will ask where your service runs.",
        "category": "Concentration risk", "big": "8 hours", "date": "2027-02-02", "minutes": 5, "cta": "booking",
        "related": ["critical-ict-providers-dora-2027", "dora-exit-strategy-supplier"],
        "sources": [GCP_TECHREPUBLIC, GCP_ITPRO, DORA, ESAS_2027],
        "body": """
<p>On 20 October 2026, a power failure in one of Google Cloud’s availability zones in London caused an outage lasting almost eight hours. According to the UK press, it affected the apps and services of several banks, as well as public services and companies in other sectors.</p>
<p>It was not the first case and it will not be the last. What matters for a supplier is the question that follows: if your service runs on that cloud, what happens to your financial client when that cloud fails?</p>

<h2>Why your client asks</h2>
<p>Before contracting ICT services that support critical or important functions, DORA requires financial entities to assess concentration risk (Article 29): contracting a provider that is not easily substitutable, or having several contracts with the same provider or with closely connected providers.</p>
<p>Google Cloud is also among the 19 critical ICT third-party providers the European authorities designated for 2027. For your client, the cloud you run on is a subcontractor in your chain and often a direct provider of its own as well.</p>

<blockquote>Your cloud provider being critical does not spare you the question. It makes it more likely.</blockquote>

<h2>The four answers worth having</h2>
<ol>
<li><strong>Where you run:</strong> provider, regions and zones, and where the backups are.</li>
<li><strong>What happens if a zone goes down:</strong> whether your service is spread across several, and what you have tested.</li>
<li><strong>What happens if a whole region goes down:</strong> a realistic recovery time and maximum data loss, with the result of the latest test.</li>
<li><strong>What depends on third parties:</strong> email, authentication, payments or monitoring that also run on the same cloud.</li>
</ol>
<div class="callout"><span class="k">What not to answer</span>
<p>“Our cloud provider guarantees 99.99% availability.” Your client is not asking about your provider’s service level agreement, but about yours, and about what you will do when that agreement is not met.</p></div>
<p>A clear answer, backed by real test data, turns an awkward question into a selling point.</p>
""",
    },
]

# ---------------------------------------------------------------- legal
HOLDER = """<p>Owner: Josep Roura Fernández (trading name: Roura Consulting)<br>Tax ID (NIF): 41667443E<br>Address: Madrid and Barcelona (Spain)<br>Email: <a href="mailto:hola@rouraconsulting.es">hola@rouraconsulting.es</a></p>"""
PREVAILS = """<p class="note">This English version is provided for convenience. If it differs from the Spanish version, the Spanish version prevails.</p>"""

LEGAL = [
    ("/en/legal-notice/", "/aviso-legal.html", "Legal notice", "Identification of the owner of rouraconsulting.es and terms of use.", PREVAILS + f"""
<h2>1. Identification</h2><p>In accordance with Article 10 of Spanish Law 34/2002 on information society services and electronic commerce (LSSI-CE), the details of the owner of this website are as follows:</p>{HOLDER}
<h2>2. Purpose</h2><p>This website provides information about the ICT third-party risk consulting services that Roura Consulting offers to technology suppliers working with financial entities. Using the site means accepting this legal notice.</p>
<h2>3. Nature of the information</h2><p>The content of this site, including the blog, is general and for information only. It is not legal advice and does not certify that any third party complies with any regulation. References to regulations are based on public sources and may become out of date.</p>
<h2>4. Intellectual and industrial property</h2><p>The texts, logo, design and downloadable materials on this site belong to its owner or are used under licence. You may view and download them for internal use; you may not reproduce, distribute or adapt them for commercial purposes without written permission.</p>
<h2>5. Liability</h2><p>The owner is not liable for any damage arising from the use of the information on this site or for the content of third-party sites linked from it.</p>
<h2>6. Governing law</h2><p>This notice is governed by Spanish law. Any dispute will be submitted to the courts that have jurisdiction under the applicable rules.</p>"""),
    ("/en/privacy/", "/privacidad.html", "Privacy policy", "How Roura Consulting processes the personal data of people who get in touch through rouraconsulting.es.", PREVAILS + f"""
<h2>1. Data controller</h2>{HOLDER}
<h2>2. What data we process and why</h2><ul>
<li><b>Contact form and call bookings:</b> name, email, company, role, company type, what you need, deadline and the content of your message, to reply to you and prepare the call. Legal basis: your request and our legitimate interest in answering it (Art. 6(1)(b) and 6(1)(f) GDPR).</li>
<li><b>Email updates:</b> your email, to send you at most one email a week about DORA for suppliers. We also keep the date and wording of your consent, the language and the page or campaign you signed up from, so that we can prove it and know which content is useful. Legal basis: your consent (Art. 6(1)(a) GDPR and Art. 21 LSSI-CE), which you can withdraw at any time by replying to any email or writing to hola@rouraconsulting.es.</li>
<li><b>Clients:</b> business contact details of the people involved in an engagement, to provide the service and invoice. Legal basis: performance of the contract and legal obligations (Art. 6(1)(b) and 6(1)(c) GDPR).</li>
<li><b>Client portal:</b> name, email, role, answers, documents and messages shared in an engagement, the contact person at their financial clients if they provide one, and a log of access, deliveries, downloads and approvals, to provide the service and protect the information. Access is by invitation only. Legal basis: performance of the contract and legitimate interest in security (Art. 6(1)(b) and 6(1)(f) GDPR).</li>
<li><b>Business contacts:</b> public professional profile data (name, role, company) for communications about our services, where the law allows it and with the option to object in every communication. Legal basis: legitimate interest (Art. 6(1)(f) GDPR).</li>
<li><b>Web analytics:</b> only if you accept cookies, aggregated browsing data through Google Analytics to learn which pages are useful. Legal basis: your consent (Art. 6(1)(a) GDPR and Art. 22(2) LSSI-CE). More detail in the <a href="/en/cookies/">cookie policy</a>.</li></ul>
<h2>3. Retention</h2><p>Contact data is kept for as long as the relationship lasts and, after that, for the legal limitation periods. Data for the updates, until you unsubscribe. Billing data, for the periods set by tax and commercial law. Portal data, until the engagement is closed; it is then deleted and we provide a certificate.</p>
<h2>4. Recipients and processors</h2><p>We do not share your data with third parties unless required by law. We use providers that process data on our behalf under a data processing agreement:</p><ul>
<li><b>Google (Google Workspace):</b> email, calendar and document storage.</li>
<li><b>Zapier:</b> receives the website forms and saves them in our tracking tool.</li>
<li><b>Notion:</b> record of contacts, meetings and engagements.</li>
<li><b>Cal.com:</b> call bookings.</li>
<li><b>Google Analytics (Google Ireland Limited):</b> web analytics, only with your consent.</li>
<li><b>GitHub:</b> hosting of this website.</li>
<li><b>Supabase:</b> database, access and files of the client portal, and weekly email sign-ups, hosted in the European Union (Paris).</li>
<li>An accounting firm, once engaged, for bookkeeping and invoicing.</li></ul>
<p>Some of these providers may process data outside the European Economic Area, in particular in the United States. In that case, the transfer relies on an adequacy decision of the European Commission (such as the EU-US Data Privacy Framework) or on standard contractual clauses.</p>
<h2>5. Your rights</h2><p>You can exercise your rights of access, rectification, erasure, objection, restriction of processing and portability, and withdraw your consent, by writing to <a href="mailto:hola@rouraconsulting.es">hola@rouraconsulting.es</a>. If you believe we have not handled your request properly, you can complain to the Spanish Data Protection Agency (<a href="https://www.aepd.es">www.aepd.es</a>).</p>
<h2>6. Security</h2><p>We apply appropriate technical and organisational measures: encryption, two-factor authentication and restricted access. Client information is preferably handled in the clients’ own workspaces.</p>"""),
    ("/en/cookies/", "/cookies.html", "Cookie policy", "Which cookies rouraconsulting.es uses and how to accept them, reject them or change your mind.", PREVAILS + """
<h2>Which cookies does this site use?</h2><p>This site only uses Google Analytics cookies, and <b>only if you accept them</b> in the notice shown on your first visit. If you reject them or do not answer, none are set. We do not use advertising or social media cookies.</p>
<div class="table-wrap"><table><thead><tr><th>Cookie</th><th>Provider</th><th>Purpose</th><th>Duration</th></tr></thead><tbody>
<tr><td class="n">_ga</td><td>Google Analytics</td><td>Tells visitors apart anonymously to count visits.</td><td>2 years</td></tr>
<tr><td class="n">_ga_7KHDB3LSTW</td><td>Google Analytics</td><td>Keeps the state of the analytics session.</td><td>2 years</td></tr>
</tbody></table></div>
<p style="margin-top:1em">In addition, the site stores your cookie choice in your browser for 12 months (local storage, not a cookie), so that it does not ask you again. This is needed for the notice to work and is used for nothing else. The client portal keeps your session in the browser tab itself, only to keep you signed in; it disappears when you close the tab. There is no analytics in the portal.</p>
<h2>How do I change my mind?</h2><p>Press <button class="linkbtn" type="button" data-cookie-settings>Cookie settings</button> (also at the foot of every page) and choose again. If you reject cookies after accepting them, we delete this site’s Google Analytics cookies. You can also delete or block them in your browser settings.</p>
<h2>More information</h2><p>Google Analytics is provided by Google Ireland Limited. You can read how Google processes data at <a href="https://policies.google.com/technologies/partner-sites" rel="noopener">policies.google.com</a>. For everything else, see our <a href="/en/privacy/">privacy policy</a>.</p>"""),
]

PHOTO_CREDITS = [
    ("Meeting table seen from above", "Guven Gunes", "https://unsplash.com/photos/SegQp-OChsg"),
    ("Desk with laptops", "Marvin Meyer", "https://unsplash.com/photos/SYTO3xs06fU"),
    ("Reviewing a document", "Jakub Żerdzicki", "https://unsplash.com/photos/QI6NLgN5XnM"),
    ("Metrópolis building, Madrid", "Numan Torres", "https://unsplash.com/photos/aMWePU__xQo"),
    ("Eixample building, Barcelona", "Grafi Jeremiah", "https://unsplash.com/photos/tv-W5Y8QaF8"),
    ("Team working with laptops", "Annie Spratt", "https://unsplash.com/photos/dWYU3i-mqEo"),
    ("Network patch panel", "Jordan Harrison", "https://unsplash.com/photos/40XgDxBfYXM"),
    ("Signing a document", "Cytonn Photography", "https://unsplash.com/photos/GJao3ZTX9gU"),
    ("Person taking notes", "Owen Michael Grech", "https://unsplash.com/photos/iFLzEx6RNmI"),
]
