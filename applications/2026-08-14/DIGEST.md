# Job Digest — 14 August 2026

## Summary

| | |
|---|---|
| Jobs found | 6 (LinkedIn 5, Indeed 1, Naukri 0) |
| Qualified (≥70%) | 6 |
| Rejected (<70%) | 0 |
| Resumes generated | 6 |
| Cover letters generated | 6 |

## Source of truth

All documents were generated from **`SA1135_1_7932 (1).pdf`** in this repository — the
current resume (SUCH AI, November 2025 – Present; 6 years; TypeScript, Node.js,
React/Next.js, AI-native). The repo holds five resume files and the older ones understate
the profile considerably: they stop at Shapoorji Pallonji Finance, say 4–5 years, and list
neither TypeScript, Next.js, Python, NestJS, Module Federation, nor any of the LLM, RAG,
Argon2, or custom-JWT work. **Consider deleting or archiving the stale files** so nothing
downstream picks the wrong one.

## Read this before applying — job description caveat

The scheduled environment's network policy blocks `linkedin.com`, `indeed.com`,
`greenhouse.io`, and the job aggregator sites, so **no job description could be read
directly from any posting**. The LinkedIn alert email carries only company, title, and
location.

Requirements below were reconstructed from web search of public postings for the same
company and role. Each job carries a **JD confidence** rating:

- **HIGH** — the exact posting was identified and its requirements text recovered.
- **MEDIUM** — postings for the same company and a near-identical title were found; requirements are probably right but may belong to a sibling role.
- **LOW** — only adjacent postings from the same company were found; requirements are indicative, not confirmed.

Verify the real requirements on each posting before applying.

Scoring weights: skills 40%, technology 20%, experience 15%, seniority 10%, domain 10%,
location 5%.

---

## 1. IDfy — Senior Software Engineer — 89%

- **Location:** Mumbai Metropolitan Region — reported fully onsite (Andheri)
- **ATS match:** 86% · **JD confidence:** MEDIUM · **Deadline:** not stated
- **Why:** IDfy's business *is* identity verification, and authentication, RBAC, and platform security is the single deepest seam in the resume — including a custom auth layer that replaced a vendor IdP, and VAPT remediation.
- **Link:** https://www.linkedin.com/jobs/view/4451643562/

**Key matching skills:** Custom JWT with asymmetric keys · Argon2 · OAuth/SSO · MFA · RBAC ·
session management · device fingerprinting · VAPT remediation · document-lifecycle
microservice with state machine and audit trail · Node.js · TypeScript · Python ·
PostgreSQL · React · microservices

**Missing / weaker:** Golang (appears in IDfy postings) · Vue.js · some IDfy variants cap
the band at 6 years, which is exactly where the resume sits

**Risk:** Medium — the service stack may be Go-first · **Recruiter confidence:** High ·
**Recommendation:** Apply first. The domain match is the strongest in this batch.

- Resume: `Sagar_Jha_Resume_IDfy_Senior_Software_Engineer.pdf`
- Cover letter: `Sagar_Jha_Cover_Letter_IDfy_Senior_Software_Engineer.pdf`

---

## 2. Ajackus — Senior Full Stack Engineer — 88%

- **Location:** Mumbai (onsite/hybrid not stated)
- **ATS match:** 90% · **JD confidence:** MEDIUM · **Deadline:** not stated
- **Why:** The advertised stack — React, Node.js, PostgreSQL, REST, types and tests, full lifecycle ownership with mentoring — maps almost one-to-one onto the resume, at matching seniority in the same city.
- **Link:** https://www.linkedin.com/jobs/view/4451607958/

**Key matching skills:** React · Node.js · Express · NestJS · TypeScript · PostgreSQL ·
REST APIs · end-to-end feature ownership from data model to interface · code review ·
CI/CD · testing · production monitoring and incident response · scalable backend services

**Missing / weaker:** GraphQL · Redux · React Native (the resume covers mobile through
platform services, not RN directly) · no formal mentoring or lead title claimed

**Risk:** Low · **Recruiter confidence:** High · **Recommendation:** Strong match — apply.

- Resume: `Sagar_Jha_Resume_Ajackus_Senior_Full_Stack_Engineer.pdf`
- Cover letter: `Sagar_Jha_Cover_Letter_Ajackus_Senior_Full_Stack_Engineer.pdf`

---

## 3. Trivelta — Senior Frontend Software Engineer (TypeScript | React | Next.js) — 87%

- **Location:** Remote — **but at least one listing describes it as remote within the USA**
- **ATS match:** 92% · **JD confidence:** HIGH · **Deadline:** not stated
- **Why:** All three named technologies are on the resume, and the posting's central ask — a reusable component library and design system, with frontend architecture judgement — is exactly the microfrontend, shared-library, and CRA-to-Vite migration work.
- **Link:** https://job-boards.greenhouse.io/trivelta/jobs/4031259009 (surfaced via the Indeed match email)

**Key matching skills:** React · TypeScript · Next.js · Module Federation microfrontends ·
shared UI component library · Create React App → Vite migration across 3 products at
~4,000+ files each with no regressions · permission-driven dynamic UI rendering ·
designs and wireframes to production code · Material UI, Ant Design, Tailwind

**Missing / weaker:** gaming/sportsbook domain · consumer-scale traffic patterns ·
no explicit design-system ownership title

**Risk:** Medium — the technology fit is excellent, but the role may require US work
authorisation · **Recruiter confidence:** High on skills ·
**Recommendation:** Apply, but settle the India-based question early. The cover letter
asks it directly.

- Resume: `Sagar_Jha_Resume_Trivelta_Senior_Frontend_Software_Engineer.pdf`
- Cover letter: `Sagar_Jha_Cover_Letter_Trivelta_Senior_Frontend_Software_Engineer.pdf`

