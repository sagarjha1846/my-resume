# Job Digest — 20 August 2026

Automated daily run. Source of truth: `SA1135_1_7932 (1).pdf` (the most current resume in this
repo — 6 years, SUCH AI Nov 2025–Present), supplemented only by projects already present in
`My Resume.pdf`. Nothing in these documents was invented.

**Alerts searched (last 24h):** LinkedIn `jobalerts-noreply@linkedin.com`, Indeed `indeed.com`,
Naukri `naukri.com`, plus a broad sweep of the inbox. Naukri sent nothing in the window; one
Instahyre alert was included because it landed inside the window and is a genuine job alert.

| | |
|---|---|
| Jobs found | 5 |
| Qualified (≥70%) | 5 |
| Rejected (<70%) | 0 |

> **Caveat that applies to every entry below.** The alert emails carry only title, company and
> location — no job description. The full postings on LinkedIn and Instahyre could not be
> retrieved (network egress to those domains is blocked in this environment). Requirement
> analysis, keyword mapping and fit scores are therefore derived from the role title and level,
> the company's public profile, and the alert text itself. Re-check the live posting before
> applying; the "Missing / unverified" column is where a real JD is most likely to change the
> picture.

---

## 1. Ajackus — Senior Full Stack Engineer — Mumbai — **92%**

Senior full-stack ownership on exactly his stack (Node.js, TypeScript, React, PostgreSQL), in his
home city, at a firm whose verticals include FinTech.

- **Source:** LinkedIn job alert (flagged "Top applicant")
- **Link:** https://www.linkedin.com/jobs/view/4454283436/
- **Deadline:** not stated in the alert
- **ATS match:** 92% · **Risk:** Low · **Recruiter confidence:** High
- **Top matching skills:** Node.js, React, TypeScript, PostgreSQL, REST APIs, microservices, RBAC, end-to-end feature ownership
- **Top matching technologies:** Express, NestJS, Next.js, Vite, Module Federation, AWS Lambda/S3/Cognito, RabbitMQ, Redis
- **Missing / unverified:** no JD retrieved, so mandatory stack items are unconfirmed; resume shows no Docker/Kubernetes, no Kafka, no Java/.NET, and no named test framework — all plausible asks at a services firm
- **Score breakdown:** skills 92 · tech 88 · experience 95 · seniority 95 · domain 85 · location 100
- **Files:** `Ajackus_Senior_Full_Stack_Engineer/`

## 2. Ajackus — Senior MERN Stack Developer — Mumbai — **85%**

Same company and city, MERN framing. Strong on React/Node/Express; the honest gap is MongoDB depth.

- **Source:** LinkedIn job alert (flagged "Top applicant")
- **Link:** https://www.linkedin.com/jobs/view/4454278480/
- **Deadline:** not stated in the alert
- **ATS match:** 85% · **Risk:** Low–Medium · **Recruiter confidence:** Medium–High
- **Top matching skills:** React, Node.js, Express, REST APIs, authentication/authorization, microfrontends, code review
- **Top matching technologies:** TypeScript, JavaScript, Vite, Module Federation, Redis, RabbitMQ, AWS
- **Missing / unverified:** **MongoDB is the weak leg** — the current resume lists PostgreSQL, Redis and Sequelize; MongoDB appears only in earlier resume versions. Also no Mongoose, aggregation-pipeline or sharding evidence. The cover letter states this plainly rather than papering over it.
- **Score breakdown:** skills 88 · tech 75 · experience 95 · seniority 92 · domain 80 · location 100
- **Files:** `Ajackus_Senior_MERN_Stack_Developer/`

## 3. Rostrum Grand — Senior Full-Stack Developer — Mumbai — **80%**

A Mumbai investment platform (private and secondary markets). His financial-services depth —
approval engines, RBAC, audit trails — is the strongest single argument here.

