"""Generate tailored, ATS-friendly resume and cover letter PDFs.

Every line of content below is traceable to the candidate's current resume
(SA1135_1_7932 (1).pdf). Nothing is invented: employers, titles, dates,
technologies and metrics are reproduced as written there. Tailoring is limited
to section ordering, bullet ordering, emphasis and rewording.

ATS constraints honoured: single column, no tables, no images, no headers or
footers, no icons, standard section headings, selectable text, standard fonts.
"""

from reportlab.lib.enums import TA_JUSTIFY
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (
    KeepTogether,
    ListFlowable,
    ListItem,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
)

NAME = "SAGAR JHA"
CONTACT = (
    "Mumbai, India | +91 88503 38145 | sagar.jharavi@gmail.com<br/>"
    "linkedin.com/in/saagar-jha-b26840163 | github.com/sagarjha1846"
)

# --- shared styles -----------------------------------------------------------

styles = {
    "name": ParagraphStyle(
        "name", fontName="Helvetica-Bold", fontSize=16, leading=19, spaceAfter=2
    ),
    "headline": ParagraphStyle(
        "headline", fontName="Helvetica", fontSize=9.5, leading=12, spaceAfter=2
    ),
    "contact": ParagraphStyle(
        "contact", fontName="Helvetica", fontSize=9, leading=12, spaceAfter=8
    ),
    "section": ParagraphStyle(
        "section",
        fontName="Helvetica-Bold",
        fontSize=10.5,
        leading=13,
        spaceBefore=8,
        spaceAfter=3,
    ),
    "role": ParagraphStyle(
        "role", fontName="Helvetica-Bold", fontSize=9.8, leading=12, spaceBefore=5
    ),
    "meta": ParagraphStyle(
        "meta", fontName="Helvetica-Oblique", fontSize=9, leading=11, spaceAfter=2
    ),
    "body": ParagraphStyle(
        "body", fontName="Helvetica", fontSize=9.3, leading=12.2, spaceAfter=3
    ),
    "bullet": ParagraphStyle("bullet", fontName="Helvetica", fontSize=9.3, leading=12.2),
    "letter": ParagraphStyle(
        "letter",
        fontName="Helvetica",
        fontSize=10,
        leading=14.5,
        spaceAfter=9,
        alignment=TA_JUSTIFY,
    ),
}


def bullets(items):
    return ListFlowable(
        [ListItem(Paragraph(t, styles["bullet"]), leftIndent=10) for t in items],
        bulletType="bullet",
        start="•",
        leftIndent=11,
        bulletFontSize=8,
        spaceBefore=1,
        spaceAfter=2,
    )


def build_resume(path, headline, summary, skills, experience, projects):
    story = [
        Paragraph(NAME, styles["name"]),
        Paragraph(headline, styles["headline"]),
        Paragraph(CONTACT, styles["contact"]),
        Paragraph("PROFESSIONAL SUMMARY", styles["section"]),
        Paragraph(summary, styles["body"]),
        Paragraph("TECHNICAL SKILLS", styles["section"]),
    ]
    for label, value in skills:
        story.append(Paragraph(f"<b>{label}:</b> {value}", styles["body"]))

    story.append(Paragraph("PROFESSIONAL EXPERIENCE", styles["section"]))
    for company, title, location, dates, points in experience:
        # Keep each role's heading, dateline and first bullet on one page so a
        # role never appears orphaned at a page break.
        story.append(
            KeepTogether(
                [
                    Paragraph(f"{title} — {company}", styles["role"]),
                    Paragraph(f"{location} | {dates}", styles["meta"]),
                    bullets(points[:1]),
                ]
            )
        )
        if len(points) > 1:
            story.append(bullets(points[1:]))

    story.append(Paragraph("PROJECTS", styles["section"]))
    for title, points in projects:
        story.append(
            KeepTogether(
                [Paragraph(title, styles["role"]), bullets(points)]
            )
        )

    story.append(
        KeepTogether(
            [
                Paragraph("EDUCATION", styles["section"]),
                Paragraph(
                    "Bachelor of Engineering, Electronics — Vivekanand Education "
                    "Society's Institute of Technology (VESIT), University of Mumbai, 2019",
                    styles["body"],
                ),
            ]
        )
    )

    SimpleDocTemplate(
        path,
        pagesize=A4,
        leftMargin=15 * mm,
        rightMargin=15 * mm,
        topMargin=13 * mm,
        bottomMargin=13 * mm,
        title=f"{NAME} Resume",
        author="Sagar Jha",
    ).build(story)


