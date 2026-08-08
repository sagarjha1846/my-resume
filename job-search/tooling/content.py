# -*- coding: utf-8 -*-
"""Tailored resume + cover letter content. Every fact traces to the source resume
(SA1135_1_7932.pdf). Nothing invented: no new employers, dates, metrics, tools or claims."""
import os
from build_docs import build_resume, build_cover

OUT = os.path.dirname(os.path.abspath(__file__)) + "/out"
os.makedirs(OUT, exist_ok=True)

EDU = ("Bachelor of Engineering, Electronics | Vivekanand Education Society's Institute of "
       "Technology (VESIT), University of Mumbai | 2019")

DATE = "8 August 2026"

# ---------------------------------------------------------------- 1. RWS GROUP
build_resume(
    f"{OUT}/Sagar_Jha_Resume_RWS_React_Node_Claude_AI_Developer.pdf",
    "React | Node.js | TypeScript | LLM & Agentic Systems",
    "Full-stack engineer with 6 years building production web applications on React, Next.js and "
    "Node.js, now working AI-native day to day. Designed and shipped v1 of an LLM agent to "
    "pre-production - orchestration, tool and workflow execution, and prompt and context "
    "management - and wrote the PRDs behind it. Integrates multiple model providers including "
    "Claude and OpenAI, and works with RAG and embeddings on top of Node.js and PostgreSQL "
    "services that run across 15+ live products. Comfortable owning a feature from React "
    "interface through API and data model.",
    [
        ("AI & LLM", "LLM integration, agentic workflows (orchestration, tool use, memory), prompt "
                     "engineering, RAG and embeddings, multi-model providers (Claude, OpenAI, Grok), "
                     "AI-assisted development"),
        ("Frontend", "React, Next.js, Vite, Module Federation (microfrontends), Material UI, "
                     "Ant Design, Tailwind CSS, HTML5, CSS3"),
        ("Backend", "Node.js, Express, NestJS, REST APIs, microservices, event-driven architecture, "
                    "backend architecture patterns"),
        ("Languages", "TypeScript, JavaScript, Python, SQL"),
        ("Databases", "PostgreSQL, Redis, Sequelize, schema and data modeling, query optimization, "
                      "indexing, migrations"),
        ("Cloud & Messaging", "AWS (Lambda, S3, Amplify, Cognito), RabbitMQ, Socket.IO, "
                              "Firebase Cloud Messaging"),
        ("Practices", "System design, distributed systems, SOLID, OOP, Git and code review, CI/CD, "
                      "testing, production monitoring and incident response"),
        ("Auth & Security", "Custom JWT (asymmetric keys), Argon2, OAuth / SSO, MFA, RBAC, "
                            "session management, VAPT remediation"),
    ],
    [
        {"title": "Full-Stack Engineer (Backend & Platform)", "company": "SUCH AI",
         "dates": "November 2025 - Present", "location": "Mumbai, India", "bullets": [
            "Designed and shipped v1 of an LLM agent to pre-production - LLM orchestration, tool and "
            "workflow execution, and prompt and context management - bringing an AI-native approach "
            "to enterprise automation, and wrote the PRDs behind it.",
            "Generalized the RBAC, approval and notification platform I originally built into "
            "domain-agnostic services now running across 15+ production products (15 web apps and 2 "
            "mobile apps), so product teams ship features without rebuilding auth or workflows.",
            "Modeled a 15+ table PostgreSQL schema for a legal document-lifecycle microservice using "
            "a JSONB-based state-machine trigger, an outbox pattern for reliable cross-service "
            "events, and deferred foreign keys for circular references.",
            "Replaced vendor-locked Cognito authentication with a custom authentication and "
            "authorization layer built on Argon2 hashing, asymmetric public/private-key JWTs and "
            "device fingerprinting; rolled SSO out to 5+ products and closed VAPT findings.",
            "Built a transaction-safe distributed audit trail with audit mirroring, event queues and "
            "idempotency, and owned the services through production monitoring and incident response.",
         ]},
        {"title": "Senior Software Developer", "company": "Shapoorji Pallonji Finance (SPFPL)",
         "dates": "July 2022 - November 2025", "location": "Mumbai, India", "bullets": [
            "Built customer-facing products as React microfrontends with Module Federation, and owned "
            "features end to end from the React interface through Node.js APIs and PostgreSQL data "
            "models.",
            "Migrated 3 products off deprecated Create React App to Vite - roughly 4,000+ files each "
            "plus a shared UI component library - with no feature regressions.",
            "Built the company's RBAC, multi-stage approval engine and event-driven notification "
            "system from scratch on Node.js and PostgreSQL, with permission-driven dynamic UI "
            "rendering, forming the foundation later reused across the product ecosystem.",
            "Delivered the authentication platform on AWS Cognito covering MFA, SSO, concurrent-login "
            "detection and session management; removed an external API call from a Cognito "
            "custom-message Lambda and resolved user identity via clientMetadata, fixing a race "
            "condition and cutting billed Lambda duration.",
            "Integrated the RBAC and approval engine into a separate team's struggling project end to "
            "end and had it live in 2 weeks, letting them ship faster under stricter auth policies.",
         ]},
        {"title": "Software Developer", "company": "Pangea Tech", "dates": "2022",
         "location": "Bangalore, India", "bullets": [
            "Built full-stack features for the TuringXai data platform covering data processing, "
            "analysis and visualization, turning designs and wireframes into production React code.",
         ]},
        {"title": "Software Engineer", "company": "Avotrix Technology (Sony Pictures Networks)",
         "dates": "2020 - 2022", "location": "Mumbai, India", "bullets": [
            "Developed and supported web and mobile features on a PLC-based platform and resolved UI, "
            "process-flow and reporting defects across Android, iOS and web.",
         ]},
        {"title": "Software Engineer", "company": "Techera IT Consultancy (L&T Technology Services)",
         "dates": "2019 - 2020", "location": "Mumbai, India", "bullets": [
            "Tested mobile telecom features across LTE, GSM, VoWiFi, VoLTE and 3G/4G and supported "
            "the Zebra Hawkeye Qualcomm baseline-upgrade project.",
         ]},
    ],
    [{"name": "Distributed Event-Driven Notification System", "tech": "RabbitMQ, Node.js", "bullets": [
        "Built a real-time notification service for web and mobile that cut duplicate notifications "
        "by 40% through idempotent message handling, with consumer retry strategies, dead-letter "
        "queues and priority-based routing.",
    ]}],
    EDU,
)

