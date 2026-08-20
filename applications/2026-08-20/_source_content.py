# -*- coding: utf-8 -*-
# All content below is derived strictly from Sagar Jha's own resume documents in
# github.com/sagarjha1846/my-resume. No skills, employers, dates, metrics, projects,
# certifications or education have been invented.

CONTACT = {
    "name": "SAGAR JHA",
    "line1": "Mumbai, India  |  +91 88503 38145  |  sagar.jharavi@gmail.com",
    "line2": "linkedin.com/in/saagar-jha-b26840163  |  github.com/sagarjha1846",
}

# ---------------------------------------------------------------- experience pool
SUCHAI = {
    "company": "SUCH AI",
    "title": "Full-Stack Engineer (Backend & Platform)",
    "loc": "Mumbai, India",
    "dates": "November 2025 - Present",
}
SPFPL = {
    "company": "Shapoorji Pallonji Finance (SPFPL)",
    "title": "Senior Software Developer",
    "loc": "Mumbai, India",
    "dates": "July 2022 - November 2025",
}
PANGEA = {
    "company": "Pangea Tech",
    "title": "Software Developer",
    "loc": "Bangalore, India",
    "dates": "2022",
}
AVOTRIX = {
    "company": "Avotrix Technology (Sony Pictures Networks)",
    "title": "Software Engineer",
    "loc": "Mumbai, India",
    "dates": "2020 - 2022",
}
TECHERA = {
    "company": "Techera IT Consultancy (L&T Technology Services)",
    "title": "Software Engineer",
    "loc": "Mumbai, India",
    "dates": "2019 - 2020",
}

EDUCATION = ("Bachelor of Engineering, Electronics", "Vivekanand Education Society's Institute of Technology (VESIT), University of Mumbai", "2019")

