"""Generate ATS-friendly tailored resumes and cover letters as PDFs.

Single column, standard headings, no tables/columns/graphics/icons/emojis,
no headers or footers. All content is drawn from Sagar Jha's existing resume
documents in this repository -- nothing is invented.
"""

import os

from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import LETTER
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    HRFlowable,
    KeepTogether,
    ListFlowable,
    ListItem,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
)

OUT = os.path.dirname(os.path.abspath(__file__))

NAME = "SAGAR JHA"
CONTACT = (
    "Mumbai, India | +91 88503 38145 | sagar.jharavi@gmail.com | "
    "linkedin.com/in/saagar-jha-b26840163 | github.com/sagarjha1846"
)

# ---------------------------------------------------------------- styles ----

name_style = ParagraphStyle(
    "name", fontName="Helvetica-Bold", fontSize=16, leading=19,
    spaceAfter=2, alignment=TA_LEFT,
)
tagline_style = ParagraphStyle(
    "tagline", fontName="Helvetica", fontSize=10, leading=13, spaceAfter=2,
)
contact_style = ParagraphStyle(
    "contact", fontName="Helvetica", fontSize=8.6, leading=11, spaceAfter=6,
)
section_style = ParagraphStyle(
    "section", fontName="Helvetica-Bold", fontSize=10.5, leading=13,
    spaceBefore=8, spaceAfter=2,
)
body_style = ParagraphStyle(
    "body", fontName="Helvetica", fontSize=9.2, leading=11.8,
    alignment=TA_JUSTIFY, spaceAfter=2,
)
role_style = ParagraphStyle(
    "role", fontName="Helvetica-Bold", fontSize=9.6, leading=12, spaceBefore=5,
)
meta_style = ParagraphStyle(
    "meta", fontName="Helvetica-Oblique", fontSize=8.8, leading=11, spaceAfter=2,
)
bullet_style = ParagraphStyle(
    "bullet", fontName="Helvetica", fontSize=9.2, leading=11.6, spaceAfter=1.5,
)
letter_style = ParagraphStyle(
    "letter", fontName="Helvetica", fontSize=10.2, leading=14.5,
    alignment=TA_JUSTIFY, spaceAfter=8,
)
letter_head = ParagraphStyle(
    "lhead", fontName="Helvetica-Bold", fontSize=14, leading=17, spaceAfter=2,
)


def rule():
    return HRFlowable(width="100%", thickness=0.6, color="#000000",
                      spaceBefore=1, spaceAfter=4)


def bullets(items):
    return ListFlowable(
        [ListItem(Paragraph(t, bullet_style), leftIndent=12, value="bulletchar")
         for t in items],
        bulletType="bullet", bulletFontSize=7, start="bulletchar",
        leftIndent=12, bulletOffsetY=1,
    )


def build_resume(path, tagline, summary, skills, experience, projects, education):
    doc = SimpleDocTemplate(
        path, pagesize=LETTER,
        leftMargin=0.6 * inch, rightMargin=0.6 * inch,
        topMargin=0.5 * inch, bottomMargin=0.5 * inch,
        title="Sagar Jha - Resume", author="Sagar Jha",
    )
    s = [Paragraph(NAME, name_style), Paragraph(tagline, tagline_style),
         Paragraph(CONTACT, contact_style)]

    s += [Paragraph("PROFESSIONAL SUMMARY", section_style), rule(),
          Paragraph(summary, body_style)]

    s += [Paragraph("TECHNICAL SKILLS", section_style), rule()]
    for label, vals in skills:
        s.append(Paragraph("<b>%s:</b> %s" % (label, vals), body_style))

    s += [Paragraph("PROFESSIONAL EXPERIENCE", section_style), rule()]
    for job in experience:
        head = [Paragraph("%s | %s" % (job["title"], job["company"]), role_style),
                Paragraph("%s | %s" % (job["dates"], job["location"]), meta_style)]
        # Keep the role header with at least its first bullet across page breaks.
        s.append(KeepTogether(head + [bullets(job["bullets"][:1])]))
        if len(job["bullets"]) > 1:
            s.append(bullets(job["bullets"][1:]))

    if projects:
        s += [Paragraph("PROJECTS", section_style), rule()]
        for p in projects:
            head = [Paragraph(p["title"], role_style)]
            if p.get("meta"):
                head.append(Paragraph(p["meta"], meta_style))
            s.append(KeepTogether(head + [bullets(p["bullets"])]))

    s += [Paragraph("EDUCATION", section_style), rule(),
          Paragraph(education, body_style)]

    doc.build(s)
    print("wrote", os.path.basename(path))