build_cover(
    f"{OUT}/Sagar_Jha_CoverLetter_RWS_React_Node_Claude_AI_Developer.pdf",
    DATE,
    "Hiring Team\nRWS Group\nMumbai Metropolitan Region, India",
    "Re: React - Node - Claude AI Developer",
    [
        "I am writing to apply for the React - Node - Claude AI Developer role in Mumbai. The "
        "combination in the title is close to what I do now: React and Node.js on TypeScript, with "
        "Claude and other model providers wired into real product work rather than kept to the side.",

        "I have six years building production web applications end to end. At SUCH AI I designed and "
        "shipped v1 of an LLM agent to pre-production, covering orchestration, tool and workflow "
        "execution, and prompt and context management, and I wrote the PRDs behind it. Alongside "
        "that I work with RAG and embeddings and integrate multiple model providers including Claude "
        "and OpenAI. The services underneath are mine too: I generalized an RBAC, approval and "
        "notification platform into domain-agnostic Node.js and PostgreSQL services now running "
        "across 15+ production products.",

        "On the frontend I built customer-facing products as React microfrontends with Module "
        "Federation at Shapoorji Pallonji Finance, and migrated three products off Create React App "
        "to Vite with no feature regressions. That mix of frontend depth, Node.js backend ownership "
        "and hands-on LLM work is exactly what this role asks for.",

        "RWS works at the intersection of language, content and technology, which is where "
        "well-built LLM systems earn their keep. I am based in Mumbai and would welcome the chance "
        "to discuss the role.",
    ],
)