# ================================================================= JOB 1: Ajackus SFSE
J1 = {
    "id": "ajackus_senior_full_stack_engineer",
    "company": "Ajackus",
    "role": "Senior Full Stack Engineer",
    "summary": (
        "Full-stack engineer with 6 years building production web applications and backend services end to end on "
        "TypeScript, Node.js, React and PostgreSQL. Built authentication, RBAC, approval and event-driven notification "
        "systems from scratch and generalised them into domain-agnostic services now running across 15+ live products. "
        "Comfortable owning medium-to-large features from data model and API through frontend, and picking up an "
        "unfamiliar codebase and shipping into it quickly - integrated an existing RBAC and approval engine into another "
        "team's project end to end and had it live in two weeks. Experience spans financial services and enterprise "
        "platform work, with a focus on scale, reliability and clean, reviewed code."
    ),
    "skills": [
        ("Backend", "Node.js, Express, NestJS, REST APIs, microservices, event-driven architecture, backend architecture patterns"),
        ("Frontend", "React, Next.js, Vite, Module Federation (microfrontends), Material UI, Ant Design, Tailwind CSS, HTML5, CSS3"),
        ("Languages", "TypeScript, JavaScript, Python, SQL"),
        ("Databases", "PostgreSQL, Redis, Sequelize, schema and data modeling, query optimization, indexing, migrations"),
        ("Architecture & Practices", "System design, distributed systems, SOLID, OOP, Git and code review, CI/CD, testing, production monitoring and incident response"),
        ("Auth & Security", "Custom JWT (asymmetric keys), Argon2, OAuth / SSO, MFA, RBAC, session management, VAPT remediation"),
        ("Cloud & Messaging", "AWS (Lambda, S3, Amplify, Cognito), RabbitMQ, Socket.IO, Firebase Cloud Messaging"),
        ("AI-Native", "LLM integration, agentic workflows (orchestration, tool use, memory), prompt engineering, RAG and embeddings, multi-model providers (OpenAI, Claude, Grok)"),
    ],
    "experience": [
        (SUCHAI, [
            "Generalised the RBAC, approval and notification platform originally built for one product line into domain-agnostic services, now running across 15+ production products (15 web apps and 2 mobile apps) so teams ship features without rebuilding auth or workflows.",
            "Replaced vendor-locked Cognito authentication with a custom authentication and authorization layer using Argon2 hashing, asymmetric public/private-key JWTs and device fingerprinting; rolled SSO out to 5+ products and closed findings from VAPT security testing.",
            "Designed a 15+ table PostgreSQL schema for a legal document-lifecycle microservice with a JSONB-based state-machine trigger, an outbox pattern for reliable cross-service events and deferred foreign keys for circular references.",
            "Built a transaction-safe distributed audit trail with audit mirroring, event queues and idempotency, and owned the services through production monitoring and incident response.",
            "Designed and shipped v1 of an LLM agent to pre-production - orchestration, tool and workflow execution, and prompt and context management - and wrote the PRDs behind it.",
        ]),
        (SPFPL, [
            "Built the company's RBAC, multi-stage approval engine and event-driven notification system from scratch on Node.js and PostgreSQL, with permission-driven dynamic UI rendering, forming the foundation later reused across the product ecosystem.",
            "Owned full-stack features end to end - React frontends through Node.js APIs and PostgreSQL data models - and built customer-facing products as React microfrontends with Module Federation.",
            "Integrated the RBAC and approval engine into a separate team's struggling project end to end and had it live in 2 weeks, letting them ship features faster under stricter auth policies.",
            "Delivered the authentication platform on AWS Cognito (MFA, SSO, concurrent-login detection, session management); fixed a Cognito custom-message Lambda race condition by dropping an external API call and resolving user identity via clientMetadata, cutting billed Lambda duration.",
            "Migrated 3 products off deprecated Create React App to Vite - roughly 4,000+ files each plus a shared UI component library - with no feature regressions.",
        ]),
        (PANGEA, [
            "Built full-stack features for the TuringXai data platform covering data processing, analysis and visualization, turning designs and wireframes into production React code.",
        ]),
        (AVOTRIX, [
            "Developed and supported web and mobile features on a PLC-based platform and resolved UI, process-flow and reporting defects across Android, iOS and web.",
        ]),
        (TECHERA, [
            "Tested mobile telecom features across LTE, GSM, VoWiFi, VoLTE and 3G/4G and supported the Zebra Hawkeye Qualcomm baseline-upgrade project.",
        ]),
    ],
    "projects": [
        ("Invoice Management & Approval Workflow System", "Node.js, PostgreSQL", [
            "Architected a multi-tenant workflow system with role-based access control.",
            "Designed a scalable PostgreSQL schema with auditing and approval hierarchies.",
            "Integrated third-party APIs for automated invoice reconciliation and status updates.",
        ]),
        ("Distributed Event-Driven Notification System", "RabbitMQ, Node.js", [
            "Built a real-time notification service for web and mobile that cut duplicate notifications by 40% through idempotent message handling.",
            "Designed consumer retry strategies, dead-letter queues and priority-based message routing.",
        ]),
    ],
    "cover": (
        "Dear Hiring Team,\n\n"
        "I am applying for the Senior Full Stack Engineer role at Ajackus in Mumbai. I am a Mumbai-based full-stack "
        "engineer with six years of production experience on Node.js, TypeScript, React and PostgreSQL, and the shape of "
        "the work at Ajackus - embedded engineering teams delivering across FinTech, PropTech and Healthcare - matches how "
        "I have actually worked.\n\n"
        "Most of my career has been spent owning features end to end rather than sitting on one side of the stack. At "
        "Shapoorji Pallonji Finance I built the RBAC layer, a multi-stage approval engine and an event-driven notification "
        "system from scratch on Node.js and PostgreSQL, and delivered the React frontends on top of them as microfrontends "
        "with Module Federation. At SUCH AI I generalised that platform into domain-agnostic services that now run across "
        "15+ production products, and replaced a vendor-locked authentication stack with a custom layer using Argon2 and "
        "asymmetric-key JWTs, including closing VAPT findings.\n\n"
        "The part I expect to matter most to a client-facing engineering firm is speed into unfamiliar code: I integrated "
        "my RBAC and approval engine into another team's project end to end and had it live in two weeks. I would welcome "
        "the chance to discuss the role.\n\n"
        "Sincerely,\nSagar Jha"
    ),
}