def build_letter(path, heading, paragraphs):
    doc = SimpleDocTemplate(
        path, pagesize=LETTER,
        leftMargin=0.9 * inch, rightMargin=0.9 * inch,
        topMargin=0.8 * inch, bottomMargin=0.8 * inch,
        title="Sagar Jha - Cover Letter", author="Sagar Jha",
    )
    s = [Paragraph(NAME, letter_head), Paragraph(CONTACT, contact_style),
         Spacer(1, 10), Paragraph(heading, body_style), Spacer(1, 10)]
    for p in paragraphs:
        s.append(Paragraph(p, letter_style))
    s.append(Spacer(1, 6))
    s.append(Paragraph("Sincerely,<br/>Sagar Jha", letter_style))
    doc.build(s)
    wc = sum(len(p.split()) for p in paragraphs)
    print("wrote", os.path.basename(path), "- body words:", wc)


# ------------------------------------------------------- shared experience --
# Employer names, titles and dates are identical everywhere; only the bullet
# selection, ordering and emphasis change per target role.

SUCH = dict(title="Full-Stack Engineer (Backend & Platform)", company="SUCH AI",
            dates="November 2025 - Present", location="Mumbai, India")
SPFPL = dict(title="Senior Software Developer",
             company="Shapoorji Pallonji Finance (SPFPL)",
             dates="July 2022 - November 2025", location="Mumbai, India")
PANGEA = dict(title="Software Developer", company="Pangea Tech",
              dates="2022", location="Bangalore, India")
AVOTRIX = dict(title="Software Engineer",
               company="Avotrix Technology (Sony Pictures Networks)",
               dates="2020 - 2022", location="Mumbai, India")
TECHERA = dict(title="Software Engineer",
               company="Techera IT Consultancy (L&amp;T Technology Services)",
               dates="2019 - 2020", location="Mumbai, India")


def job(base, bullets_):
    d = dict(base)
    d["bullets"] = bullets_
    return d


EDU = ("Bachelor of Engineering, Electronics - Vivekanand Education Society's "
       "Institute of Technology (VESIT), University of Mumbai, 2019")


