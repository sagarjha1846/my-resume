"""Colgate-Palmolive — Sr. Specialist, Full Stack AI (Mumbai Metropolitan Region).

Emphasis: LLM/agentic work paired with full-stack delivery inside an enterprise
product ecosystem.
"""

SLUG = "Colgate_Palmolive_Sr_Specialist_Full_Stack_AI"

RESUME = {
    "tagline": "Full-Stack AI Engineer  ·  LLM Agents & RAG · TypeScript · Node.js · "
               "React/Next.js · PostgreSQL",
    "summary": (
        "Full-stack engineer with 6 years shipping production web applications and "
        "backend services, now focused on building AI into enterprise products rather "
        "than around them. Designed and shipped v1 of an LLM agent to pre-production — "
        "orchestration, tool and workflow execution, and prompt and context management — "
        "and wrote the PRDs behind it. Works across the full stack on TypeScript, "
        "Node.js, React/Next.js, and PostgreSQL, with the platform background (RBAC, "
        "approvals, event-driven services across 15+ live products) to make AI features "
        "safe to run inside an existing enterprise estate."
    ),
    "skills": [
        ("AI & LLM Engineering",
         "LLM integration, agentic workflows (orchestration, tool use, memory), prompt "
         "and context engineering, RAG and embeddings, multi-model providers (OpenAI, "
         "Claude, Grok), AI-assisted development"),
        ("Languages", "TypeScript, JavaScript, Python, SQL"),
        ("Backend",
         "Node.js, Express, NestJS, REST APIs, microservices, event-driven architecture, "
         "system design, distributed systems"),
        ("Frontend",
         "React, Next.js, Vite, Module Federation (microfrontends), Material UI, "
         "Ant Design, Tailwind CSS, HTML5, CSS3"),
        ("Databases",
         "PostgreSQL, Redis, SQL, Sequelize, schema and data modeling, query "
         "optimization, indexing, migrations"),
        ("Cloud & Messaging",
         "AWS (Lambda, S3, Amplify, Cognito), RabbitMQ, Socket.IO, Firebase Cloud "
         "Messaging"),
        ("Platform & Security",
         "RBAC, approval workflows, custom JWT (asymmetric keys), Argon2, OAuth / SSO, "
         "MFA, session management, VAPT remediation"),
        ("Practices",
         "Product requirement documents, SOLID, OOP, Git and code review, CI/CD, "
         "testing, production monitoring and incident response"),
    ],
    "experience": [
        {
            "title": "Full-Stack Engineer (Backend & Platform)",
            "employer": "SUCH AI",
            "location": "Mumbai, India",
            "dates": "November 2025 – Present",
            "bullets": [
                "Designed and shipped v1 of an LLM agent to pre-production, covering "
                "orchestration, tool and workflow execution, and prompt and context "
                "management, and wrote the PRDs that defined it — bringing an AI-native "
                "approach to enterprise automation.",
                "Work with multiple model providers (OpenAI, Claude, Grok) and use "
                "retrieval and embeddings to ground agent behaviour in product data.",
                "Generalized the RBAC, approval, and notification platform I originally "
                "built into domain-agnostic services now running across 15+ production "
                "products (15 web apps and 2 mobile apps), giving new features — AI "
                "features included — a governed place to plug in.",
                "Designed a 15+ table PostgreSQL schema for a legal document-lifecycle "
                "microservice with a JSONB-based state-machine trigger, an outbox pattern "
                "for reliable cross-service events, and deferred foreign keys for "
                "circular references.",
                "Replaced vendor-locked Cognito auth with a custom authentication and "
                "authorization layer (Argon2 hashing, asymmetric-key JWTs, device "
                "fingerprinting), rolled SSO out to 5+ products, and addressed VAPT "
                "findings.",
                "Built a transaction-safe distributed audit trail with audit mirroring, "
                "event queues, and idempotency, and owned services through production "
                "monitoring and incident response.",
            ],
        },
        {
            "title": "Senior Software Developer",
            "employer": "Shapoorji Pallonji Finance (SPFPL)",
            "location": "Mumbai, India",
            "dates": "July 2022 – November 2025",
            "bullets": [
                "Owned full-stack features end to end — React frontends through Node.js "
                "APIs and PostgreSQL data models — and built customer-facing products as "
                "React microfrontends with Module Federation.",
                "Built the company's RBAC, multi-stage approval engine, and event-driven "
                "notification system from scratch on Node.js and PostgreSQL, with "
                "permission-driven dynamic UI rendering.",
                "Delivered the authentication platform on AWS Cognito (MFA, SSO, "
                "concurrent-login detection, session management) and cut billed Lambda "
                "duration by resolving a custom-message race condition through "
                "clientMetadata instead of an external API call.",
                "Migrated 3 products off deprecated Create React App to Vite — roughly "
                "4,000+ files each plus a shared UI component library — with no feature "
                "regressions.",
                "Integrated the RBAC and approval engine into a separate team's "
                "struggling project end to end and had it live in 2 weeks.",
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
            "name": "Distributed Event-Driven Notification System",
            "stack": "RabbitMQ, Node.js",
            "bullets": [
                "Built a real-time notification service for web and mobile that cut "
                "duplicate notifications by 40% through idempotent message handling, with "
                "consumer retry strategies, dead-letter queues, and priority-based "
                "routing.",
            ],
        },
        {
            "name": "Invoice Management & Approval Workflow System",
            "stack": "Node.js, PostgreSQL",
            "bullets": [
                "Architected a multi-tenant workflow system with RBAC, a PostgreSQL "
                "schema carrying auditing and approval hierarchies, and third-party API "
                "integrations for invoice reconciliation and status updates.",
            ],
        },
    ],
    "education": (
        "Bachelor of Engineering, Electronics — Vivekanand Education Society's Institute "
        "of Technology (VESIT), University of Mumbai, 2019"
    ),
}

LETTER = {
    "company": "Colgate-Palmolive",
    "role": "Sr. Specialist, Full Stack AI",
    "salutation": "Dear Hiring Team,",
    "paragraphs": [
        "I am writing to apply for the Sr. Specialist, Full Stack AI position at "
        "Colgate-Palmolive in Mumbai. The role asks for someone who can build AI into "
        "real products across the whole stack, which is the work I moved into "
        "deliberately over the past year.",

        "At SUCH AI I designed and shipped v1 of an LLM agent to pre-production — "
        "orchestration, tool and workflow execution, and prompt and context management — "
        "and wrote the PRDs behind it, working across OpenAI, Claude, and Grok and using "
        "retrieval and embeddings to ground the agent in product data. That sits on top "
        "of six years of full-stack delivery in TypeScript, Node.js, React/Next.js, and "
        "PostgreSQL: at Shapoorji Pallonji Finance I built an RBAC, multi-stage approval "
        "engine, and event-driven notification system from scratch, and generalized it "
        "at SUCH AI into services now running across 15+ production products. In a large "
        "enterprise estate, that platform and governance background is what keeps AI "
        "features shippable rather than experimental.",

        "I would welcome the chance to bring that combination — agent engineering plus "
        "production full-stack ownership — to Colgate-Palmolive's team in Mumbai, where "
        "I am based.",
    ],
}