# ================================================================= JOB 2: Ajackus MERN
J2 = {
    "id": "ajackus_senior_mern_stack_developer",
    "company": "Ajackus",
    "role": "Senior MERN Stack Developer",
    "summary": (
        "MERN-stack developer with 6 years shipping production web applications on React, Node.js and Express, backed by "
        "deep relational data modeling in PostgreSQL and working knowledge of MongoDB. Strong on the API layer - REST "
        "services, authentication and authorization, session management and event-driven messaging - and equally at home "
        "in the React layer, where I have built customer-facing products as microfrontends, maintained a shared component "
        "library and migrated three products off Create React App to Vite without feature regressions. Used to translating "
        "designs and wireframes into production code and reviewing it back to a clean standard."
    ),
    "skills": [
        ("MERN Stack", "MongoDB, Express, React, Node.js"),
        ("Frontend", "React, Next.js, Vite, Module Federation (microfrontends), Material UI, Ant Design, Tailwind CSS, HTML5, CSS3"),
        ("Backend & APIs", "Node.js, Express, NestJS, REST APIs, microservices, event-driven architecture"),
        ("Languages", "JavaScript, TypeScript, Python, SQL"),
        ("Databases", "MongoDB, PostgreSQL, Redis, Sequelize, schema and data modeling, query optimization, indexing, migrations"),
        ("Auth & Security", "Custom JWT (asymmetric keys), Argon2, OAuth / SSO, MFA, RBAC, session management, VAPT remediation"),
        ("Cloud & Messaging", "AWS (Lambda, S3, Amplify, Cognito), RabbitMQ, Socket.IO, Firebase Cloud Messaging"),
        ("Practices", "System design, SOLID, OOP, Git and code review, CI/CD, testing, production monitoring and incident response"),
    ],
    "experience": [
        (SUCHAI, [
            "Own backend and platform services on Node.js and PostgreSQL that are consumed by 15+ production products - 15 web apps and 2 mobile apps - after generalising an existing RBAC, approval and notification platform into domain-agnostic services.",
            "Rebuilt authentication and authorization in-house to replace a vendor-locked provider, using Argon2 password hashing, asymmetric public/private-key JWTs and device fingerprinting, and rolled SSO out to 5+ products.",
            "Modeled a 15+ table PostgreSQL schema for a document-lifecycle microservice, using a JSONB-based state-machine trigger, an outbox pattern for reliable cross-service events and deferred foreign keys for circular references.",
            "Added a transaction-safe distributed audit trail with audit mirroring, event queues and idempotency, and support the services in production through monitoring and incident response.",
            "Shipped v1 of an LLM agent to pre-production covering orchestration, tool and workflow execution and prompt and context management.",
        ]),
        (SPFPL, [
            "Delivered full-stack features end to end - React frontends through Node.js and Express APIs to the PostgreSQL data model - and built customer-facing products as React microfrontends with Module Federation.",
            "Wrote the company's RBAC layer, multi-stage approval engine and event-driven notification system from scratch on Node.js and PostgreSQL, including permission-driven dynamic UI rendering in React.",
            "Migrated 3 products off deprecated Create React App to Vite - roughly 4,000+ files each plus a shared UI component library - with no feature regressions.",
            "Built the authentication platform on AWS Cognito with MFA, SSO, concurrent-login detection and session management, and fixed a custom-message Lambda race condition by resolving user identity via clientMetadata instead of an external API call, cutting billed Lambda duration.",
            "Integrated the RBAC and approval engine into another team's project end to end and had it live in 2 weeks.",
        ]),
        (PANGEA, [
            "Built full-stack features for the TuringXai data platform covering data processing, analysis and visualization, turning designs and wireframes into production React code.",
        ]),
        (AVOTRIX, [
            "Developed and supported web and mobile features on a PLC-based platform and resolved UI, process-flow and reporting defects across Android, iOS and web.",
        ]),
        (TECHERA, [
            "Tested mobile telecom features across LTE, GSM, VoWiFi, VoLTE and 3G/4G and supported the Zebra Hawkeye Qualcomm baseline-upgrade project.",
        ]),
    ],
    "projects": [
        ("Distributed Event-Driven Notification System", "RabbitMQ, Node.js", [
            "Built a real-time notification service for web and mobile that cut duplicate notifications by 40% through idempotent message handling.",
            "Designed consumer retry strategies, dead-letter queues and priority-based message routing.",
        ]),
        ("OTP-Based Multi-Factor Authentication Service", "Node.js, Redis", [
            "Built a secure MFA service with session management, device fingerprinting and concurrent-login detection.",
            "Designed token-based authentication with Redis caching for low-latency validation, plus retry logic and circuit breakers.",
        ]),
    ],
    "cover": (
        "Dear Hiring Team,\n\n"
        "I would like to be considered for the Senior MERN Stack Developer role at Ajackus in Mumbai. I have six years of "
        "production experience on React, Node.js and Express, and I live in Mumbai, so the location works without any "
        "relocation.\n\n"
        "My day-to-day has been the full MERN shape of work: Express and Node.js APIs behind React frontends, with the "
        "authentication, authorization and session layers built rather than bolted on. At Shapoorji Pallonji Finance I "
        "wrote the RBAC layer, a multi-stage approval engine and an event-driven notification system from scratch, and "
        "delivered the React side as microfrontends with Module Federation. I also migrated three products off Create "
        "React App to Vite - roughly 4,000 files each plus a shared component library - without feature regressions, which "
        "is the kind of maintenance work a delivery-focused team usually needs someone to own.\n\n"
        "One thing worth being straight about: my deepest database work is in PostgreSQL rather than MongoDB, though I "
        "have worked with MongoDB and the modeling instincts carry over. If that fits how your teams are staffed, I would "
        "be glad to talk further.\n\n"
        "Sincerely,\nSagar Jha"
    ),
}