# ============================================================== 1. JUSTHR ===
build_resume(
    os.path.join(OUT, "Sagar_Jha_Resume_JustHr_AI_Solutions_Engineer.pdf"),
    tagline="AI Solutions Engineer | LLM Agents - RAG - Node.js - TypeScript - PostgreSQL",
    summary=(
        "Full-stack engineer with 6 years building production web applications and backend "
        "services, now focused on shipping AI-native software. Designed and shipped v1 of an "
        "LLM agent to pre-production - orchestration, tool and workflow execution, and prompt "
        "and context management - and wrote the PRDs behind it, applying it to enterprise "
        "automation. Works across multi-model providers (OpenAI, Claude, Grok), RAG and "
        "embeddings, and prompt engineering, and backs those solutions with the Node.js, "
        "TypeScript and PostgreSQL services, authentication and integrations they run on. "
        "Comfortable owning a solution end to end, from problem framing and data model through "
        "API, agent behaviour and user-facing interface."
    ),
    skills=[
        ("AI &amp; LLM", "LLM integration, agentic workflows (orchestration, tool use, memory), "
                         "prompt engineering, RAG and embeddings, multi-model providers "
                         "(OpenAI, Claude, Grok), AI-assisted development"),
        ("Languages", "TypeScript, JavaScript, Python, SQL"),
        ("Backend", "Node.js, Express, NestJS, REST APIs, microservices, event-driven "
                    "architecture, backend architecture patterns"),
        ("Data", "PostgreSQL, Redis, MongoDB, Sequelize, schema and data modeling, query "
                 "optimization, indexing, migrations"),
        ("Frontend", "React, Next.js, Vite, Module Federation (microfrontends), Material UI, "
                     "Ant Design, Tailwind CSS"),
        ("Cloud &amp; Messaging", "AWS (Lambda, S3, Amplify, Cognito), RabbitMQ, Socket.IO, "
                                  "Firebase Cloud Messaging"),
        ("Practices", "System design, distributed systems, product requirement documents, "
                      "Git and code review, CI/CD, testing, production monitoring and "
                      "incident response"),
    ],
    experience=[
        job(SUCH, [
            "Designed and shipped v1 of an LLM agent to pre-production, covering orchestration, "
            "tool and workflow execution, and prompt and context management, and wrote the PRDs "
            "that defined its scope and behaviour.",
            "Brought an AI-native approach to enterprise automation, translating business "
            "workflows into agent capabilities backed by existing platform services rather than "
            "one-off scripts.",
            "Generalized the RBAC, approval and notification platform originally built for one "
            "product into domain-agnostic services now running across 15+ production products "
            "(15 web apps and 2 mobile apps), giving AI features a reusable permissions and "
            "workflow substrate.",
            "Designed a 15+ table PostgreSQL schema for a legal document-lifecycle microservice "
            "with a JSONB-based state-machine trigger, an outbox pattern for reliable "
            "cross-service events, and deferred foreign keys for circular references.",
            "Built a transaction-safe distributed audit trail with audit mirroring, event queues "
            "and idempotency, and owned services through production monitoring and incident "
            "response.",
            "Replaced vendor-locked Cognito authentication with a custom authentication and "
            "authorization layer using Argon2 hashing, asymmetric public/private-key JWTs and "
            "device fingerprinting; rolled SSO out to 5+ products and addressed VAPT findings.",
        ]),
        job(SPFPL, [
            "Built the company's RBAC, multi-stage approval engine and event-driven notification "
            "system from scratch on Node.js and PostgreSQL, with permission-driven dynamic UI "
            "rendering, forming the foundation later reused across the product ecosystem.",
            "Owned full-stack features end to end - React frontends through Node.js APIs and "
            "PostgreSQL data models - and built customer-facing products as React microfrontends "
            "with Module Federation.",
            "Delivered the authentication platform on AWS Cognito (MFA, SSO, concurrent-login "
            "detection, session management) and cut billed Lambda duration by resolving a "
            "custom-message Lambda race condition through clientMetadata instead of an external "
            "API call.",
            "Integrated the RBAC and approval engine into a separate team's struggling project "
            "end to end and had it live in 2 weeks under stricter auth policies.",
        ]),
        job(PANGEA, [
            "Built full-stack features for the TuringXai data platform covering data processing, "
            "analysis and visualization, turning designs and wireframes into production React "
            "code.",
        ]),
        job(AVOTRIX, [
            "Developed and supported web and mobile features on a PLC-based platform and resolved "
            "UI, process-flow and reporting defects across Android, iOS and web.",
        ]),
        job(TECHERA, [
            "Tested mobile telecom features across LTE, GSM, VoWiFi, VoLTE and 3G/4G and "
            "supported the Zebra Hawkeye Qualcomm baseline-upgrade project.",
        ]),
    ],
    projects=[
        dict(title="Invoice Management and Approval Workflow System",
             meta="PostgreSQL, Node.js | 10/2022 - 04/2023",
             bullets=[
                 "Architected a multi-tenant workflow system with role-based access control and "
                 "a PostgreSQL schema carrying auditing and approval hierarchies.",
                 "Integrated third-party APIs for automated invoice reconciliation and status "
                 "updates.",
             ]),
        dict(title="Distributed Event-Driven Notification System",
             meta="RabbitMQ, Node.js | 05/2023 - 09/2023",
             bullets=[
                 "Built a real-time notification service for web and mobile that cut duplicate "
                 "notifications by 40% through idempotent message handling, with consumer retry "
                 "strategies, dead-letter queues and priority-based routing.",
             ]),
    ],
    education=EDU,
)

build_letter(
    os.path.join(OUT, "Sagar_Jha_CoverLetter_JustHr_AI_Solutions_Engineer.pdf"),
    heading="<b>Application: AI Solutions Engineer - JustHr (Mumbai Metropolitan Region)</b>"
            "<br/>Dear Hiring Team,",
    paragraphs=[
        "I am applying for the AI Solutions Engineer role in Mumbai. I am a full-stack engineer "
        "with six years of production experience who has moved from building enterprise platforms "
        "to building AI on top of them, which is the combination this role appears to need.",

        "At SUCH AI I designed and shipped v1 of an LLM agent to pre-production - orchestration, "
        "tool and workflow execution, and prompt and context management - and wrote the PRDs "
        "behind it. That work was aimed squarely at enterprise automation: taking real business "
        "workflows and making an agent able to execute them against existing services. I work "
        "across multiple model providers including OpenAI and Claude, and use RAG, embeddings and "
        "prompt engineering as everyday tools rather than experiments.",

        "The engineering underneath matters just as much. I generalized an RBAC, approval and "
        "notification platform into domain-agnostic services now running across 15+ production "
        "products, replaced a vendor-locked Cognito setup with a custom authentication layer "
        "using Argon2 and asymmetric JWTs, and designed the PostgreSQL schemas and event flows "
        "those services depend on. AI solutions in an HR context touch sensitive data, and I have "
        "built the permissions, auditing and security layers that make that safe.",

        "I am based in Mumbai and would welcome the chance to discuss the role.",
    ],
)