def build_cover_letter(path, paragraphs):
    story = [
        Paragraph(NAME, styles["name"]),
        Paragraph(CONTACT, styles["contact"]),
        Spacer(1, 6),
    ]
    for p in paragraphs:
        story.append(Paragraph(p, styles["letter"]))
    SimpleDocTemplate(
        path,
        pagesize=A4,
        leftMargin=20 * mm,
        rightMargin=20 * mm,
        topMargin=18 * mm,
        bottomMargin=18 * mm,
        title=f"{NAME} Cover Letter",
        author="Sagar Jha",
    ).build(story)


# --- source-of-truth bullet bank (verbatim facts, reworded only) -------------

SUCH_AI = {
    "schema": "Designed a 15+ table PostgreSQL schema for a legal document-lifecycle "
    "microservice with a JSONB-based state-machine trigger, an outbox pattern for "
    "reliable cross-service events, and deferred foreign keys for circular references.",
    "audit": "Built a transaction-safe distributed audit trail with audit mirroring, "
    "event queues, and idempotency, and owned services through production monitoring "
    "and incident response.",
    "platform": "Generalized the RBAC, approval, and notification platform I originally "
    "built into domain-agnostic services, now running across 15+ production products "
    "(15 web apps and 2 mobile apps), so teams ship features without rebuilding auth or "
    "workflows.",
    "auth": "Replaced vendor-locked Cognito auth with a custom authentication and "
    "authorization layer using Argon2 hashing, asymmetric public/private-key JWTs, and "
    "device fingerprinting; rolled SSO out to 5+ products and addressed findings from "
    "VAPT security testing.",
    "agent": "Designed and shipped v1 of an LLM agent to pre-production — orchestration, "
    "tool and workflow execution, and prompt and context management — and wrote the PRDs "
    "behind it.",
}

SPFPL = {
    "rbac": "Built the company's RBAC, multi-stage approval engine, and event-driven "
    "notification system from scratch on Node.js and PostgreSQL, with permission-driven "
    "dynamic UI rendering, forming the foundation later reused across the product "
    "ecosystem.",
    "fullstack": "Owned full-stack features end to end — React frontends through Node.js "
    "APIs and PostgreSQL data models — and built customer-facing products as React "
    "microfrontends with Module Federation.",
    "cognito": "Delivered the authentication platform on AWS Cognito (MFA, SSO, "
    "concurrent-login detection, session management); fixed a Cognito custom-message "
    "Lambda race condition by dropping an external API call and resolving user identity "
    "via clientMetadata, cutting billed Lambda duration.",
    "vite": "Migrated 3 products off deprecated Create React App to Vite — roughly 4,000+ "
    "files each plus a shared UI component library — with no feature regressions.",
    "integration": "Integrated my RBAC and approval engine into a separate team's "
    "struggling project end to end and had it live in 2 weeks, letting them ship features "
    "faster under stricter auth policies.",
}

PANGEA = (
    "Built full-stack features for the TuringXai data platform covering data processing, "
    "analysis, and visualization, turning designs and wireframes into production React code."
)
AVOTRIX = (
    "Developed and supported web and mobile features on a PLC-based platform and resolved "
    "UI, process-flow, and reporting defects across Android, iOS, and web."
)
TECHERA = (
    "Tested mobile telecom features across LTE, GSM, VoWiFi, VoLTE, and 3G/4G and "
    "supported the Zebra Hawkeye Qualcomm baseline-upgrade project."
)

NOTIFICATION_PROJECT = (
    "Built a real-time notification service for web and mobile that cut duplicate "
    "notifications by 40% through idempotent message handling, with consumer retry "
    "strategies, dead-letter queues, and priority-based routing."
)

# =============================================================================
# Resume A — Indeed, Software Engineer II (Remote)
# Emphasis: backend and platform services, distributed systems, data modelling,
# reliability at scale, with full-stack React delivery.
# =============================================================================

