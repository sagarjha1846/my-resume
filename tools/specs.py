"""Tailored content for each accepted job.

Every line here traces back to the resume of record (SA1135_1_7932 (1).pdf),
supplemented only by facts stated in the other resume files in this repository.
Nothing is invented: no new employers, dates, metrics, technologies or projects.
"""

EDU_ROLES_TAIL = [
    {
        "title": "Software Developer",
        "org": "Pangea Tech, Bangalore, India",
        "meta": "2022",
        "bullets": [
            "Built full-stack features for the TuringXai data platform covering data processing, "
            "analysis, and visualization, turning designs and wireframes into production React code.",
        ],
    },
    {
        "title": "Software Engineer",
        "org": "Avotrix Technology (Sony Pictures Networks), Mumbai, India",
        "meta": "2020 - 2022",
        "bullets": [
            "Developed and supported web and mobile features on a PLC-based platform and resolved "
            "UI, process-flow, and reporting defects across Android, iOS, and web.",
        ],
    },
    {
        "title": "Software Engineer",
        "org": "Techera IT Consultancy (L&T Technology Services), Mumbai, India",
        "meta": "2019 - 2020",
        "bullets": [
            "Tested mobile telecom features across LTE, GSM, VoWiFi, VoLTE, and 3G/4G and supported "
            "the Zebra Hawkeye Qualcomm baseline-upgrade project.",
        ],
    },
]

NOTIFICATION_PROJECT = {
    "name": "Distributed Event-Driven Notification System - RabbitMQ, Node.js",
    "bullets": [
        "Built a real-time notification service for web and mobile that cut duplicate notifications "
        "by 40% through idempotent message handling, with consumer retry strategies, dead-letter "
        "queues, and priority-based routing.",
    ],
}

# ---------------------------------------------------------------- AMINA Bank
AMINA_RESUME = {
    "filename": "Sagar_Jha_Resume_AMINA_Bank_Senior_AI_Engineer.pdf",
    "tagline": "Full-Stack Engineer, AI-Native - LLM Agents, Orchestration, RAG | Node.js - TypeScript - Python - PostgreSQL",
    "summary": (
        "Full-stack engineer with 6 years building production backend services and web applications on "
        "TypeScript, Node.js, and PostgreSQL, now working AI-first. Designed and shipped v1 of an LLM agent to "
        "pre-production - LLM orchestration, tool and workflow execution, and prompt and context management - "
        "and wrote the PRDs behind it. AI-native in how I work: I use LLMs daily across multiple providers "
        "(OpenAI, Claude, Grok) and work with RAG, embeddings, and prompt engineering. Financial-services "
        "background, having built authentication, RBAC, approval, and event-driven systems from scratch for "
        "supply-chain finance and lending products, with a focus on scale, reliability, and auditable data."
    ),
    "skills": [
        ("AI-Native", "LLM integration, agentic workflows (orchestration, tool use, memory), prompt engineering, "
                      "RAG and embeddings, multi-model providers (OpenAI, Claude, Grok), AI-assisted development"),
        ("Languages", "Python, TypeScript, JavaScript, SQL"),
        ("Backend", "Node.js, Express, NestJS, REST APIs, microservices, event-driven architecture, backend "
                    "architecture patterns"),
        ("Databases", "PostgreSQL, Redis, SQL, Sequelize, schema and data modeling, query optimization, indexing, "
                      "migrations"),
        ("Architecture & Practices", "System design, distributed systems, SOLID, OOP, Git and code review, CI/CD, "
                                     "testing, production monitoring and incident response"),
        ("Auth & Security", "Custom JWT (asymmetric keys), Argon2, OAuth / SSO, MFA, RBAC, session management, "
                            "VAPT remediation"),
        ("Cloud & Messaging", "AWS (Lambda, S3, Amplify, Cognito), RabbitMQ, Socket.IO, Firebase Cloud Messaging"),
        ("Frontend", "React, Next.js, Vite, Module Federation (microfrontends), Material UI, Ant Design, "
                     "Tailwind CSS, HTML5, CSS3"),
    ],
    "experience": [
        {
            "title": "Full-Stack Engineer (Backend & Platform)",
            "org": "SUCH AI, Mumbai, India",
            "meta": "November 2025 - Present",
            "bullets": [
                "Designed and shipped v1 of an LLM agent to pre-production - orchestration, tool and workflow "
                "execution, and prompt and context management - bringing an AI-native approach to enterprise "
                "automation, and wrote the PRDs behind it.",
                "Designed a 15+ table PostgreSQL schema for a legal document-lifecycle microservice with a "
                "JSONB-based state-machine trigger, an outbox pattern for reliable cross-service events, and "
                "deferred foreign keys for circular references.",
                "Built a transaction-safe distributed audit trail with audit mirroring, event queues, and "
                "idempotency, and owned services through production monitoring and incident response.",
                "Generalized the RBAC, approval, and notification platform I originally built into "
                "domain-agnostic services, now running across 15+ production products (15 web apps and 2 mobile "
                "apps) so teams ship features without rebuilding auth or workflows.",
                "Replaced vendor-locked Cognito auth with a custom authentication and authorization layer using "
                "Argon2 hashing, asymmetric public/private-key JWTs, and device fingerprinting; rolled SSO out to "
                "5+ products and addressed findings from VAPT security testing.",
            ],
        },
        {
            "title": "Senior Software Developer",
            "org": "Shapoorji Pallonji Finance (SPFPL), Mumbai, India",
            "meta": "July 2022 - November 2025",
            "bullets": [
                "Built the company's RBAC, multi-stage approval engine, and event-driven notification system from "
                "scratch on Node.js and PostgreSQL, with permission-driven dynamic UI rendering, forming the "
                "foundation later reused across the product ecosystem.",
                "Owned full-stack features end to end - React frontends through Node.js APIs and PostgreSQL data "
                "models - for supply-chain finance products.",
                "Delivered the authentication platform on AWS Cognito (MFA, SSO, concurrent-login detection, "
                "session management); fixed a Cognito custom-message Lambda race condition by dropping an external "
                "API call and resolving user identity via clientMetadata, cutting billed Lambda duration.",
                "Integrated my RBAC and approval engine into a separate team's struggling project end to end and "
                "had it live in 2 weeks, letting them ship features faster under stricter auth policies.",
            ],
        },
    ] + EDU_ROLES_TAIL,
    "projects": [NOTIFICATION_PROJECT],
}