# ================================================================= JOB 3: Rostrum Grand
J3 = {
    "id": "rostrum_grand_senior_full_stack_developer",
    "company": "Rostrum Grand",
    "role": "Senior Full-Stack Developer",
    "summary": (
        "Full-stack engineer with 6 years in financial services and enterprise platform software, three of them building "
        "products at Shapoorji Pallonji Finance. Specialises in the parts of a financial application that have to be "
        "correct: multi-stage approval engines, role-based access control, transaction-safe audit trails, and PostgreSQL "
        "data models with auditing and approval hierarchies. Builds on Node.js, TypeScript, React and PostgreSQL, and has "
        "taken authentication and authorization end to end including MFA, SSO and remediation of VAPT security findings. "
        "Mumbai-based, and used to owning a feature from schema through API to the screen."
    ),
    "skills": [
        ("Financial & Workflow Systems", "Multi-stage approval engines, RBAC, audit trails, document lifecycle, reconciliation workflows"),
        ("Backend", "Node.js, Express, NestJS, REST APIs, microservices, event-driven architecture, backend architecture patterns"),
        ("Databases", "PostgreSQL, Redis, Sequelize, schema and data modeling, query optimization, indexing, migrations"),
        ("Auth & Security", "Custom JWT (asymmetric keys), Argon2, OAuth / SSO, MFA, RBAC, session management, VAPT remediation"),
        ("Frontend", "React, Next.js, Vite, Module Federation (microfrontends), Material UI, Ant Design, Tailwind CSS"),
        ("Languages", "TypeScript, JavaScript, Python, SQL"),
        ("Cloud & Messaging", "AWS (Lambda, S3, Amplify, Cognito), RabbitMQ, Socket.IO, Firebase Cloud Messaging"),
        ("Practices", "System design, distributed systems, SOLID, OOP, code review, CI/CD, testing, production monitoring and incident response"),
    ],
    "experience": [
        (SPFPL, [
            "Built the company's RBAC layer, multi-stage approval engine and event-driven notification system from scratch on Node.js and PostgreSQL, with permission-driven dynamic UI rendering - the foundation later reused across the wider product ecosystem.",
            "Owned full-stack features end to end for financial products - React frontends through Node.js APIs and PostgreSQL data models - and delivered customer-facing products as React microfrontends with Module Federation.",
            "Delivered the authentication platform on AWS Cognito with MFA, SSO, concurrent-login detection and session management, meeting the access-control expectations of a regulated finance environment.",
            "Diagnosed and fixed a Cognito custom-message Lambda race condition by dropping an external API call and resolving user identity via clientMetadata, cutting billed Lambda duration.",
            "Migrated 3 products off deprecated Create React App to Vite - roughly 4,000+ files each plus a shared UI component library - with no feature regressions.",
            "Integrated the RBAC and approval engine into a separate team's struggling project end to end and had it live in 2 weeks, letting them ship under stricter auth policies.",
        ]),
        (SUCHAI, [
            "Designed a 15+ table PostgreSQL schema for a legal document-lifecycle microservice with a JSONB-based state-machine trigger, an outbox pattern for reliable cross-service events and deferred foreign keys for circular references.",
            "Built a transaction-safe distributed audit trail with audit mirroring, event queues and idempotency, and owned the services through production monitoring and incident response.",
            "Replaced vendor-locked Cognito authentication with a custom authentication and authorization layer using Argon2 hashing, asymmetric public/private-key JWTs and device fingerprinting; rolled SSO out to 5+ products and closed VAPT findings.",
            "Generalised the RBAC, approval and notification platform into domain-agnostic services now running across 15+ production products (15 web apps and 2 mobile apps).",
            "Designed and shipped v1 of an LLM agent to pre-production covering orchestration, tool and workflow execution and prompt and context management, and wrote the PRDs behind it.",
        ]),
        (PANGEA, [
            "Built full-stack features for the TuringXai data platform covering data processing, analysis and visualization, turning designs and wireframes into production React code.",
        ]),
        (AVOTRIX, [
            "Developed and supported web and mobile features on a PLC-based platform and resolved UI, process-flow and reporting defects across Android, iOS and web.",
        ]),
        (TECHERA, [
            "Tested mobile telecom features across LTE, GSM, VoWiFi, VoLTE and 3G/4G and supported the Zebra Hawkeye Qualcomm baseline-upgrade project.",
        ]),
    ],
    "projects": [
        ("Invoice Management & Approval Workflow System", "Node.js, PostgreSQL", [
            "Architected a multi-tenant workflow system with role-based access control.",
            "Designed a scalable PostgreSQL schema with auditing and approval hierarchies.",
            "Integrated third-party APIs for automated invoice reconciliation and status updates.",
        ]),
        ("OTP-Based Multi-Factor Authentication Service", "Node.js, Redis", [
            "Built a secure MFA service with session management, device fingerprinting and concurrent-login detection.",
            "Designed token-based authentication with Redis caching for low-latency validation, plus retry logic and circuit breakers.",
        ]),
    ],
    "cover": (
        "Dear Hiring Team,\n\n"
        "I am writing about the Senior Full-Stack Developer position at Rostrum Grand in Mumbai. Rostrum Grand works on "
        "the analysis, due diligence and structuring side of private and secondary markets, and that is the kind of "
        "software I have spent most of my career on - financial applications where the workflow, the permissions and the "
        "audit trail are the product.\n\n"
        "At Shapoorji Pallonji Finance I built the RBAC layer, a multi-stage approval engine and an event-driven "
        "notification system from scratch on Node.js and PostgreSQL, with permission-driven dynamic UI rendering in React, "
        "and delivered the authentication platform with MFA, SSO and concurrent-login detection. At SUCH AI I designed a "
        "15+ table PostgreSQL schema for a document-lifecycle microservice using a JSONB state-machine trigger and an "
        "outbox pattern for reliable cross-service events, and built a transaction-safe distributed audit trail with "
        "idempotency guarantees. I also replaced a vendor-locked authentication stack with a custom layer using Argon2 and "
        "asymmetric-key JWTs, and closed the findings from VAPT security testing.\n\n"
        "Multi-party approvals, structured records and defensible history are recurring problems in investment products, "
        "and they are the ones I have built for. I would be glad to discuss the role in more detail.\n\n"
        "Sincerely,\nSagar Jha"
    ),
}