# ============================================================== 2. ZAFIFY ===
build_resume(
    os.path.join(OUT, "Sagar_Jha_Resume_Zafify_Full_Stack_Engineer.pdf"),
    tagline="Full Stack Engineer | React &amp; Next.js - Node.js - PostgreSQL - AWS - Auth, SSO &amp; RBAC",
    summary=(
        "Full-stack engineer with 6 years shipping production web applications end to end on "
        "React, Next.js, Node.js and PostgreSQL. Built authentication, RBAC, approval and "
        "event-driven systems from scratch that now run across 15+ live products, including a "
        "custom auth layer with asymmetric-key JWTs, Argon2 hashing, OAuth/SSO and MFA that "
        "replaced a vendor-locked Cognito implementation. Comfortable across the whole stack - "
        "REST API design and PostgreSQL data modeling through React and Next.js interfaces and "
        "microfrontend delivery - with Redis caching, AWS services and AI-assisted development "
        "in daily use."
    ),
    skills=[
        ("Frontend", "React, Next.js, Vite, Module Federation (microfrontends), Material UI, "
                     "Ant Design, Tailwind CSS, HTML5, CSS3"),
        ("Backend", "Node.js, Express, NestJS, RESTful APIs, microservices, event-driven "
                    "architecture, backend architecture patterns"),
        ("Auth &amp; Security", "Custom JWT (asymmetric keys), OAuth, SSO, MFA, RBAC, Argon2, "
                                "session management, device fingerprinting, VAPT remediation"),
        ("Databases &amp; Caching", "PostgreSQL, Redis, MongoDB, Sequelize, schema and data "
                                    "modeling, query optimization, indexing, migrations"),
        ("Cloud &amp; Messaging", "AWS (Lambda, S3, Amplify, Cognito), RabbitMQ, Socket.IO, "
                                  "Firebase Cloud Messaging"),
        ("Languages", "TypeScript, JavaScript, Python, SQL"),
        ("Practices", "System design, distributed systems, SOLID, OOP, Git and code review, "
                      "CI/CD, testing, AI-assisted development, production monitoring and "
                      "incident response"),
    ],
    experience=[
        job(SUCH, [
            "Replaced vendor-locked Cognito authentication with a custom authentication and "
            "authorization layer using Argon2 hashing, asymmetric public/private-key JWTs and "
            "device fingerprinting; rolled SSO out to 5+ products and closed findings from VAPT "
            "security testing.",
            "Generalized the RBAC, approval and notification platform into domain-agnostic "
            "services now running across 15+ production products (15 web apps and 2 mobile apps), "
            "so teams ship features without rebuilding auth or workflows.",
            "Designed a 15+ table PostgreSQL schema for a legal document-lifecycle microservice "
            "with a JSONB-based state-machine trigger, an outbox pattern for reliable "
            "cross-service events, and deferred foreign keys for circular references.",
            "Built a transaction-safe distributed audit trail with audit mirroring, event queues "
            "and idempotency, and owned services through production monitoring and incident "
            "response.",
            "Designed and shipped v1 of an LLM agent to pre-production - orchestration, tool and "
            "workflow execution, and prompt and context management - and wrote the PRDs behind "
            "it.",
        ]),
        job(SPFPL, [
            "Owned full-stack features end to end - React frontends through Node.js REST APIs and "
            "PostgreSQL data models - and built customer-facing products as React microfrontends "
            "with Module Federation.",
            "Built the company's RBAC, multi-stage approval engine and event-driven notification "
            "system from scratch on Node.js and PostgreSQL, with permission-driven dynamic UI "
            "rendering that became the foundation of the wider product ecosystem.",
            "Delivered the authentication platform on AWS Cognito with MFA, SSO, concurrent-login "
            "detection and session management, and cut billed Lambda duration by fixing a "
            "custom-message Lambda race condition through clientMetadata rather than an external "
            "API call.",
            "Migrated 3 products off deprecated Create React App to Vite - roughly 4,000+ files "
            "each plus a shared UI component library - with no feature regressions.",
            "Integrated the RBAC and approval engine into a separate team's struggling project "
            "end to end and had it live in 2 weeks, letting them ship faster under stricter auth "
            "policies.",
        ]),
        job(PANGEA, [
            "Built full-stack features for the TuringXai data platform covering data processing, "
            "analysis and visualization, and created reusable components and frontend libraries "
            "from designs and wireframes.",
        ]),
        job(AVOTRIX, [
            "Developed and supported web and mobile features on a PLC-based platform and resolved "
            "UI, process-flow and reporting defects across Android, iOS and web.",
        ]),
        job(TECHERA, [
            "Tested mobile telecom features across LTE, GSM, VoWiFi, VoLTE and 3G/4G and "
            "supported the Zebra Hawkeye Qualcomm baseline-upgrade project.",
        ]),
    ],
    projects=[
        dict(title="OTP-based Multi-Factor Authentication Service",
             meta="Node.js, Redis | 07/2022 - 10/2022",
             bullets=[
                 "Built a secure MFA service with session management, device fingerprinting and "
                 "concurrent login detection.",
                 "Designed token-based authentication with Redis caching for low-latency "
                 "validation, and hardened the flow with retry logic and circuit breakers.",
             ]),
        dict(title="Invoice Management and Approval Workflow System",
             meta="PostgreSQL, Node.js | 10/2022 - 04/2023",
             bullets=[
                 "Architected a multi-tenant workflow system with RBAC and a PostgreSQL schema "
                 "carrying auditing and approval hierarchies, integrated with third-party APIs "
                 "for invoice reconciliation.",
             ]),
    ],
    education=EDU,
)