build_resume(
    "Sagar_Jha_Resume_Indeed_Software_Engineer_II.pdf",
    headline="Full-Stack Engineer &middot; Backend &amp; Platform &middot; Node.js &middot; "
    "TypeScript &middot; PostgreSQL &middot; React",
    summary=(
        "Full-stack engineer with 6 years building production web applications and backend "
        "services end to end on TypeScript, Node.js, and React/Next.js. Builds shared "
        "platform services other teams depend on: authentication, RBAC, approval, and "
        "event-driven systems written from scratch on Node.js and PostgreSQL that now run "
        "across 15+ live products. Works from data model and API through to the frontend, "
        "with a focus on scale, reliability, and clean, reviewed code, and owns services "
        "through production monitoring and incident response."
    ),
    skills=[
        ("Languages", "TypeScript, JavaScript, Python, SQL"),
        (
            "Backend",
            "Node.js, Express, NestJS, REST APIs, microservices, event-driven "
            "architecture, backend architecture patterns",
        ),
        (
            "Databases",
            "PostgreSQL, Redis, SQL, Sequelize, schema and data modeling, query "
            "optimization, indexing, migrations",
        ),
        (
            "Architecture &amp; Practices",
            "System design, distributed systems, SOLID, OOP, Git and code review, CI/CD, "
            "testing, production monitoring and incident response",
        ),
        (
            "Frontend",
            "React, Next.js, Vite, Module Federation (microfrontends), Material UI, "
            "Ant Design, Tailwind CSS, HTML5, CSS3",
        ),
        (
            "Cloud &amp; Messaging",
            "AWS (Lambda, S3, Amplify, Cognito), RabbitMQ, Socket.IO, Firebase Cloud "
            "Messaging",
        ),
        (
            "Auth &amp; Security",
            "Custom JWT (asymmetric keys), Argon2, OAuth / SSO, MFA, RBAC, session "
            "management, VAPT remediation",
        ),
        (
            "AI-Native",
            "LLM integration, agentic workflows (orchestration, tool use, memory), prompt "
            "engineering, RAG and embeddings, multi-model providers (OpenAI, Claude, Grok)",
        ),
    ],
    experience=[
        (
            "SUCH AI",
            "Full-Stack Engineer (Backend &amp; Platform)",
            "Mumbai, India",
            "November 2025 – Present",
            [
                SUCH_AI["schema"],
                SUCH_AI["audit"],
                SUCH_AI["platform"],
                SUCH_AI["auth"],
                SUCH_AI["agent"],
            ],
        ),
        (
            "Shapoorji Pallonji Finance (SPFPL)",
            "Senior Software Developer",
            "Mumbai, India",
            "July 2022 – November 2025",
            [
                SPFPL["rbac"],
                SPFPL["cognito"],
                SPFPL["fullstack"],
                SPFPL["integration"],
                SPFPL["vite"],
            ],
        ),
        (
            "Pangea Tech",
            "Software Developer",
            "Bangalore, India",
            "2022",
            [PANGEA],
        ),
        (
            "Avotrix Technology (Sony Pictures Networks)",
            "Software Engineer",
            "Mumbai, India",
            "2020 – 2022",
            [AVOTRIX],
        ),
        (
            "Techera IT Consultancy (L&amp;T Technology Services)",
            "Software Engineer",
            "Mumbai, India",
            "2019 – 2020",
            [TECHERA],
        ),
    ],
    projects=[
        (
            "Distributed Event-Driven Notification System — RabbitMQ, Node.js",
            [NOTIFICATION_PROJECT],
        )
    ],
)

# =============================================================================
# Resume B — VelivoHR, Full Stack Engineer (Mumbai)
# Emphasis: end-to-end product delivery, frontend depth (React/Next.js,
# microfrontends, Vite migration) balanced with Node.js/PostgreSQL backend.
# =============================================================================

build_resume(
    "Sagar_Jha_Resume_VelivoHR_Full_Stack_Engineer.pdf",
    headline="Full-Stack Engineer &middot; React &amp; Next.js &middot; Node.js &middot; "
    "TypeScript &middot; PostgreSQL &middot; Mumbai",
    summary=(
        "Mumbai-based full-stack engineer with 6 years shipping production web applications "
        "end to end on TypeScript, React/Next.js, and Node.js — owning medium-to-large "
        "features from the API and data model right through the user interface. Built "
        "customer-facing products as React microfrontends with Module Federation, migrated "
        "3 products from Create React App to Vite with no feature regressions, and wrote the "
        "authentication, RBAC, and approval systems on Node.js and PostgreSQL that now run "
        "across 15+ live products. Comfortable across the whole delivery cycle, from data "
        "model to production support."
    ),
    skills=[
        (
            "Frontend",
            "React, Next.js, Vite, Module Federation (microfrontends), Material UI, "
            "Ant Design, Tailwind CSS, HTML5, CSS3",
        ),
        ("Languages", "TypeScript, JavaScript, Python, SQL"),
        (
            "Backend",
            "Node.js, Express, NestJS, REST APIs, microservices, event-driven "
            "architecture, backend architecture patterns",
        ),
        (
            "Databases",
            "PostgreSQL, Redis, SQL, Sequelize, schema and data modeling, query "
            "optimization, indexing, migrations",
        ),
        (
            "Auth &amp; Security",
            "Custom JWT (asymmetric keys), Argon2, OAuth / SSO, MFA, RBAC, session "
            "management, VAPT remediation",
        ),
        (
            "Cloud &amp; Messaging",
            "AWS (Lambda, S3, Amplify, Cognito), RabbitMQ, Socket.IO, Firebase Cloud "
            "Messaging",
        ),
        (
            "Architecture &amp; Practices",
            "System design, distributed systems, SOLID, OOP, Git and code review, CI/CD, "
            "testing, production monitoring and incident response",
        ),
        (
            "AI-Native",
            "LLM integration, agentic workflows (orchestration, tool use, memory), prompt "
            "engineering, RAG and embeddings, multi-model providers (OpenAI, Claude, Grok)",
        ),
    ],
    experience=[
        (
            "SUCH AI",
            "Full-Stack Engineer (Backend &amp; Platform)",
            "Mumbai, India",
            "November 2025 – Present",
            [
                SUCH_AI["platform"],
                SUCH_AI["auth"],
                SUCH_AI["schema"],
                SUCH_AI["agent"],
                SUCH_AI["audit"],
            ],
        ),
        (
            "Shapoorji Pallonji Finance (SPFPL)",
            "Senior Software Developer",
            "Mumbai, India",
            "July 2022 – November 2025",
            [
                SPFPL["fullstack"],
                SPFPL["vite"],
                SPFPL["rbac"],
                SPFPL["cognito"],
                SPFPL["integration"],
            ],
        ),
        (
            "Pangea Tech",
            "Software Developer",
            "Bangalore, India",
            "2022",
            [PANGEA],
        ),
        (
            "Avotrix Technology (Sony Pictures Networks)",
            "Software Engineer",
            "Mumbai, India",
            "2020 – 2022",
            [AVOTRIX],
        ),
        (
            "Techera IT Consultancy (L&amp;T Technology Services)",
            "Software Engineer",
            "Mumbai, India",
            "2019 – 2020",
            [TECHERA],
        ),
    ],
    projects=[
        (
            "Distributed Event-Driven Notification System — RabbitMQ, Node.js",
            [NOTIFICATION_PROJECT],
        )
    ],
)