# ------------------------------------------------- 2. RIGHT-HAND CYBERSECURITY
build_resume(
    f"{OUT}/Sagar_Jha_Resume_RightHand_Senior_Product_Engineer_AI_Native.pdf",
    "Product-Minded Full-Stack Engineer | 0-to-1 Delivery | AI-Native | Auth & Security",
    "Full-stack engineer with 6 years shipping production web applications and backend services end "
    "to end on TypeScript, Node.js and React/Next.js. Builds 0-to-1: designed and shipped v1 of an "
    "LLM agent to pre-production - orchestration, tool and workflow execution, and prompt and "
    "context management - and wrote the PRDs behind it. Replaced a vendor-locked authentication "
    "stack with a custom Argon2 and asymmetric-JWT layer, rolled SSO to 5+ products and closed VAPT "
    "findings. Uses LLMs daily as part of the engineering workflow and reviews generated code for "
    "correctness, security and fit with the existing system. Moves between product thinking, "
    "architecture and implementation, and owns services through production monitoring and "
    "incident response.",
    [
        ("Product & AI-Native", "0-to-1 feature and product delivery, PRD writing, LLM integration, "
                                "agentic workflows (orchestration, tool use, memory), prompt "
                                "engineering, RAG and embeddings, multi-model providers (OpenAI, "
                                "Claude, Grok), AI-assisted development"),
        ("Auth & Security", "Custom JWT (asymmetric keys), Argon2, OAuth / SSO, MFA, RBAC, device "
                            "fingerprinting, session management, VAPT remediation"),
        ("Backend", "Node.js, Express, NestJS, REST APIs, microservices, event-driven architecture, "
                    "workflow and approval engines, backend architecture patterns"),
        ("Databases", "PostgreSQL, Redis, Sequelize, schema and data modeling, query optimization, "
                      "indexing, migrations"),
        ("Frontend", "React, Next.js, Vite, Module Federation (microfrontends), Material UI, "
                     "Ant Design, Tailwind CSS"),
        ("Cloud & Messaging", "AWS (Lambda, S3, Amplify, Cognito), RabbitMQ, Socket.IO, "
                              "Firebase Cloud Messaging"),
        ("Languages", "TypeScript, JavaScript, Python, SQL"),
        ("Architecture & Practices", "System design, distributed systems, SOLID, OOP, Git and code "
                                     "review, CI/CD, testing, production monitoring and "
                                     "incident response"),
    ],
    [
        {"title": "Full-Stack Engineer (Backend & Platform)", "company": "SUCH AI",
         "dates": "November 2025 - Present", "location": "Mumbai, India (Remote-friendly)", "bullets": [
            "Took an LLM agent from zero to a shipped v1 in pre-production - orchestration, tool and "
            "workflow execution, and prompt and context management - and wrote the PRDs that defined "
            "it, bringing an AI-native approach to enterprise automation.",
            "Turned a platform I had built for one product into domain-agnostic RBAC, approval and "
            "notification services now running across 15+ production products (15 web apps and 2 "
            "mobile apps), so teams ship features without rebuilding auth or workflows.",
            "Replaced vendor-locked Cognito authentication with a custom authentication and "
            "authorization layer using Argon2 hashing, asymmetric public/private-key JWTs and device "
            "fingerprinting; rolled SSO out to 5+ products and addressed findings from VAPT security "
            "testing.",
            "Built a transaction-safe distributed audit trail with audit mirroring, event queues and "
            "idempotency, and owned the services through production monitoring and incident response.",
            "Designed a 15+ table PostgreSQL schema for a legal document-lifecycle microservice with "
            "a JSONB-based state-machine trigger, an outbox pattern for reliable cross-service "
            "events, and deferred foreign keys for circular references.",
         ]},
        {"title": "Senior Software Developer", "company": "Shapoorji Pallonji Finance (SPFPL)",
         "dates": "July 2022 - November 2025", "location": "Mumbai, India", "bullets": [
            "Built the company's RBAC, multi-stage approval engine and event-driven notification "
            "system from scratch on Node.js and PostgreSQL, with permission-driven dynamic UI "
            "rendering - the foundation later reused across the whole product ecosystem.",
            "Delivered the authentication platform on AWS Cognito covering MFA, SSO, concurrent-login "
            "detection and session management, and fixed a Cognito custom-message Lambda race "
            "condition by dropping an external API call and resolving user identity via "
            "clientMetadata, cutting billed Lambda duration.",
            "Integrated my RBAC and approval engine into a separate team's struggling project end to "
            "end and had it live in 2 weeks, letting them ship features faster under stricter auth "
            "policies.",
            "Owned full-stack features end to end - React frontends through Node.js APIs and "
            "PostgreSQL data models - and built customer-facing products as React microfrontends "
            "with Module Federation.",
            "Migrated 3 products off deprecated Create React App to Vite - roughly 4,000+ files each "
            "plus a shared UI component library - with no feature regressions.",
         ]},
        {"title": "Software Developer", "company": "Pangea Tech", "dates": "2022",
         "location": "Bangalore, India", "bullets": [
            "Built full-stack features for the TuringXai data platform covering data processing, "
            "analysis and visualization, turning designs and wireframes into production React code.",
         ]},
        {"title": "Software Engineer", "company": "Avotrix Technology (Sony Pictures Networks)",
         "dates": "2020 - 2022", "location": "Mumbai, India", "bullets": [
            "Developed and supported web and mobile features on a PLC-based platform and resolved UI, "
            "process-flow and reporting defects across Android, iOS and web.",
         ]},
        {"title": "Software Engineer", "company": "Techera IT Consultancy (L&T Technology Services)",
         "dates": "2019 - 2020", "location": "Mumbai, India", "bullets": [
            "Tested mobile telecom features across LTE, GSM, VoWiFi, VoLTE and 3G/4G and supported "
            "the Zebra Hawkeye Qualcomm baseline-upgrade project.",
         ]},
    ],
    [{"name": "Distributed Event-Driven Notification System", "tech": "RabbitMQ, Node.js", "bullets": [
        "Built a real-time notification service for web and mobile that cut duplicate notifications "
        "by 40% through idempotent message handling, with consumer retry strategies, dead-letter "
        "queues and priority-based routing.",
    ]}],
    EDU,
)