build_letter(
    os.path.join(OUT, "Sagar_Jha_CoverLetter_Zafify_Full_Stack_Engineer.pdf"),
    heading="<b>Application: Full Stack Engineer - Zafify (Mumbai)</b><br/>Dear Hiring Team,",
    paragraphs=[
        "I am writing to apply for the Full Stack Engineer position in Mumbai. I have six years "
        "of experience building production web applications end to end, and the stack in this "
        "posting overlaps closely with what I work in daily: React and Next.js on the front end, "
        "Node.js and REST APIs on the back, PostgreSQL and Redis underneath, and AWS around it.",

        "Authentication and access control are where I have gone deepest. At SUCH AI I replaced a "
        "vendor-locked Cognito setup with a custom authentication and authorization layer built "
        "on Argon2 hashing, asymmetric public/private-key JWTs and device fingerprinting, rolled "
        "SSO out to five or more products, and closed findings from VAPT security testing. The "
        "RBAC, approval and notification platform I built from scratch at Shapoorji Pallonji "
        "Finance was generalized into domain-agnostic services that now run across 15+ production "
        "products.",

        "On the frontend side I have built customer-facing products as React microfrontends using "
        "Module Federation and migrated three products off Create React App to Vite - around "
        "4,000 files each plus a shared component library - without feature regressions. I also "
        "use AI coding tools as part of my normal workflow.",

        "I would be glad to talk through where my experience fits the team's roadmap.",
    ],
)


