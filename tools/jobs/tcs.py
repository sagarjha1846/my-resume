"""Tata Consultancy Services — Full Stack Engineer (Mumbai).

Emphasis: balanced full-stack delivery on React/Next.js and Node.js/PostgreSQL,
enterprise product ecosystems, migrations and code quality.
"""

SLUG = "TCS_Full_Stack_Engineer"

RESUME = {
    "tagline": "Full-Stack Engineer  ·  React/Next.js · Node.js · TypeScript · "
               "PostgreSQL · AWS",
    "summary": (
        "Full-stack engineer with 6 years delivering production web applications end to "
        "end on TypeScript, Node.js, React/Next.js, and PostgreSQL. Owns medium-to-large "
        "features from API and data model through frontend, and has built platform "
        "services — authentication, RBAC, approvals, notifications — now running across "
        "15+ live products in financial services and enterprise software. Experienced "
        "with microfrontends, framework migrations at scale, and clean, reviewed code "
        "backed by CI/CD and production monitoring."
    ),
    "skills": [
        ("Frontend",
         "React, Next.js, Vite, Module Federation (microfrontends), Material UI, "
         "Ant Design, Tailwind CSS, HTML5, CSS3"),
        ("Backend",
         "Node.js, Express, NestJS, REST APIs, microservices, event-driven architecture, "
         "backend architecture patterns"),
        ("Languages", "TypeScript, JavaScript, Python, SQL"),
        ("Databases",
         "PostgreSQL, Redis, SQL, Sequelize, schema and data modeling, query "
         "optimization, indexing, migrations"),
        ("Cloud & Messaging",
         "AWS (Lambda, S3, Amplify, Cognito), RabbitMQ, Socket.IO, Firebase Cloud "
         "Messaging"),
        ("Auth & Security",
         "Custom JWT (asymmetric keys), Argon2, OAuth / SSO, MFA, RBAC, session "
         "management, VAPT remediation"),
        ("Architecture & Practices",
         "System design, distributed systems, SOLID, OOP, Git and code review, CI/CD, "
         "testing, production monitoring and incident response"),
        ("AI-Native",
         "LLM integration, agentic workflows, prompt engineering, RAG and embeddings, "
         "AI-assisted development"),
    ],
    "experience": [
        {
            "title": "Full-Stack Engineer (Backend & Platform)",
            "employer": "SUCH AI",
            "location": "Mumbai, India",
            "dates": "November 2025 – Present",
            "bullets": [
                "Generalized the RBAC, approval, and notification platform into "
                "domain-agnostic services now running across 15+ production products "
                "(15 web apps and 2 mobile apps), so teams ship features without "
                "rebuilding auth or workflows.",
                "Designed a 15+ table PostgreSQL schema for a legal document-lifecycle "
                "microservice with a JSONB-based state-machine trigger, an outbox pattern "
                "for reliable cross-service events, and deferred foreign keys for "
                "circular references.",
                "Replaced vendor-locked Cognito auth with a custom authentication and "
                "authorization layer using Argon2 hashing, asymmetric-key JWTs, and "
                "device fingerprinting; rolled SSO out to 5+ products and addressed VAPT "
                "findings.",
                "Built a transaction-safe distributed audit trail with audit mirroring, "
                "event queues, and idempotency, and owned services through production "
                "monitoring and incident response.",
                "Designed and shipped v1 of an LLM agent to pre-production — "
                "orchestration, tool and workflow execution, and prompt and context "
                "management — and wrote the PRDs behind it.",
            ],
        },
        {
            "title": "Senior Software Developer",
            "employer": "Shapoorji Pallonji Finance (SPFPL)",
            "location": "Mumbai, India",
            "dates": "July 2022 – November 2025",
            "bullets": [
                "Owned full-stack features end to end for supply chain finance products "
                "— React frontends, Node.js APIs, and PostgreSQL data models — including "
                "Loan Origination (LOS), Collateral Management (CLM), and Loan "
                "Management (LMS).",
                "Built customer-facing products as React microfrontends with Module "
                "Federation, alongside a shared UI component library used across "
                "internal projects.",
                "Built the company's RBAC, multi-stage approval engine, and event-driven "
                "notification system from scratch on Node.js and PostgreSQL, with "
                "permission-driven dynamic UI rendering.",
                "Migrated 3 products off deprecated Create React App to Vite — roughly "
                "4,000+ files each plus the shared UI library — with no feature "
                "regressions.",
                "Delivered the authentication platform on AWS Cognito (MFA, SSO, "
                "concurrent-login detection, session management) and cut billed Lambda "
                "duration by resolving a custom-message race condition via "
                "clientMetadata rather than an external API call.",
                "Integrated the RBAC and approval engine into a separate team's project "
                "end to end and had it live in 2 weeks under stricter auth policies.",
            ],
        },
        {
            "title": "Software Developer",
            "employer": "Pangea Tech",
            "location": "Bangalore, India",
            "dates": "2022",
            "bullets": [
                "Built full-stack features for the TuringXai data platform covering data "
                "processing, analysis, and visualization, turning designs and wireframes "
                "into production React code.",
            ],
        },
        {
            "title": "Software Engineer",
            "employer": "Avotrix Technology (Sony Pictures Networks)",
            "location": "Mumbai, India",
            "dates": "2020 – 2022",
            "bullets": [
                "Developed and supported web and mobile features on a PLC-based platform "
                "and resolved UI, process-flow, and reporting defects across Android, "
                "iOS, and web.",
            ],
        },
        {
            "title": "Software Engineer",
            "employer": "Techera IT Consultancy (L&T Technology Services)",
            "location": "Mumbai, India",
            "dates": "2019 – 2020",
            "bullets": [
                "Tested mobile telecom features across LTE, GSM, VoWiFi, VoLTE, and "
                "3G/4G and supported the Zebra Hawkeye Qualcomm baseline-upgrade project.",
            ],
        },
    ],
    "projects": [
        {
            "name": "Invoice Management & Approval Workflow System",
            "stack": "Node.js, PostgreSQL",
            "bullets": [
                "Architected a multi-tenant workflow system with RBAC and a PostgreSQL "
                "schema carrying auditing and approval hierarchies, integrated with "
                "third-party APIs for invoice reconciliation and status updates.",
            ],
        },
        {
            "name": "Distributed Event-Driven Notification System",
            "stack": "RabbitMQ, Node.js",
            "bullets": [
                "Built a real-time notification service for web and mobile that cut "
                "duplicate notifications by 40% through idempotent message handling, with "
                "consumer retry strategies, dead-letter queues, and priority-based "
                "routing.",
            ],
        },
    ],
    "education": (
        "Bachelor of Engineering, Electronics — Vivekanand Education Society's Institute "
        "of Technology (VESIT), University of Mumbai, 2019"
    ),
}

