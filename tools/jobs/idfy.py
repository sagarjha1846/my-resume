"""IDfy — Senior Software Engineer (Mumbai Metropolitan Region).

Emphasis: backend services, authentication/identity security, PostgreSQL data
modelling, event-driven and distributed systems.
"""

SLUG = "IDfy_Senior_Software_Engineer"

RESUME = {
    "tagline": "Senior Software Engineer  ·  Node.js · TypeScript · PostgreSQL · "
               "Authentication & RBAC · Distributed Systems",
    "summary": (
        "Backend-leaning full-stack engineer with 6 years building production services "
        "and web applications on Node.js, TypeScript, and PostgreSQL. Built "
        "authentication, RBAC, approval, and event-driven notification systems from "
        "scratch that now run across 15+ live products, including a custom "
        "authentication layer using Argon2 hashing, asymmetric-key JWTs, and device "
        "fingerprinting that replaced a vendor-locked provider and was hardened against "
        "VAPT findings. Comfortable owning a service end to end — schema and API through "
        "React frontend — including production monitoring and incident response."
    ),
    "skills": [
        ("Backend & Architecture",
         "Node.js, Express, NestJS, REST APIs, microservices, event-driven architecture, "
         "distributed systems, system design, backend architecture patterns"),
        ("Authentication & Security",
         "Custom JWT (asymmetric keys), Argon2, OAuth / SSO, MFA, RBAC, session "
         "management, device fingerprinting, VAPT remediation"),
        ("Databases",
         "PostgreSQL, Redis, SQL, Sequelize, schema and data modeling, query "
         "optimization, indexing, migrations"),
        ("Cloud & Messaging",
         "AWS (Lambda, S3, Amplify, Cognito), RabbitMQ, Socket.IO, Firebase Cloud "
         "Messaging"),
        ("Languages", "TypeScript, JavaScript, Python, SQL"),
        ("Frontend",
         "React, Next.js, Vite, Module Federation (microfrontends), Material UI, "
         "Ant Design, Tailwind CSS, HTML5, CSS3"),
        ("AI-Native",
         "LLM integration, agentic workflows (orchestration, tool use, memory), prompt "
         "engineering, RAG and embeddings, multi-model providers (OpenAI, Claude, Grok)"),
        ("Practices",
         "SOLID, OOP, Git and code review, CI/CD, testing, production monitoring and "
         "incident response"),
    ],
    "experience": [
        {
            "title": "Full-Stack Engineer (Backend & Platform)",
            "employer": "SUCH AI",
            "location": "Mumbai, India",
            "dates": "November 2025 – Present",
            "bullets": [
                "Replaced a vendor-locked Cognito authentication stack with a custom "
                "authentication and authorization layer built on Argon2 hashing, "
                "asymmetric public/private-key JWTs, and device fingerprinting; rolled "
                "SSO out to 5+ products and closed findings raised in VAPT security "
                "testing.",
                "Designed a 15+ table PostgreSQL schema for a legal document-lifecycle "
                "microservice, using a JSONB-based state-machine trigger, an outbox "
                "pattern for reliable cross-service events, and deferred foreign keys to "
                "model circular references.",
                "Built a transaction-safe distributed audit trail with audit mirroring, "
                "event queues, and idempotency, and carried the services through "
                "production monitoring and incident response.",
                "Generalized the RBAC, approval, and notification platform I originally "
                "built into domain-agnostic services now running across 15+ production "
                "products (15 web apps and 2 mobile apps), so teams ship features without "
                "rebuilding auth or workflows.",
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
                "Built the company's RBAC, multi-stage approval engine, and event-driven "
                "notification system from scratch on Node.js and PostgreSQL, with "
                "permission-driven dynamic UI rendering — the foundation later reused "
                "across the product ecosystem.",
                "Delivered the authentication platform on AWS Cognito with MFA, SSO, "
                "concurrent-login detection, and session management for supply chain "
                "finance products including LOS, CLM, and LMS.",
                "Fixed a Cognito custom-message Lambda race condition by dropping an "
                "external API call and resolving user identity via clientMetadata, "
                "cutting billed Lambda duration.",
                "Owned full-stack features end to end, from PostgreSQL data models and "
                "Node.js APIs through React frontends delivered as microfrontends with "
                "Module Federation.",
                "Integrated the RBAC and approval engine into a separate team's "
                "struggling project end to end and had it live in 2 weeks, letting them "
                "ship features under stricter auth policies.",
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
            "name": "OTP-based Multi-Factor Authentication Service",
            "stack": "Node.js, Redis",
            "bullets": [
                "Built a secure MFA service with session management, device "
                "fingerprinting, and concurrent-login detection, backed by token-based "
                "authentication with Redis caching for low-latency validation and "
                "resilience through retry logic and circuit breakers.",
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
        {
            "name": "Invoice Management & Approval Workflow System",
            "stack": "Node.js, PostgreSQL",
            "bullets": [
                "Architected a multi-tenant workflow system with RBAC and a PostgreSQL "
                "schema carrying auditing and approval hierarchies, integrated with "
                "third-party APIs for invoice reconciliation and status updates.",
            ],
        },
    ],
    "education": (
        "Bachelor of Engineering, Electronics — Vivekanand Education Society's Institute "
        "of Technology (VESIT), University of Mumbai, 2019"
    ),
}

LETTER = {
    "company": "IDfy",
    "role": "Senior Software Engineer",
    "salutation": "Dear Hiring Team,",
    "paragraphs": [
        "I am applying for the Senior Software Engineer role at IDfy in Mumbai. Most of "
        "my six years has gone into the parts of a product that identity and "
        "verification platforms depend on: authentication, authorization, and reliable "
        "event flow between services.",

        "At SUCH AI I replaced a vendor-locked Cognito setup with a custom "
        "authentication and authorization layer built on Argon2 hashing, "
        "asymmetric-key JWTs, and device fingerprinting, rolled SSO out to five or more "
        "products, and closed the findings from VAPT security testing. I also designed a "
        "15+ table PostgreSQL schema for a document-lifecycle microservice using a "
        "JSONB state-machine trigger and an outbox pattern for reliable cross-service "
        "events, and built a transaction-safe distributed audit trail with idempotency "
        "and event queues. Before that, at Shapoorji Pallonji Finance, I built the RBAC, "
        "multi-stage approval engine, and event-driven notification system from scratch "
        "on Node.js and PostgreSQL for supply chain finance products, and delivered the "
        "Cognito-based auth platform with MFA, SSO, and concurrent-login detection.",

        "IDfy's work in identity verification and fraud prevention sits squarely on the "
        "problems I have spent the last three years on, and I would like to bring that "
        "backend and security depth to your team. I am based in Mumbai and would welcome "
        "the chance to talk.",
    ],
}