# ================================================================ 3. IDFY ===
build_resume(
    os.path.join(OUT, "Sagar_Jha_Resume_IDfy_Senior_Software_Engineer.pdf"),
    tagline="Senior Software Engineer | Microservices - API &amp; Data Modeling - Node.js - PostgreSQL - Identity &amp; Security",
    summary=(
        "Senior full-stack engineer with 6 years designing and running production services in "
        "Mumbai, with a focus on backend architecture, API contracts and data modeling. Designs "
        "microservices and PostgreSQL schemas for correctness under concurrency - state-machine "
        "triggers, outbox patterns, idempotent event handling and transaction-safe audit trails - "
        "and owns them through code review, testing, production monitoring and incident response. "
        "Deep hands-on background in identity and security: custom JWT and Argon2 authentication, "
        "MFA, SSO, RBAC, device fingerprinting and VAPT remediation, built for regulated financial "
        "and enterprise products. Works full-stack across Node.js, TypeScript, Python and React."
    ),
    skills=[
        ("Backend &amp; Architecture", "Node.js, Express, NestJS, REST API design and data "
                                       "contracts, microservices, event-driven architecture, "
                                       "distributed systems, system design, SOLID, OOP"),
        ("Languages", "JavaScript, TypeScript, Python, SQL"),
        ("Databases", "PostgreSQL, Redis, MongoDB, Sequelize, schema and data modeling, query "
                      "optimization, indexing, migrations"),
        ("Identity &amp; Security", "Custom JWT (asymmetric keys), Argon2, OAuth, SSO, MFA, RBAC, "
                                    "session management, device fingerprinting, VAPT remediation"),
        ("Cloud &amp; Messaging", "AWS (Lambda, S3, Amplify, Cognito), RabbitMQ, Socket.IO, "
                                  "Firebase Cloud Messaging"),
        ("Frontend", "React, Next.js, Vite, Module Federation (microfrontends), Material UI, "
                     "Ant Design, Tailwind CSS"),
        ("Quality &amp; Delivery", "Git and code review, CI/CD, testing, production monitoring, "
                                   "incident response and root cause analysis, Agile delivery"),
        ("AI", "LLM integration, agentic workflows, prompt engineering, RAG and embeddings, "
               "AI-assisted development"),
    ],
    experience=[
        job(SUCH, [
            "Designed a 15+ table PostgreSQL schema for a legal document-lifecycle microservice, "
            "using a JSONB-based state-machine trigger, an outbox pattern for reliable "
            "cross-service events and deferred foreign keys for circular references.",
            "Built a transaction-safe distributed audit trail with audit mirroring, event queues "
            "and idempotency, so concurrent writes across services stayed consistent and traceable.",
            "Owned services through production monitoring, incident response and root cause "
            "analysis of issues reported from live products.",
            "Replaced vendor-locked Cognito authentication with a custom authentication and "
            "authorization layer using Argon2 hashing, asymmetric public/private-key JWTs and "
            "device fingerprinting; rolled SSO out to 5+ products and remediated VAPT findings.",
            "Generalized the RBAC, approval and notification platform into domain-agnostic "
            "microservices now running across 15+ production products (15 web apps and 2 mobile "
            "apps), defining the API contracts other teams build against.",
            "Designed and shipped v1 of an LLM agent to pre-production covering orchestration, "
            "tool and workflow execution, and prompt and context management, and wrote the PRDs "
            "behind it.",
        ]),
        job(SPFPL, [
            "Built the company's RBAC, multi-stage approval engine and event-driven notification "
            "system from scratch on Node.js and PostgreSQL for supply chain finance products, with "
            "permission-driven dynamic UI rendering.",
            "Delivered the authentication platform on AWS Cognito with MFA, SSO, concurrent-login "
            "detection and session management for financial applications handling regulated "
            "customer data.",
            "Diagnosed and fixed a Cognito custom-message Lambda race condition by dropping an "
            "external API call and resolving user identity through clientMetadata, cutting billed "
            "Lambda duration.",
            "Owned full-stack features end to end - React frontends through Node.js APIs and "
            "PostgreSQL data models - and built customer-facing products as React microfrontends "
            "with Module Federation.",
            "Integrated the RBAC and approval engine into a separate team's struggling project "
            "end to end and had it live in 2 weeks under stricter auth policies.",
        ]),
        job(PANGEA, [
            "Built full-stack features for the TuringXai data platform covering data processing, "
            "analysis and visualization, and reviewed application requirements and interface "
            "designs before delivery.",
        ]),
        job(AVOTRIX, [
            "Supported QA and web application development on a PLC-based platform, executing "
            "end-to-end tests and resolving defects across Android, iOS and web.",
        ]),
        job(TECHERA, [
            "Verified mobile telecom features across LTE, GSM, VoWiFi, VoLTE and 3G/4G, formulated "
            "test cases and worked with developers on fixes for the Zebra Hawkeye Qualcomm "
            "baseline-upgrade project.",
        ]),
    ],
    projects=[
        dict(title="OTP-based Multi-Factor Authentication Service",
             meta="Node.js, Redis | 07/2022 - 10/2022",
             bullets=[
                 "Built a secure MFA service with session management, device fingerprinting and "
                 "concurrent login detection, using token-based authentication with Redis caching "
                 "for low-latency validation and circuit breakers for resilience.",
             ]),
        dict(title="Distributed Event-Driven Notification System",
             meta="RabbitMQ, Node.js | 05/2023 - 09/2023",
             bullets=[
                 "Cut duplicate notifications by 40% through idempotent message handling, with "
                 "consumer retry strategies, dead-letter queues and priority-based routing.",
             ]),
    ],
    education=EDU,
)