LETTER = {
    "company": "Tata Consultancy Services",
    "role": "Full Stack Engineer",
    "salutation": "Dear Hiring Team,",
    "paragraphs": [
        "I am applying for the Full Stack Engineer role at Tata Consultancy Services in "
        "Mumbai. Over six years I have delivered production web applications end to end "
        "on TypeScript, Node.js, React/Next.js, and PostgreSQL, mostly in enterprise and "
        "financial services settings where releases have to hold up under audit and "
        "scale.",

        "At Shapoorji Pallonji Finance I owned full-stack features for supply chain "
        "finance products including Loan Origination, Collateral Management, and Loan "
        "Management — React frontends through Node.js APIs and PostgreSQL data models — "
        "and built customer-facing products as React microfrontends with Module "
        "Federation. I built the company's RBAC, multi-stage approval engine, and "
        "event-driven notification system from scratch, delivered the Cognito-based "
        "authentication platform with MFA and SSO, and migrated three products off "
        "Create React App to Vite, roughly 4,000+ files each, with no feature "
        "regressions. At SUCH AI I generalized that platform into domain-agnostic "
        "services now running across 15+ production products.",

        "I am comfortable moving across a large codebase, working to review and CI/CD "
        "standards, and supporting services in production. I am based in Mumbai and "
        "would be glad to discuss how I can contribute to your engagements.",
    ],
}
