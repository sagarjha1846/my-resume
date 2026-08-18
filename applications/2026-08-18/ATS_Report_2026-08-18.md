# ATS Optimization Report — 18 August 2026

**Source of truth:** `SA1135_1_7932 (1).pdf` (current resume — SUCH AI, 6 years, AI-native).
The other files in this repo (`Sagar Jha Resume.pdf`, `My Resume.pdf`, `SagarJhaMernResume.docx`)
are older versions stating 4–5 years and omitting SUCH AI; they were **not** used.

## Important limitation on scoring

LinkedIn, Indeed, Glassdoor, Instahyre and Weekday are **blocked by this environment's network
egress proxy**, so full job descriptions could not be retrieved for 3 of the 4 roles. The LinkedIn
alert email carries only title, company and location. Scores below are therefore built from:
job title, company research via web search, and the alert email contents. **Treat the three
LinkedIn scores as provisional** and re-check the live posting before applying.

---

## 1. JustHr — AI Solutions Engineer — 82% (Qualified)

Confidence: **Low-Medium** (JD not retrievable; JustHr is an HR consulting / recruitment firm,
so the actual employer is a client, not JustHr itself).

| Weight | Component | Score |
|---|---|---|
| 40% Skill overlap | LLM agent shipped to pre-prod, agentic workflows, RAG, prompt engineering | 32/40 |
| 20% Technology overlap | OpenAI, Claude, Grok, Python, Node.js, PostgreSQL | 16/20 |
| 15% Experience alignment | 6 years, AI work is current and hands-on | 13/15 |
| 10% Seniority alignment | Engineer-level IC | 9/10 |
| 10% Domain relevance | Enterprise AI automation at SUCH AI is a direct match | 7/10 |
| 5% Location | Mumbai Metropolitan Region — resident | 5/5 |

- **Top matching skills:** LLM orchestration, tool use, prompt & context management, RAG, embeddings, agentic workflows, PRD authoring
- **Top matching technologies:** Node.js, TypeScript, Python, PostgreSQL, OpenAI, Claude
- **Missing / unverified keywords:** classical ML & MLOps, named vector database (Pinecone/Weaviate/pgvector), model fine-tuning, Docker/Kubernetes, LangChain/LlamaIndex
- **Experience match:** Strong — agent work is current, not aspirational
- **Technical match:** Strong on LLM application engineering; thin on ML/model training
- **Risks:** Medium — "AI Solutions Engineer" at some firms means data science / model building rather than AI product engineering; agency posting hides the real employer
- **Recruiter confidence:** High, if the role is AI *product* engineering
- **Recommendation:** Strong match — apply, but ask the recruiter which client and whether the role is applied-LLM or ML modelling

## 2. Zafify — Full Stack Engineer — 80% (Qualified)

Confidence: **Low** (JD not retrievable; Zafify is a placement agency incorporated Feb 2025,
so the hiring company is undisclosed).

| Weight | Component | Score |
|---|---|---|
| 40% Skill overlap | React + Node.js + PostgreSQL end-to-end ownership | 34/40 |
| 20% Technology overlap | React, Next.js, Express, NestJS, PostgreSQL, Redis, AWS | 16/20 |
| 15% Experience alignment | 6 years full-stack | 13/15 |
| 10% Seniority alignment | Title has no seniority marker — possible under-levelling | 7/10 |
| 10% Domain relevance | Unknown — no client disclosed | 5/10 |
| 5% Location | Mumbai — resident | 5/5 |

- **Top matching skills:** End-to-end feature ownership, schema design, REST API design, React microfrontends, build-tool migration
- **Top matching technologies:** React, Next.js, Node.js, Express, NestJS, TypeScript, PostgreSQL, Redis, AWS
- **Missing / unverified keywords:** Docker, Kubernetes, Kafka, GraphQL, MongoDB, CI/CD platform specifics, testing frameworks by name
- **Experience match:** Strong for a generalist full-stack brief
- **Technical match:** Strong on the common MERN-adjacent stack (note: current resume lists PostgreSQL, not MongoDB)
- **Risks:** Medium-High — agency listing, no client, no salary, no seniority signal; risk of under-levelling a senior engineer
- **Recruiter confidence:** Medium-High
- **Recommendation:** Qualified — apply only after confirming the client, seniority and compensation band