AMINA_LETTER = {
    "filename": "Sagar_Jha_Cover_Letter_AMINA_Bank_Senior_AI_Engineer.pdf",
    "date": "9 August 2026",
    "addressee": ["Hiring Team", "AMINA Bank", "Mumbai, India"],
    "subject": "Application: Senior Artificial Intelligence Engineer, Mumbai",
    "body": [
        "I am writing to apply for the Senior Artificial Intelligence Engineer role in Mumbai. I am a full-stack "
        "engineer with six years on TypeScript, Node.js, and PostgreSQL, and over the past year I have moved from "
        "using AI tools to building with them: at SUCH AI I designed and shipped v1 of an LLM agent to "
        "pre-production, covering orchestration, tool and workflow execution, and prompt and context management, "
        "and wrote the PRDs that defined it.",
        "What draws me to AMINA is that AI here has to work inside a regulated bank. My background is financial "
        "services. At Shapoorji Pallonji Finance I built the RBAC layer, multi-stage approval engine, and "
        "event-driven notification system from scratch on Node.js and PostgreSQL for supply-chain finance "
        "products, and I have since replaced a vendor-locked authentication stack with a custom layer using "
        "Argon2, asymmetric-key JWTs, and device fingerprinting, including remediating VAPT findings.",
        "Agentic systems also need dependable data plumbing. I designed a 15+ table PostgreSQL schema with a "
        "JSONB state-machine trigger and an outbox pattern for cross-service events, and built a transaction-safe "
        "distributed audit trail with idempotency, which is the kind of traceability an AI system in banking "
        "needs. To be clear about scope, my AI work is LLM application engineering, including RAG, embeddings, "
        "and multi-model providers, rather than model training.",
        "I am based in Mumbai and would welcome the chance to discuss the role.",
    ],
}