# ================================================================= JOB 4: Cimpress FE
J4 = {
    "id": "cimpress_front_end_developer",
    "company": "Cimpress",
    "role": "Front End Developer",
    "summary": (
        "Frontend-focused engineer with 6 years building production React applications in TypeScript, including "
        "customer-facing products delivered as microfrontends with Module Federation and a shared UI component library "
        "used across teams. Comfortable across React, Next.js, Vite, Material UI, Ant Design and Tailwind CSS, and "
        "experienced in the maintenance side of a large frontend estate - migrated three products off deprecated Create "
        "React App to Vite, roughly 4,000+ files each, with no feature regressions. Backed by full-stack Node.js and "
        "PostgreSQL experience, so API contracts and data shapes are negotiated rather than assumed. Available for remote "
        "work from Mumbai."
    ),
    "skills": [
        ("Frontend", "React, Next.js, Vite, Module Federation (microfrontends), Material UI, Ant Design, Tailwind CSS, HTML5, CSS3"),
        ("Languages", "TypeScript, JavaScript, SQL, Python"),
        ("UI Engineering", "Shared component libraries, permission-driven dynamic UI rendering, design-to-code implementation, cross-browser and mobile defect resolution, build tooling and migration"),
        ("Realtime & Messaging", "Socket.IO, Firebase Cloud Messaging, RabbitMQ"),
        ("Backend (working knowledge)", "Node.js, Express, NestJS, REST APIs, microservices, event-driven architecture"),
        ("Databases", "PostgreSQL, Redis, Sequelize"),
        ("Auth & Security", "OAuth / SSO, MFA, RBAC, session management, custom JWT"),
        ("Practices", "Git and code review, CI/CD, testing, production monitoring and incident response, SOLID, OOP"),
    ],
    "experience": [
        (SPFPL, [
            "Built customer-facing products as React microfrontends with Module Federation, letting independently developed applications compose into one experience.",
            "Migrated 3 products off deprecated Create React App to Vite - roughly 4,000+ files each plus a shared UI component library - with no feature regressions.",
            "Implemented permission-driven dynamic UI rendering on top of the RBAC layer, so screens and controls adapt to a user's role without per-screen branching.",
            "Owned features end to end from React frontend through Node.js APIs and PostgreSQL data models, which kept UI work unblocked by backend contracts.",
            "Delivered the authentication experience on AWS Cognito including MFA, SSO, concurrent-login detection and session management.",
        ]),
        (SUCHAI, [
            "Build and maintain platform services consumed by 15+ production products - 15 web apps and 2 mobile apps - after generalising an RBAC, approval and notification platform into domain-agnostic services.",
            "Replaced vendor-locked Cognito authentication with a custom authentication and authorization layer using Argon2 hashing, asymmetric public/private-key JWTs and device fingerprinting, and rolled SSO out to 5+ products.",
            "Own services through production monitoring and incident response, including a transaction-safe distributed audit trail with idempotency.",
            "Shipped v1 of an LLM agent to pre-production covering orchestration, tool and workflow execution and prompt and context management.",
        ]),
        (PANGEA, [
            "Turned intricate designs and wireframes into production React code for the TuringXai data platform, covering data processing, analysis and visualization views.",
        ]),
        (AVOTRIX, [
            "Developed and supported web and mobile features on a PLC-based platform and resolved UI, process-flow and reporting defects across Android, iOS and web browsers.",
        ]),
        (TECHERA, [
            "Tested mobile telecom features across LTE, GSM, VoWiFi, VoLTE and 3G/4G and supported the Zebra Hawkeye Qualcomm baseline-upgrade project.",
        ]),
    ],
    "projects": [
        ("Distributed Event-Driven Notification System", "RabbitMQ, Node.js", [
            "Built a real-time notification service delivering to web and mobile clients, cutting duplicate notifications by 40% through idempotent message handling.",
            "Designed consumer retry strategies, dead-letter queues and priority-based message routing.",
        ]),
    ],
    "cover": (
        "Dear Hiring Team,\n\n"
        "I am applying for the remote Front End Developer role at Cimpress. High-performance e-commerce front ends live "
        "or die on how well a large React estate is structured and maintained, and that is where most of my frontend work "
        "has been.\n\n"
        "At Shapoorji Pallonji Finance I built customer-facing products as React microfrontends using Module Federation, "
        "so independently developed applications composed into a single experience, and I maintained the shared UI "
        "component library behind them. I also migrated three products off the deprecated Create React App to Vite - "
        "roughly 4,000 files each plus that shared library - with no feature regressions. On top of the RBAC layer I "
        "implemented permission-driven dynamic UI rendering, so screens adapt to a user's role rather than branching per "
        "screen. Earlier, at Pangea Tech, I turned detailed designs and wireframes into production React code for a data "
        "platform, and at Avotrix I resolved UI and process-flow defects across Android, iOS and web browsers.\n\n"
        "I work in TypeScript with React, Next.js, Vite, Material UI, Ant Design and Tailwind CSS, and my Node.js "
        "background means I can negotiate API contracts rather than wait on them. I would welcome a conversation.\n\n"
        "Sincerely,\nSagar Jha"
    ),
}