build_cover(
    f"{OUT}/Sagar_Jha_CoverLetter_RightHand_Senior_Product_Engineer_AI_Native.pdf",
    DATE,
    "Hiring Team\nRight-Hand Cybersecurity\nRemote - APAC",
    "Re: Senior Product Engineer - AI-Native (APAC)",
    [
        "I am applying for the Senior Product Engineer - AI-Native role. The posting asks for someone "
        "who has taken something from zero to one, works AI-native rather than AI-curious, and moves "
        "between product thinking and implementation. That is the shape of my last two years.",

        "At SUCH AI I designed and shipped v1 of an LLM agent to pre-production - orchestration, tool "
        "and workflow execution, and prompt and context management - and wrote the PRDs behind it. I "
        "use LLMs daily in my own engineering workflow and review what they produce for correctness, "
        "security and fit with the existing system. I also generalized an RBAC, approval and "
        "notification platform into domain-agnostic Node.js and PostgreSQL services now running "
        "across 15+ production products, and I own those services through monitoring and incident "
        "response.",

        "Your product reduces workforce security risk, and security is where a lot of my deepest work "
        "sits. I replaced a vendor-locked Cognito stack with a custom authentication layer using "
        "Argon2, asymmetric public/private-key JWTs and device fingerprinting, rolled SSO to 5+ "
        "products, and closed findings from VAPT testing.",

        "I have not worked in Ruby on Rails, which is part of your stack, though your posting notes "
        "that fundamentals matter more than a full stack match, and I have picked up unfamiliar "
        "systems quickly before. I am based in Mumbai, within APAC hours, and would welcome a "
        "conversation.",
    ],
)