build_letter(
    os.path.join(OUT, "Sagar_Jha_CoverLetter_IDfy_Senior_Software_Engineer.pdf"),
    heading="<b>Application: Senior Software Engineer - IDfy (Mumbai)</b><br/>Dear Hiring Team,",
    paragraphs=[
        "I would like to apply for the Senior Software Engineer role in Mumbai. I have six years "
        "of experience building backend services and full-stack products, and IDfy's work on "
        "identity verification and fraud sits close to what I have spent most of my career on.",

        "At SUCH AI I replaced a vendor-locked Cognito setup with a custom authentication and "
        "authorization layer built on Argon2 hashing, asymmetric public/private-key JWTs and "
        "device fingerprinting, rolled SSO out to five or more products, and remediated findings "
        "from VAPT security testing. Before that, at Shapoorji Pallonji Finance, I built an RBAC "
        "engine, a multi-stage approval engine and an event-driven notification system from "
        "scratch on Node.js and PostgreSQL for regulated supply chain finance products.",

        "The design work you describe is familiar. I designed a 15+ table PostgreSQL schema for a "
        "document-lifecycle microservice using a JSONB state-machine trigger, an outbox pattern "
        "for reliable cross-service events and deferred foreign keys, and built a transaction-safe "
        "distributed audit trail with idempotency so concurrent writes stayed consistent. I own "
        "services through monitoring, incident response and root cause analysis rather than "
        "handing them off at release.",

        "I am based in Mumbai and can work onsite. I would welcome a conversation.",
    ],
)


# =========================================================== 4. HIGHLEVEL ===
build_resume(
    os.path.join(OUT, "Sagar_Jha_Resume_HighLevel_SDE_III_Whatsapp_Voice.pdf"),
    tagline="Senior Software Engineer | Distributed Backend Systems - Node.js &amp; TypeScript - Event-Driven Messaging - Micro-Frontends",
    summary=(
        "Software engineer with 6 years building and scaling backend services and high-performance "
        "frontends on Node.js, TypeScript, PostgreSQL and Redis. Builds distributed, event-driven "
        "systems that stay correct under retry and failure - idempotent message handling, "
        "dead-letter queues, priority routing, outbox patterns and transaction-safe audit trails - "
        "and owns them through production monitoring and incident response. Ships the frontend "
        "too, including customer-facing React micro-frontends with Module Federation. Earlier "
        "telecom background verifying VoLTE, VoWiFi, LTE, GSM and 3G/4G mobile features gives a "
        "working feel for voice and carrier behaviour."
    ),
    skills=[
        ("Backend &amp; Distributed Systems", "Node.js, TypeScript, Express, NestJS, "
                                              "microservices, event-driven architecture, "
                                              "message queues, idempotency, dead-letter queues, "
                                              "outbox pattern, system design"),
        ("Databases &amp; Caching", "PostgreSQL, Redis, MongoDB, Sequelize, schema and data "
                                    "modeling, query optimization, indexing, migrations"),
        ("Messaging &amp; Realtime", "RabbitMQ, Socket.IO, Firebase Cloud Messaging"),
        ("Frontend", "React, Next.js, Redux-style state management, Vite, Module Federation "
                     "(micro-frontends), Material UI, Ant Design, Tailwind CSS, CSS3"),
        ("Cloud &amp; Operations", "AWS (Lambda, S3, Amplify, Cognito), CI/CD, testing, "
                                   "production monitoring and incident response"),
        ("Languages", "TypeScript, JavaScript, Python, SQL"),
        ("Auth &amp; Security", "Custom JWT (asymmetric keys), Argon2, OAuth, SSO, MFA, RBAC, "
                                "session management, VAPT remediation"),
        ("Telecom Exposure", "LTE, GSM, VoLTE, VoWiFi, 3G/4G mobile feature verification"),
    ],
    experience=[
        job(SUCH, [
            "Built a transaction-safe distributed audit trail across services using audit "
            "mirroring, event queues and idempotency, keeping records consistent under concurrent "
            "writes and retries.",
            "Designed a 15+ table PostgreSQL schema for a document-lifecycle microservice with a "
            "JSONB-based state-machine trigger and an outbox pattern for reliable cross-service "
            "events, plus deferred foreign keys for circular references.",
            "Generalized platform services for RBAC, approvals and notifications into "
            "domain-agnostic microservices now running across 15+ production products (15 web "
            "apps and 2 mobile apps).",
            "Owned services through production monitoring and incident response, diagnosing "
            "failures in live systems and driving fixes to closure.",
            "Replaced vendor-locked Cognito authentication with a custom authentication layer "
            "using Argon2, asymmetric public/private-key JWTs and device fingerprinting, and "
            "rolled SSO out to 5+ products.",
            "Designed and shipped v1 of an LLM agent to pre-production, covering orchestration, "
            "tool and workflow execution, and prompt and context management.",
        ]),
        job(SPFPL, [
            "Built an event-driven notification system and a multi-stage approval engine from "
            "scratch on Node.js and PostgreSQL, alongside an RBAC layer with permission-driven "
            "dynamic UI rendering.",
            "Built customer-facing products as React micro-frontends with Module Federation, "
            "letting independently deployed applications compose into one experience.",
            "Cut billed Lambda duration by diagnosing a Cognito custom-message Lambda race "
            "condition and resolving user identity through clientMetadata instead of an external "
            "API call.",
            "Migrated 3 products off deprecated Create React App to Vite - roughly 4,000+ files "
            "each plus a shared UI component library - with no feature regressions.",
            "Delivered authentication on AWS Cognito including MFA, SSO, concurrent-login "
            "detection and session management.",
        ]),
        job(PANGEA, [
            "Built full-stack features for the TuringXai data platform covering data processing, "
            "analysis and visualization, and tuned components for performance across a wide range "
            "of devices and browsers.",
        ]),
        job(AVOTRIX, [
            "Developed and supported web and mobile features on a PLC-based platform and resolved "
            "UI, process-flow and reporting defects across Android, iOS and web.",
        ]),
        job(TECHERA, [
            "Verified mobile telecom features across LTE, GSM, VoWiFi, VoLTE and 3G/4G, managed "
            "test setups and worked with developers on the Zebra Hawkeye Qualcomm "
            "baseline-upgrade project.",
        ]),
    ],
    projects=[
        dict(title="Distributed Event-Driven Notification System",
             meta="RabbitMQ, Node.js | 05/2023 - 09/2023",
             bullets=[
                 "Built a real-time notification service delivering to web and mobile clients, "
                 "cutting duplicate notifications by 40% through idempotent message handling.",
                 "Designed consumer retry strategies, dead-letter queues and priority-based "
                 "message routing to keep delivery reliable under load and partial failure.",
             ]),
        dict(title="OTP-based Multi-Factor Authentication Service",
             meta="Node.js, Redis | 07/2022 - 10/2022",
             bullets=[
                 "Built token-based authentication with Redis caching for low-latency validation, "
                 "device fingerprinting, concurrent login detection, retry logic and circuit "
                 "breakers.",
             ]),
    ],
    education=EDU,
)