# =============================================================================
# Cover letters
# =============================================================================

build_cover_letter(
    "Sagar_Jha_CoverLetter_Indeed_Software_Engineer_II.pdf",
    [
        "Dear Hiring Team,",
        "I am applying for the Software Engineer II role at Indeed. Search and matching "
        "products live or die on the systems underneath them, and that is the layer I have "
        "spent most of my six years working in.",
        "At SUCH AI I work on backend and platform services. I designed a 15+ table "
        "PostgreSQL schema for a legal document-lifecycle microservice, using a JSONB-based "
        "state-machine trigger, an outbox pattern for reliable cross-service events, and "
        "deferred foreign keys for circular references. I also built a transaction-safe "
        "distributed audit trail with audit mirroring, event queues, and idempotency, and I "
        "carry those services through production monitoring and incident response. Earlier, "
        "at Shapoorji Pallonji Finance, I wrote the RBAC, multi-stage approval engine, and "
        "event-driven notification system from scratch on Node.js and PostgreSQL; "
        "generalised into domain-agnostic services, that platform now runs across 15+ "
        "production products.",
        "The React side of the role is familiar ground as well. I have owned features end to "
        "end from API and data model through the frontend, shipped customer-facing products "
        "as React microfrontends with Module Federation, and migrated three products off "
        "Create React App to Vite without feature regressions.",
        "I would welcome the chance to bring that mix of backend depth and full-stack "
        "delivery to a remote role on your team.",
        "Sincerely,<br/>Sagar Jha",
    ],
)

build_cover_letter(
    "Sagar_Jha_CoverLetter_VelivoHR_Full_Stack_Engineer.pdf",
    [
        "Dear Hiring Team,",
        "I am writing about the Full Stack Engineer role in Mumbai. I am based in Mumbai and "
        "have spent six years shipping production web applications end to end, which is the "
        "shape of work the role calls for.",
        "Most of that time has been spent owning features across the whole stack rather than "
        "one half of it. At Shapoorji Pallonji Finance I took features from React frontends "
        "through Node.js APIs and PostgreSQL data models, built customer-facing products as "
        "React microfrontends with Module Federation, and migrated three products off "
        "deprecated Create React App to Vite — roughly 4,000+ files each, plus a shared UI "
        "component library — with no feature regressions. I also built the company's RBAC, "
        "multi-stage approval engine, and event-driven notification system from scratch on "
        "Node.js and PostgreSQL, with permission-driven dynamic UI rendering.",
        "At SUCH AI I generalised that work into domain-agnostic authentication, RBAC, "
        "approval, and notification services now running across 15+ production products, and "
        "replaced a vendor-locked auth setup with a custom layer using Argon2 hashing and "
        "asymmetric-key JWTs, rolling SSO out to 5+ products.",
        "My working stack is TypeScript, React/Next.js, Node.js, and PostgreSQL, and I am "
        "comfortable owning a feature from data model to production support. I would be glad "
        "to discuss how I can contribute.",
        "Sincerely,<br/>Sagar Jha",
    ],
)

print("Generated 4 PDFs.")