# ------------------------------------------------------------------ 3. COGNATIV
build_resume(
    f"{OUT}/Sagar_Jha_Resume_Cognativ_Backend_Developer_NestJS.pdf",
    "Backend Engineer | Node.js | NestJS | TypeScript | PostgreSQL | Distributed Systems",
    "Backend-focused engineer with 6 years building production services on Node.js and TypeScript, "
    "with NestJS and Express in the toolkit. Built authentication, RBAC, approval and event-driven "
    "systems from scratch on Node.js and PostgreSQL that now run across 15+ live products. Designs "
    "for correctness under load: a 15+ table PostgreSQL schema with a JSONB state-machine trigger "
    "and an outbox pattern for reliable cross-service events, a transaction-safe distributed audit "
    "trail with idempotency, and a RabbitMQ notification service with retries and dead-letter "
    "queues. Owns services through production monitoring and incident response, and still writes "
    "the React frontend when a feature needs it.",
    [
        ("Backend", "Node.js, NestJS, Express, TypeScript, REST APIs, microservices, event-driven "
                    "architecture, workflow and approval engines, backend architecture patterns"),
        ("Databases", "PostgreSQL, Redis, SQL, Sequelize, schema and data modeling, query "
                      "optimization, indexing, migrations"),
        ("Architecture & Distributed Systems", "System design, distributed systems, outbox pattern, "
                                               "idempotency, state machines, audit trails, SOLID, OOP"),
        ("Messaging & Cloud", "RabbitMQ, Socket.IO, Firebase Cloud Messaging, AWS (Lambda, S3, "
                              "Amplify, Cognito)"),
        ("Auth & Security", "Custom JWT (asymmetric keys), Argon2, OAuth / SSO, MFA, RBAC, session "
                            "management, VAPT remediation"),
        ("Languages", "TypeScript, JavaScript, Python, SQL"),
        ("Practices", "Git and code review, CI/CD, testing, production monitoring and "
                      "incident response"),
        ("Frontend", "React, Next.js, Vite, Module Federation (microfrontends), Material UI, "
                     "Tailwind CSS"),
        ("AI-Native", "LLM integration, agentic workflows, prompt engineering, RAG and embeddings, "
                      "AI-assisted development"),
    ],
    [
        {"title": "Full-Stack Engineer (Backend & Platform)", "company": "SUCH AI",
         "dates": "November 2025 - Present", "location": "Mumbai, India", "bullets": [
            "Designed a 15+ table PostgreSQL schema for a legal document-lifecycle microservice, "
            "using a JSONB-based state-machine trigger, an outbox pattern for reliable cross-service "
            "events, and deferred foreign keys for circular references.",
            "Built a transaction-safe distributed audit trail with audit mirroring, event queues and "
            "idempotency, and owned the services through production monitoring and incident response.",
            "Generalized the RBAC, approval and notification platform into domain-agnostic backend "
            "services now running across 15+ production products (15 web apps and 2 mobile apps), so "
            "teams ship features without rebuilding auth or workflows.",
            "Replaced vendor-locked Cognito authentication with a custom authentication and "
            "authorization layer using Argon2 hashing, asymmetric public/private-key JWTs and device "
            "fingerprinting; rolled SSO out to 5+ products and closed VAPT findings.",
            "Designed and shipped v1 of an LLM agent to pre-production - orchestration, tool and "
            "workflow execution, and prompt and context management - and wrote the PRDs behind it.",
         ]},
        {"title": "Senior Software Developer", "company": "Shapoorji Pallonji Finance (SPFPL)",
         "dates": "July 2022 - November 2025", "location": "Mumbai, India", "bullets": [
            "Built the company's RBAC, multi-stage approval engine and event-driven notification "
            "system from scratch on Node.js and PostgreSQL, with permission-driven dynamic UI "
            "rendering, forming the foundation later reused across the product ecosystem.",
            "Fixed a race condition in a Cognito custom-message Lambda by dropping an external API "
            "call and resolving user identity via clientMetadata, cutting billed Lambda duration.",
            "Delivered the authentication platform on AWS Cognito covering MFA, SSO, concurrent-login "
            "detection and session management.",
            "Integrated the RBAC and approval engine into a separate team's struggling project end to "
            "end and had it live in 2 weeks, letting them ship features faster under stricter auth "
            "policies.",
            "Owned full-stack features end to end - Node.js APIs and PostgreSQL data models through "
            "React frontends built as microfrontends with Module Federation.",
         ]},
        {"title": "Software Developer", "company": "Pangea Tech", "dates": "2022",
         "location": "Bangalore, India", "bullets": [
            "Built full-stack features for the TuringXai data platform covering data processing, "
            "analysis and visualization.",
         ]},
        {"title": "Software Engineer", "company": "Avotrix Technology (Sony Pictures Networks)",
         "dates": "2020 - 2022", "location": "Mumbai, India", "bullets": [
            "Developed and supported web and mobile features on a PLC-based platform and resolved UI, "
            "process-flow and reporting defects across Android, iOS and web.",
         ]},
        {"title": "Software Engineer", "company": "Techera IT Consultancy (L&T Technology Services)",
         "dates": "2019 - 2020", "location": "Mumbai, India", "bullets": [
            "Tested mobile telecom features across LTE, GSM, VoWiFi, VoLTE and 3G/4G and supported "
            "the Zebra Hawkeye Qualcomm baseline-upgrade project.",
         ]},
    ],
    [{"name": "Distributed Event-Driven Notification System", "tech": "RabbitMQ, Node.js", "bullets": [
        "Built a real-time notification service for web and mobile that cut duplicate notifications "
        "by 40% through idempotent message handling, with consumer retry strategies, dead-letter "
        "queues and priority-based message routing.",
    ]}],
    EDU,
)