---

## 4. HuntingCube — Senior Backend Engineer — 86%

- **Location:** Mumbai Metropolitan Region
- **ATS match:** 88% · **JD confidence:** LOW · **Deadline:** not stated
- **Why:** HuntingCube's Mumbai Node briefs centre on transaction-heavy APIs, real-time data flows, and distributed architecture — which is what the audit trail, outbox pattern, and RabbitMQ work actually are.
- **Link:** https://www.linkedin.com/jobs/view/4452606123/

**Key matching skills:** Node.js · TypeScript · Express · NestJS · PostgreSQL schema design,
indexing and query optimization · Redis · RabbitMQ · Socket.IO · event-driven and
distributed systems · outbox pattern · idempotency · transaction-safe audit trail ·
dead-letter queues and retry strategies · production monitoring and incident response

**Missing / weaker:** Java · Kafka · Docker/Kubernetes · wallet and order-processing
specifics · one HuntingCube Mumbai brief asks 6–10 years, placing the resume at the floor

**Risk:** Medium — HuntingCube is a recruitment agency, so the real client brief is unknown ·
**Recruiter confidence:** Medium-High · **Recommendation:** Apply; confirm the client's
stack and years bar with the recruiter.

- Resume: `Sagar_Jha_Resume_HuntingCube_Senior_Backend_Engineer.pdf`
- Cover letter: `Sagar_Jha_Cover_Letter_HuntingCube_Senior_Backend_Engineer.pdf`

---

## 5. Accrete — Full Stack Engineer, AI Platform — 85%

- **Location:** Mumbai per the alert — note the LinkedIn listing for this exact title appears under New York
- **ATS match:** 87% · **JD confidence:** LOW · **Deadline:** not stated
- **Why:** Both halves of the role are covered: the full-stack and API layer, and genuine AI-platform work — a shipped LLM agent with orchestration and tool use, plus RAG and embeddings, which is directly adjacent to Accrete's semantic search and contextual analytics.
- **Link:** https://www.linkedin.com/jobs/view/4452428397/

**Key matching skills:** LLM integration · agentic workflows (orchestration, tool use,
memory) · prompt engineering · RAG and embeddings · multi-model providers (OpenAI, Claude,
Grok) · Python · TypeScript · Node.js · React · PostgreSQL · REST APIs · Git and code
review · testing

**Missing / weaker:** ML model training and fine-tuning — the resume builds platforms
around models, not the models themselves · intelligent web crawling · Angular/Vue ·
MongoDB (present on older resumes, absent from the current one)

**Risk:** Medium · **Recruiter confidence:** Medium-High ·
**Recommendation:** Apply; confirm the role is the Mumbai one, not New York.

- Resume: `Sagar_Jha_Resume_Accrete_Full_Stack_Engineer_AI_Platform.pdf`
- Cover letter: `Sagar_Jha_Cover_Letter_Accrete_Full_Stack_Engineer_AI_Platform.pdf`

---

## 6. ClanX — Senior Lead Software Engineer — 75%

- **Location:** Mumbai Metropolitan Region
- **ATS match:** 84% · **JD confidence:** LOW · **Deadline:** not stated
- **Why:** The platform-leadership evidence is real — services generalised across 15+ products, PRDs written, another team's project rescued in 2 weeks — but ClanX's closest Mumbai lead posting sets a **minimum of 8 years** against 6 on the resume.
- **Link:** https://www.linkedin.com/jobs/view/4452187573/

**Key matching skills:** System design · distributed systems · React · Node.js ·
TypeScript · PostgreSQL · AWS · platform services adopted across 15+ products · PRD
authoring · cross-team delivery · code review · production ownership

**Missing / weaker:** **8-year minimum vs 6 years** — the main deduction (experience scored
5/15, seniority 7/10) · no formal lead title or direct reports · several ClanX Mumbai roles
are C#/.NET on the Hudl account, which would be a stack mismatch

**Risk:** High on the years bar · **Recruiter confidence:** Medium ·
**Recommendation:** Apply only if you are willing to stretch. The cover letter states the
years gap plainly rather than hoping it is missed.

- Resume: `Sagar_Jha_Resume_ClanX_Senior_Lead_Software_Engineer.pdf`
- Cover letter: `Sagar_Jha_Cover_Letter_ClanX_Senior_Lead_Software_Engineer.pdf`

---

## Recurring gaps across this batch

Worth closing, in rough order of leverage:

1. **Golang** — asked for at IDfy, the strongest-fit employer in this batch.
2. **Docker / Kubernetes** — absent from the resume, near-universal in senior backend postings.
3. **GraphQL** — REST only.
4. **Kafka** — RabbitMQ covers the messaging ground, but Kafka is named more often.
5. **Formal lead title** — the platform work reads as lead-level; the title does not exist to claim, which caps lead-role scoring.

## Sources used to reconstruct requirements

- Ajackus — Cutshort and foundit listings for Ajackus senior full-stack roles
- IDfy — Instahyre, Cutshort and Naukri listings for IDfy Senior Software Engineer, Mumbai
- HuntingCube — talent.com and BeBee listings for HuntingCube backend roles
- Trivelta — Built In and Greenhouse listing for the exact job title
- Accrete — Instahyre and Built In listings for Accrete full-stack roles
- ClanX — jobs.clanx.ai listings for Mumbai lead and senior full-stack roles

## Provenance

Employers, titles, dates, technologies, and both metrics that appear (40% duplicate
notification reduction; 3 products migrated at ~4,000+ files each) are unchanged from
`SA1135_1_7932 (1).pdf`. Wording, ordering, and emphasis were tailored per role; nothing
was added. Every gap identified above is stated plainly, and each cover letter names its
own gaps directly.