## 3. IDfy — Senior Software Engineer — 78% (Qualified)

Confidence: **Medium** (specific JD not retrievable, but IDfy's stack and hiring pattern are
well documented publicly).

| Weight | Component | Score |
|---|---|---|
| 40% Skill overlap | Full-stack + backend, but IDfy's primary languages are Golang/Elixir/Ruby | 26/40 |
| 20% Technology overlap | Node.js, React, Python, PostgreSQL yes; Golang, Elixir, Ruby, GCP no | 13/20 |
| 15% Experience alignment | 6 years sits inside IDfy's usual 3–7 band | 15/15 |
| 10% Seniority alignment | Senior Software Engineer — exact title match to prior role | 10/10 |
| 10% Domain relevance | KYC / identity / RegTech vs his auth, MFA, SSO, RBAC, VAPT background | 9/10 |
| 5% Location | Onsite Andheri, Mumbai — resident | 5/5 |

- **Top matching skills:** Authentication, authorization, RBAC, MFA, SSO, session management, VAPT remediation, audit trails, idempotency, schema design
- **Top matching technologies:** Node.js, TypeScript, Python, PostgreSQL, Redis, RabbitMQ, AWS, React
- **Missing keywords:** **Golang, Elixir, Ruby on Rails** (IDfy's core languages), GCP, Docker/Kubernetes, "Zero Defect Software" test-first practice, static code analysis / load testing by name
- **Experience match:** Excellent — years, seniority and regulated-domain exposure all line up
- **Technical match:** Medium — the identity domain fit is outstanding, the language stack is the gap
- **Risks:** Medium — if Golang or Elixir is mandatory rather than "willing to learn", this drops sharply
- **Recruiter confidence:** High on domain, Medium on stack
- **Recommendation:** Strong domain match — the single best fit in today's batch on subject matter. Apply, and lead with the identity/auth work. Be ready to state willingness to pick up Golang or Elixir.

## 4. Flipkoins — React.js Developer (Remote) — 72% (Qualified, weak)

Confidence: **Medium-High** (requirements recovered via web search; Indeed email confirms remote,
full-time, Indian timezone).

| Weight | Component | Score |
|---|---|---|
| 40% Skill overlap | Deep React, HTML5, CSS3, Material UI — but **Redux is explicitly required and absent** | 28/40 |
| 20% Technology overlap | React, MUI, HTML5, CSS3, JS/TS present; Redux absent | 15/20 |
| 15% Experience alignment | 6 years vs "4+ years required" | 15/15 |
| 10% Seniority alignment | Frontend IC role, below his current backend/platform scope | 6/10 |
| 10% Domain relevance | Frontend-only; his trajectory is backend, platform and AI | 5/10 |
| 5% Location | Remote, Indian timezone | 5/5 |
| — | Deduction: stated mandatory technology (Redux) missing | −2 |

- **Top matching skills:** React component architecture, reusable component libraries, design-to-code, cross-browser layouts, build-tool migration (CRA → Vite)
- **Top matching technologies:** React, Next.js, TypeScript, JavaScript, Material UI, HTML5, CSS3, Module Federation, Vite
- **Missing keywords:** **Redux** (stated requirement), and the listing's named hooks (`useContext`, `useReducer`, `useEffect`) and error boundaries are not evidenced in the resume
- **Experience match:** Exceeds the stated 4+ years
- **Technical match:** Strong on React fundamentals, one explicit gap on Redux
- **Risks:** Medium-High — Redux is named in the requirements; the role is also a scope step-down from platform/backend work, and one source lists it as a **contract** role while the Indeed email says full-time permanent
- **Recruiter confidence:** Medium
- **Recommendation:** Qualified but weakest of the four. The cover letter states the Redux gap openly rather than papering over it. Worth applying only if a remote frontend role is wanted; clarify contract vs permanent first.

---

## Cross-cutting gaps worth closing

These appear repeatedly across postings in this profile's range and are **absent from the current resume**:

1. **Containerization** — Docker and Kubernetes
2. **Kafka** — named far more often than RabbitMQ in senior backend listings
3. **Redux** — still standard in React job requirements
4. **A second backend language** — Golang especially, for the Mumbai product-company market
5. **Named testing frameworks** — the resume says "testing" generically; Jest/Vitest/Playwright would parse better in ATS

No fabrication was used to fill any of these. Each is reported as a gap.
