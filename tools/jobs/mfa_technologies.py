"""MFA Technologies LLP — Full Stack Developer / Tech Lead (Mumbai).

Emphasis: technical ownership, platform decisions others build on, unblocking
other teams, migrations, review and delivery discipline.
"""

SLUG = "MFA_Technologies_Full_Stack_Developer_Tech_Lead"

RESUME = {
    "tagline": "Full-Stack Engineer & Technical Owner  ·  Node.js · React/Next.js · "
               "PostgreSQL · Platform Architecture",
    "summary": (
        "Full-stack engineer with 6 years building production systems on TypeScript, "
        "Node.js, React/Next.js, and PostgreSQL, with a track record of owning the "
        "shared pieces other teams build on. Designed the RBAC, approval, and "
        "notification platform now running across 15+ production products, replaced a "
        "vendor-locked authentication stack with a custom one, and led framework "
        "migrations across large codebases without regressions. Comfortable setting "
        "technical direction, writing the requirements behind it, reviewing code, and "
        "carrying services through production monitoring and incident response."
    ),
    "skills": [
        ("Architecture & Technical Ownership",
         "System design, distributed systems, backend architecture patterns, "
         "microservices, event-driven architecture, product requirement documents, "
         "Git and code review, CI/CD"),
        ("Backend", "Node.js, Express, NestJS, REST APIs, SOLID, OOP"),
        ("Frontend",
         "React, Next.js, Vite, Module Federation (microfrontends), Material UI, "
         "Ant Design, Tailwind CSS, HTML5, CSS3"),
        ("Languages", "TypeScript, JavaScript, Python, SQL"),
        ("Databases",
         "PostgreSQL, Redis, Sequelize, schema and data modeling, query optimization, "
         "indexing, migrations"),
        ("Auth & Security",
         "RBAC, approval workflows, custom JWT (asymmetric keys), Argon2, OAuth / SSO, "
         "MFA, session management, VAPT remediation"),
        ("Cloud & Messaging",
         "AWS (Lambda, S3, Amplify, Cognito), RabbitMQ, Socket.IO, Firebase Cloud "
         "Messaging"),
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
                "Generalized the RBAC, approval, and notification platform I originally "
                "built into domain-agnostic services now running across 15+ production "
                "products (15 web apps and 2 mobile apps), so product teams ship features "
                "without rebuilding auth or workflows.",
                "Set the direction for and shipped v1 of an LLM agent to pre-production "
                "— orchestration, tool and workflow execution, and prompt and context "
                "management — and wrote the PRDs that defined the scope.",
                "Replaced a vendor-locked Cognito authentication stack with a custom "
                "authentication and authorization layer (Argon2 hashing, asymmetric-key "
                "JWTs, device fingerprinting), rolled SSO out to 5+ products, and closed "
                "VAPT security findings.",
                "Designed a 15+ table PostgreSQL schema for a legal document-lifecycle "
                "microservice with a JSONB-based state-machine trigger, an outbox pattern "
                "for reliable cross-service events, and deferred foreign keys for "
                "circular references.",
                "Built a transaction-safe distributed audit trail with audit mirroring, "
                "event queues, and idempotency, and owned the services through "
                "production monitoring and incident response.",
            ],
        },
        {
            "title": "Senior Software Developer",
            "employer": "Shapoorji Pallonji Finance (SPFPL)",
            "location": "Mumbai, India",
            "dates": "July 2022 – November 2025",
            "bullets": [
                "Built the company's RBAC, multi-stage approval engine, and event-driven "
                "notification system from scratch on Node.js and PostgreSQL, with "
                "permission-driven dynamic UI rendering — the foundation later reused "
                "across the product ecosystem.",
                "Integrated that RBAC and approval engine into a separate team's "
                "struggling project end to end and had it live in 2 weeks, letting them "
                "ship features faster under stricter auth policies.",
                "Led the migration of 3 products off deprecated Create React App to Vite "
                "— roughly 4,000+ files each plus a shared UI component library — with no "
                "feature regressions.",
                "Owned full-stack features end to end, from PostgreSQL data models and "
                "Node.js APIs through React frontends built as microfrontends with "
                "Module Federation, across products including LOS, CLM, and LMS.",
                "Delivered the authentication platform on AWS Cognito (MFA, SSO, "
                "concurrent-login detection, session management) and cut billed Lambda "
                "duration by resolving a custom-message race condition through "
                "clientMetadata instead of an external API call.",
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
    "company": "MFA Technologies LLP",
    "role": "Full Stack Developer – Tech Lead",
    "salutation": "Dear Hiring Team,",
    "paragraphs": [
        "I am applying for the Full Stack Developer – Tech Lead position at MFA "
        "Technologies in Mumbai. For the last three years my work has been the kind a "
        "lead ends up doing: building the shared foundations, making the architectural "
        "calls, and getting other teams unblocked.",

        "At Shapoorji Pallonji Finance I built the RBAC, multi-stage approval engine, and "
        "event-driven notification system from scratch on Node.js and PostgreSQL, then "
        "integrated it into a separate team's struggling project and had it live in two "
        "weeks. I also led the migration of three products off Create React App to Vite, "
        "roughly 4,000+ files each plus a shared component library, with no feature "
        "regressions. At SUCH AI I generalized that platform into domain-agnostic "
        "services now running across 15+ production products, replaced a vendor-locked "
        "Cognito stack with a custom Argon2 and asymmetric-key JWT authentication layer "
        "across 5+ products, and wrote the PRDs behind the LLM agent I shipped to "
        "pre-production.",

        "I would like to bring that mix of hands-on full-stack delivery and technical "
        "ownership to your team, and I am based in Mumbai. I would welcome a "
        "conversation about the role and the products it covers.",
    ],
}