build_cover(
    f"{OUT}/Sagar_Jha_CoverLetter_Cognativ_Backend_Developer_NestJS.pdf",
    DATE,
    "Hiring Team\nCognativ\nHyderabad, India (Hybrid)",
    "Re: Backend Developer (Nest JS, Node.JS & TypeScript)",
    [
        "I am applying for the Backend Developer role covering NestJS, Node.js and TypeScript. Those "
        "three are the core of my daily work, and the problems I enjoy most are the ones behind the "
        "API rather than in front of it.",

        "I have six years building backend services on Node.js and TypeScript. At SUCH AI I designed "
        "a 15+ table PostgreSQL schema for a legal document-lifecycle microservice, using a "
        "JSONB-based state-machine trigger, an outbox pattern for reliable cross-service events, and "
        "deferred foreign keys for circular references. I also built a transaction-safe distributed "
        "audit trail with audit mirroring, event queues and idempotency, and I own those services "
        "through production monitoring and incident response.",

        "Before that, at Shapoorji Pallonji Finance, I built the company's RBAC, multi-stage approval "
        "engine and event-driven notification system from scratch on Node.js and PostgreSQL. Those "
        "services were later generalized and now run across 15+ production products. On the "
        "messaging side I built a RabbitMQ notification service that cut duplicate notifications by "
        "40% through idempotent message handling, with retry strategies and dead-letter queues.",

        "Cognativ builds products across a range of clients, which suits someone used to designing "
        "services that more than one team has to live with. I would be glad to discuss the role and "
        "the Hyderabad hybrid arrangement.",
    ],
)

print("\n".join(sorted(os.listdir(OUT))))