# --------------------------------------------------------------------- ClanX
CLANX_RESUME = {
    "filename": "Sagar_Jha_Resume_ClanX_Senior_Lead_Software_Engineer.pdf",
    "tagline": "Senior Full-Stack Engineer - React / Next.js - Node.js / TypeScript - System Design & Platform Ownership",
    "summary": (
        "Full-stack engineer with 6 years shipping production web applications and backend services end to end on "
        "TypeScript, Node.js, and React/Next.js. Built authentication, RBAC, approval, and event-driven systems "
        "from scratch on Node.js and PostgreSQL that now run across 15+ live products, and ship customer-facing "
        "frontends as React microfrontends with Module Federation. Comfortable owning medium-to-large features "
        "from API and data model through frontend, driving cross-team platform adoption, and holding a bar on "
        "system design, code review, and clean, reviewed code."
    ),
    "skills": [
        ("Frontend", "React, Next.js, Vite, Module Federation (microfrontends), Material UI, Ant Design, "
                     "Tailwind CSS, HTML5, CSS3"),
        ("Backend", "Node.js, Express, NestJS, REST APIs, microservices, event-driven architecture, backend "
                    "architecture patterns"),
        ("Languages", "TypeScript, JavaScript, Python, SQL"),
        ("Databases", "PostgreSQL, Redis, SQL, Sequelize, schema and data modeling, query optimization, indexing, "
                      "migrations"),
        ("Architecture & Practices", "System design, distributed systems, SOLID, OOP, Git and code review, CI/CD, "
                                     "testing, production monitoring and incident response"),
        ("Cloud & Messaging", "AWS (Lambda, S3, Amplify, Cognito), RabbitMQ, Socket.IO, Firebase Cloud Messaging"),
        ("Auth & Security", "Custom JWT (asymmetric keys), Argon2, OAuth / SSO, MFA, RBAC, session management, "
                            "VAPT remediation"),
        ("AI-Native", "LLM integration, agentic workflows (orchestration, tool use, memory), prompt engineering, "
                      "RAG and embeddings, multi-model providers (OpenAI, Claude, Grok), AI-assisted development"),
    ],
    "experience": [
        {
            "title": "Full-Stack Engineer (Backend & Platform)",
            "org": "SUCH AI, Mumbai, India",
            "meta": "November 2025 - Present",
            "bullets": [
                "Generalized the RBAC, approval, and notification platform I originally built into "
                "domain-agnostic services, now running across 15+ production products (15 web apps and 2 mobile "
                "apps) so teams ship features without rebuilding auth or workflows.",
                "Replaced vendor-locked Cognito auth with a custom authentication and authorization layer using "
                "Argon2 hashing, asymmetric public/private-key JWTs, and device fingerprinting; rolled SSO out to "
                "5+ products and addressed findings from VAPT security testing.",
                "Designed a 15+ table PostgreSQL schema for a legal document-lifecycle microservice with a "
                "JSONB-based state-machine trigger, an outbox pattern for reliable cross-service events, and "
                "deferred foreign keys for circular references.",
                "Built a transaction-safe distributed audit trail with audit mirroring, event queues, and "
                "idempotency, and owned services through production monitoring and incident response.",
                "Designed and shipped v1 of an LLM agent to pre-production - orchestration, tool and workflow "
                "execution, and prompt and context management - and wrote the PRDs behind it.",
            ],
        },
        {
            "title": "Senior Software Developer",
            "org": "Shapoorji Pallonji Finance (SPFPL), Mumbai, India",
            "meta": "July 2022 - November 2025",
            "bullets": [
                "Owned full-stack features end to end - React frontends through Node.js APIs and PostgreSQL data "
                "models - and built customer-facing products as React microfrontends with Module Federation.",
                "Built the company's RBAC, multi-stage approval engine, and event-driven notification system from "
                "scratch on Node.js and PostgreSQL, with permission-driven dynamic UI rendering, forming the "
                "foundation later reused across the product ecosystem.",
                "Migrated 3 products off deprecated Create React App to Vite - roughly 4,000+ files each plus a "
                "shared UI component library - with no feature regressions.",
                "Integrated my RBAC and approval engine into a separate team's struggling project end to end and "
                "had it live in 2 weeks, letting them ship features faster under stricter auth policies.",
                "Delivered the authentication platform on AWS Cognito, covering MFA, SSO, concurrent-login "
                "detection, and session management.",
            ],
        },
    ] + EDU_ROLES_TAIL,
    "projects": [NOTIFICATION_PROJECT],
}

CLANX_LETTER = {
    "filename": "Sagar_Jha_Cover_Letter_ClanX_Senior_Lead_Software_Engineer.pdf",
    "date": "9 August 2026",
    "addressee": ["Hiring Team", "ClanX", "Mumbai Metropolitan Region, India"],
    "subject": "Application: Senior Lead Software Engineer, Mumbai",
    "body": [
        "I am writing to apply for the Senior Lead Software Engineer role in the Mumbai region. I am a full-stack "
        "engineer with six years on TypeScript, Node.js, and React/Next.js, and most of that time has been spent "
        "owning features end to end, from data model and API through to the frontend.",
        "The part of my work closest to a lead role is platform ownership. At Shapoorji Pallonji Finance I built "
        "the company's RBAC layer, multi-stage approval engine, and event-driven notification system from scratch "
        "on Node.js and PostgreSQL; at SUCH AI I generalized those into domain-agnostic services that now run "
        "across 15+ production products, so other teams ship features without rebuilding auth or workflows. I "
        "have also driven work that cuts across teams: integrating my RBAC and approval engine into another "
        "team's stalled project and getting it live in two weeks, and migrating three products off Create React "
        "App to Vite, roughly 4,000+ files each plus a shared component library, with no feature regressions.",
        "On the frontend I build customer-facing products as React microfrontends with Module Federation, and on "
        "the backend I work in Express and NestJS with PostgreSQL, Redis, and event-driven patterns. I am "
        "language-agnostic by preference and pick up new stacks quickly.",
        "I am Mumbai-based and would be glad to talk through the role in more detail.",
    ],
}

RESUMES = [AMINA_RESUME, CLANX_RESUME]
LETTERS = [AMINA_LETTER, CLANX_LETTER]