build_letter(
    os.path.join(OUT, "Sagar_Jha_CoverLetter_HighLevel_SDE_III_Whatsapp_Voice.pdf"),
    heading="<b>Application: SDE III - Whatsapp Voice - HighLevel (Remote)</b>"
            "<br/>Dear Hiring Team,",
    paragraphs=[
        "I am applying for the SDE III - Whatsapp Voice role. I have six years of experience "
        "building and scaling backend services on Node.js and TypeScript with PostgreSQL, Redis "
        "and message queues, and I also ship the frontend, which matches a role that spans "
        "distributed backends and micro-frontends.",

        "Most of my recent work has been about keeping distributed systems correct when things go "
        "wrong. I built a transaction-safe distributed audit trail using audit mirroring, event "
        "queues and idempotency, and designed a document-lifecycle microservice schema with a "
        "state-machine trigger and an outbox pattern for reliable cross-service events. A "
        "RabbitMQ-based notification service I built cut duplicate notifications by 40% through "
        "idempotent message handling, with consumer retries, dead-letter queues and "
        "priority-based routing - the same failure modes that show up in messaging and call "
        "signalling paths.",

        "On the frontend I built customer-facing products as React micro-frontends with Module "
        "Federation and migrated three applications from Create React App to Vite without "
        "regressions. I have also owned services through production monitoring and incident "
        "response.",

        "Earlier in my career I verified VoLTE, VoWiFi, LTE and GSM features on mobile platforms, "
        "so carrier and voice behaviour is not unfamiliar territory, though my platform experience "
        "there is what I would be building on.",

        "I would welcome the chance to discuss the role.",
    ],
)

print("\nAll documents generated.")