# ================================================================= JOB 5: OpenFX
J5 = {
    "id": "openfx_full_stack_developer",
    "company": "OpenFX",
    "role": "Full Stack Developer",
    "summary": (
        "Full-stack engineer with 6 years in financial services and enterprise platform software, building on Node.js, "
        "TypeScript, React and PostgreSQL. Work has centred on the correctness-critical parts of a financial system: "
        "idempotent message handling, an outbox pattern for reliable cross-service events, transaction-safe distributed "
        "audit trails, and PostgreSQL schemas with state-machine driven lifecycles. Took authentication and authorization "
        "end to end - custom Argon2 and asymmetric-key JWT auth, SSO across 5+ products, MFA and VAPT remediation. "
        "Comfortable owning a feature from data model and API through the React frontend."
    ),
    "skills": [
        ("Backend", "Node.js, Express, NestJS, REST APIs, microservices, event-driven architecture, backend architecture patterns"),
        ("Reliability & Data Integrity", "Idempotency, outbox pattern, distributed audit trails, dead-letter queues, retry strategies, circuit breakers, transaction safety"),
        ("Databases", "PostgreSQL, Redis, Sequelize, schema and data modeling, query optimization, indexing, migrations"),
        ("Auth & Security", "Custom JWT (asymmetric keys), Argon2, OAuth / SSO, MFA, RBAC, session management, VAPT remediation"),
        ("Frontend", "React, Next.js, Vite, Module Federation (microfrontends), Material UI, Ant Design, Tailwind CSS"),
        ("Languages", "TypeScript, JavaScript, Python, SQL"),
        ("Cloud & Messaging", "AWS (Lambda, S3, Amplify, Cognito), RabbitMQ, Socket.IO, Firebase Cloud Messaging"),
        ("Practices", "System design, distributed systems, SOLID, OOP, code review, CI/CD, testing, production monitoring and incident response"),
    ],
    "experience": [
        (SUCHAI, [
            "Built a transaction-safe distributed audit trail with audit mirroring, event queues and idempotency, and owned the services through production monitoring and incident response.",
            "Designed a 15+ table PostgreSQL schema for a legal document-lifecycle microservice with a JSONB-based state-machine trigger, an outbox pattern for reliable cross-service events and deferred foreign keys for circular references.",
            "Replaced vendor-locked Cognito authentication with a custom authentication and authorization layer using Argon2 hashing, asymmetric public/private-key JWTs and device fingerprinting; rolled SSO out to 5+ products and closed findings from VAPT security testing.",
            "Generalised the RBAC, approval and notification platform into domain-agnostic services now running across 15+ production products (15 web apps and 2 mobile apps).",
            "Designed and shipped v1 of an LLM agent to pre-production - orchestration, tool and workflow execution, prompt and context management - and wrote the PRDs behind it.",
        ]),
        (SPFPL, [
            "Built the RBAC layer, multi-stage approval engine and event-driven notification system from scratch on Node.js and PostgreSQL for financial products in the supply chain finance domain.",
            "Owned full-stack features end to end - React frontends through Node.js APIs and PostgreSQL data models - and built customer-facing products as React microfrontends with Module Federation.",
            "Delivered the authentication platform on AWS Cognito with MFA, SSO, concurrent-login detection and session management.",
            "Fixed a Cognito custom-message Lambda race condition by dropping an external API call and resolving user identity via clientMetadata, cutting billed Lambda duration.",
            "Migrated 3 products off deprecated Create React App to Vite - roughly 4,000+ files each plus a shared UI component library - with no feature regressions.",
        ]),
        (PANGEA, [
            "Built full-stack features for the TuringXai data platform covering data processing, analysis and visualization, turning designs and wireframes into production React code.",
        ]),
        (AVOTRIX, [
            "Developed and supported web and mobile features on a PLC-based platform and resolved UI, process-flow and reporting defects across Android, iOS and web.",
        ]),
        (TECHERA, [
            "Tested mobile telecom features across LTE, GSM, VoWiFi, VoLTE and 3G/4G and supported the Zebra Hawkeye Qualcomm baseline-upgrade project.",
        ]),
    ],
    "projects": [
        ("Distributed Event-Driven Notification System", "RabbitMQ, Node.js", [
            "Built a real-time notification service for web and mobile that cut duplicate notifications by 40% through idempotent message handling.",
            "Designed consumer retry strategies, dead-letter queues and priority-based message routing.",
        ]),
        ("Invoice Management & Approval Workflow System", "Node.js, PostgreSQL", [
            "Architected a multi-tenant workflow system with role-based access control.",
            "Designed a scalable PostgreSQL schema with auditing and approval hierarchies.",
            "Integrated third-party APIs for automated invoice reconciliation and status updates.",
        ]),
    ],
    "cover": (
        "Dear Hiring Team,\n\n"
        "I am writing about the Full Stack Developer role at OpenFX. Cross-border FX payment infrastructure and "
        "yield-generating products are unforgiving about correctness, and that is the part of engineering I have spent the "
        "last few years on.\n\n"
        "At SUCH AI I built a transaction-safe distributed audit trail with audit mirroring, event queues and idempotency, "
        "and designed a 15+ table PostgreSQL schema for a document-lifecycle microservice using a JSONB state-machine "
        "trigger and an outbox pattern for reliable cross-service events. I also replaced a vendor-locked authentication "
        "stack with a custom layer using Argon2 hashing and asymmetric-key JWTs, rolled SSO to 5+ products and closed VAPT "
        "findings. Before that, at Shapoorji Pallonji Finance, I built the RBAC layer, a multi-stage approval engine and "
        "an event-driven notification system from scratch on Node.js and PostgreSQL for supply chain finance products, and "
        "delivered the React frontends on top of them.\n\n"
        "I have not worked on FX rails or ledgers specifically, so that would be new ground - but idempotency, reliable "
        "event delivery and auditable state transitions are exactly what I have been building. I am Mumbai-based and open "
        "to discussing the Bangalore requirement. I would welcome a conversation.\n\n"
        "Sincerely,\nSagar Jha"
    ),
}

JOBS = [J1, J2, J3, J4, J5]
