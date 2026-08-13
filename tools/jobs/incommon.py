"""InCommon (Incommon India) — Founding Engineer, Full Stack (Bengaluru).

Emphasis: 0-to-1 building, breadth across the stack, shipping v1 fast, writing
the spec as well as the code.
"""

SLUG = "InCommon_Founding_Engineer_Full_Stack"

RESUME = {
    "tagline": "Full-Stack Engineer  ·  0-to-1 Product Builder · Node.js · "
               "React/Next.js · PostgreSQL · LLM Agents",
    "summary": (
        "Full-stack engineer with 6 years building products from an empty repository to "
        "production. Built an RBAC, multi-stage approval engine, and event-driven "
        "notification system from scratch, then generalized them into services now "
        "running across 15+ live products; shipped v1 of an LLM agent to pre-production "
        "and wrote the PRDs behind it. Works across the whole stack — PostgreSQL schema "
        "and Node.js APIs through React/Next.js frontends — and takes services through "
        "production monitoring and incident response rather than handing them off."
    ),
    "skills": [
        ("Full-Stack Core",
         "TypeScript, JavaScript, Node.js, Express, NestJS, React, Next.js, Vite, "
         "REST APIs, PostgreSQL"),
        ("Product & Ownership",
         "Product requirement documents, system design, end-to-end feature ownership, "
         "Git and code review, CI/CD, testing, production monitoring and incident "
         "response"),
        ("AI-Native",
         "LLM integration, agentic workflows (orchestration, tool use, memory), prompt "
         "and context engineering, RAG and embeddings, multi-model providers (OpenAI, "
         "Claude, Grok), AI-assisted development"),
        ("Backend & Architecture",
         "Microservices, event-driven architecture, distributed systems, backend "
         "architecture patterns, SOLID, OOP"),
        ("Databases",
         "PostgreSQL, Redis, SQL, Sequelize, schema and data modeling, query "
         "optimization, indexing, migrations"),
        ("Auth & Security",
         "Custom JWT (asymmetric keys), Argon2, OAuth / SSO, MFA, RBAC, session "
         "management, VAPT remediation"),
        ("Frontend Detail",
         "Module Federation (microfrontends), Material UI, Ant Design, Tailwind CSS, "
         "HTML5, CSS3"),
        ("Cloud & Messaging",
         "AWS (Lambda, S3, Amplify, Cognito), RabbitMQ, Socket.IO, Firebase Cloud "
         "Messaging"),
    ],
    "experience": [
        {
            "title": "Full-Stack Engineer (Backend & Platform)",
            "employer": "SUCH AI",
            "location": "Mumbai, India",
            "dates": "November 2025 – Present",
            "bullets": [
                "Designed and shipped v1 of an LLM agent to pre-production — "
                "orchestration, tool and workflow execution, and prompt and context "
                "management — and wrote the PRDs behind it, defining the product as well "
                "as building it.",
                "Turned the RBAC, approval, and notification platform I had built into "
                "domain-agnostic services now running across 15+ production products "
                "(15 web apps and 2 mobile apps), so new products start with auth and "
                "workflows already solved.",
                "Designed a 15+ table PostgreSQL schema for a legal document-lifecycle "
                "microservice with a JSONB-based state-machine trigger, an outbox pattern "
                "for reliable cross-service events, and deferred foreign keys for "
                "circular references.",
                "Replaced vendor-locked Cognito auth with a custom authentication and "
                "authorization layer (Argon2 hashing, asymmetric-key JWTs, device "
                "fingerprinting), rolled SSO out to 5+ products, and closed VAPT "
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
                "Built the company's RBAC, multi-stage approval engine, and event-driven "
                "notification system from scratch on Node.js and PostgreSQL, with "
                "permission-driven dynamic UI rendering — the foundation later reused "
                "across the product ecosystem.",
                "Shipped fast under real constraints: integrated that RBAC and approval "
                "engine into a separate team's struggling project end to end and had it "
                "live in 2 weeks.",
                "Owned full-stack features end to end — React frontends, Node.js APIs, "
                "PostgreSQL data models — and built customer-facing products as React "
                "microfrontends with Module Federation.",
                "Delivered the authentication platform on AWS Cognito (MFA, SSO, "
                "concurrent-login detection, session management) and cut billed Lambda "
                "duration by resolving a custom-message race condition via "
                "clientMetadata instead of an external API call.",
                "Migrated 3 products off deprecated Create React App to Vite — roughly "
                "4,000+ files each plus a shared UI component library — with no feature "
                "regressions.",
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
                "across Android, iOS, and web.",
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
                "Architected a multi-tenant workflow system with RBAC and a PostgreSQL "
                "schema carrying auditing and approval hierarchies, integrated with "
                "third-party APIs for invoice reconciliation and status updates.",
            ],
        },
        {
            "name": "OTP-based Multi-Factor Authentication Service",
            "stack": "Node.js, Redis",
            "bullets": [
                "Built an MFA service with session management, device fingerprinting, "
                "concurrent-login detection, and Redis-cached token validation, with "
                "retry logic and circuit breakers for resilience.",
            ],
        },
    ],
    "education": (
        "Bachelor of Engineering, Electronics — Vivekanand Education Society's Institute "
        "of Technology (VESIT), University of Mumbai, 2019"
    ),
}

LETTER = {
    "company": "InCommon (Incommon India)",
    "role": "Founding Engineer (Full Stack)",
    "salutation": "Dear Hiring Team,",
    "paragraphs": [
        "I am applying for the Founding Engineer (Full Stack) role at InCommon. A "
        "founding role rewards people who can start from nothing, decide what to build, "
        "and get it in front of users — which is the shape most of my six years has "
        "taken.",

        "At Shapoorji Pallonji Finance I built the company's RBAC, multi-stage approval "
        "engine, and event-driven notification system from scratch on Node.js and "
        "PostgreSQL, and when another team's project was stuck I integrated it end to "
        "end and had them live in two weeks. At SUCH AI I generalized that work into "
        "domain-agnostic services now running across 15+ production products, replaced a "
        "vendor-locked Cognito stack with a custom Argon2 and asymmetric-key JWT auth "
        "layer, designed a 15+ table PostgreSQL schema with an outbox pattern for "
        "reliable events, and shipped v1 of an LLM agent to pre-production — "
        "orchestration, tool execution, prompt and context management — writing the PRDs "
        "myself.",

        "I am Mumbai-based and open to discussing how the Bengaluru role would work. I "
        "would welcome the chance to talk about what you are building and where a "
        "founding engineer would have the most leverage.",
    ],
}