- **Source:** LinkedIn job alert (flagged "Top applicant", "Apply with resume & profile")
- **Link:** https://www.linkedin.com/jobs/view/4452236276/
- **Deadline:** not stated in the alert
- **ATS match:** 80% · **Risk:** Medium · **Recruiter confidence:** Medium–High
- **Top matching skills:** multi-stage approval engines, RBAC, audit trails, PostgreSQL data modeling, authentication/security, financial-domain product work
- **Top matching technologies:** Node.js, TypeScript, React, PostgreSQL, JWT/Argon2, SSO/MFA, JSONB, outbox pattern
- **Missing / unverified:** engineering stack unconfirmed — public tech signals for the company point at PHP/JavaScript, which would be a real mismatch; no investment-domain specifics (fund structuring, portfolio accounting, market data) on the resume
- **Score breakdown:** skills 85 · tech 70 · experience 92 · seniority 92 · domain 90 · location 100 · −5 unverified stack
- **Files:** `Rostrum_Grand_Senior_Full_Stack_Developer/`

## 4. OpenFX — Full Stack Developer — Bangalore — **81%**

Cross-border FX payment infrastructure. Domain fit is the best of the five; location is the worst.

- **Source:** Instahyre job alert
- **Link:** https://www.instahyre.com/job-439057-full-stack-developer-at-openfx-bangalore/
- **Deadline:** not stated in the alert
- **ATS match:** 81% · **Risk:** Medium · **Recruiter confidence:** Medium–High
- **Top matching skills:** idempotency, reliable event delivery, distributed audit trails, PostgreSQL schema design, auth and security, full-stack ownership
- **Top matching technologies:** Node.js, TypeScript, React, PostgreSQL, Redis, RabbitMQ, outbox pattern, JSONB state machines, Argon2/JWT
- **Missing / unverified:** **no FX, payment-rails or ledger/double-entry accounting experience**; no Kafka; **Bangalore-based role against a Mumbai-based candidate** — relocation or remote terms need clarifying before applying. Title carries no "Senior" prefix, so the level may sit below his current scope.
- **Score breakdown:** skills 88 · tech 82 · experience 90 · seniority 75 · domain 95 · location 40 · −3 relocation
- **Files:** `OpenFX_Full_Stack_Developer/`

## 5. Cimpress — Front End Developer — Remote — **75%**

Passes the bar on React skill, but it is the weakest strategic fit: frontend-only, and it leaves
his backend and platform depth on the table.

- **Source:** Indeed job match email
- **Link:** apply via the Indeed match email "Front End Developer @ Cimpress" (19 Aug 2026) — the
  apply URL is a single-use tracked Indeed link tied to his account, so it is not reproduced here
- **Deadline:** not stated in the alert
- **ATS match:** 75% · **Risk:** Medium · **Recruiter confidence:** Medium
- **Top matching skills:** React, TypeScript, microfrontends, shared component libraries, build-tool migration, cross-browser/mobile defect resolution, design-to-code
- **Top matching technologies:** Next.js, Vite, Module Federation, Material UI, Ant Design, Tailwind CSS, Socket.IO
- **Missing / unverified:** **no e-commerce platform experience**; no named testing framework (Jest, Cypress, Playwright), no accessibility/WCAG, Core Web Vitals or SSR-at-scale evidence; role is frontend-only and untitled at senior level, i.e. narrower than his current remit. Only apply if a deliberate move toward pure frontend is wanted.
- **Score breakdown:** skills 78 · tech 85 · experience 80 · seniority 55 · domain 45 · location 100
- **Files:** `Cimpress_Front_End_Developer/`

---

## Self-review results

All five resume/cover-letter pairs were checked programmatically and passed:

- every technology named traces back to a resume in this repo — no invented skills, tools or metrics
- employer names, titles, locations, dates, education and contact details unchanged from source
- no duplicated bullets within a resume; no keyword stuffing
- no clichés ("passionate", "results-driven", "highly motivated", "dynamic professional")
- resumes are substantially different from one another (max pairwise similarity 0.39), not reordered skill lists
- ATS format: single column, standard headings, no tables, columns, icons, graphics, emojis, text boxes, headers or footers; text extracts cleanly
- length: resumes 2 pages, cover letters 1 page (150–250 words each)

No applications were submitted and no email was sent — a Gmail draft was created for review.
