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
<li><b>Email updates:</b> name and email, to send you at most one email a month with DORA updates for suppliers. Legal basis: your consent (Art. 6(1)(a) GDPR and Art. 21 LSSI-CE), which you can withdraw at any time by replying to any email or writing to hola@rouraconsulting.es.</li>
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
<li><b>Supabase:</b> database, access and files of the client portal, hosted in the European Union (Paris).</li>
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
