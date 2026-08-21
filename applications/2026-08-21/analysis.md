# Job Search Analysis — 21 August 2026

Source of truth for all generated material: `SA1135_1_7932 (1).pdf` (current resume —
6 years, SUCH AI Nov 2025–Present). The other resume files in this repo
(`My Resume.pdf`, `Sagar Jha Resume.pdf`, `Sagar Jha Resume 1.pdf`,
`Sagar Jha Resume.docx`, `SagarJhaMernResume.docx`) are older drafts stating 4–5 years
of experience and were treated as superseded.

## Data availability caveat

The job alert emails carried job titles, companies, locations, salary and application
links — but **not full job descriptions**. LinkedIn, Indeed and Naukri are blocked by
this environment's network egress policy, so the postings themselves could not be
opened. Job requirement detail below comes from the alert emails plus public web search,
and each job is marked with the confidence level of its underlying data. Nothing has
been assumed about requirements that were not actually observed.

---

## Jobs found (6 unique, 0 duplicates across providers)

| # | Company | Role | Location | Source | Score | Verdict |
|---|---------|------|----------|--------|-------|---------|
| 1 | Indeed | Software Engineer II | Remote | Indeed | 80% | **Accept** |
| 2 | VelivoHR | Full Stack Engineer | Mumbai | LinkedIn | 76% | **Accept** |
| 3 | Quantiphi | Architect – Software Development | Mumbai Metropolitan Region | LinkedIn | 58% | Reject |
| 4 | Undisclosed ("Foreign IT Consulting MNC") | Fullstack Lead | Hyderabad / Mysuru / Chennai / Bengaluru | Naukri | 64% | Reject |
| 5 | Undisclosed ("Firm in IT Services Sector") | Fullstack Lead | Canada, Chennai | Naukri | 55% | Reject |
| 6 | Undisclosed ("Leading Indian MNC in BPO") | Software Engineering Manager | Bengaluru | Naukri | 46% | Reject |

---

## 1. Indeed — Software Engineer II — 80% — ACCEPT

**Observed data (high confidence for logistics, medium for requirements)**
- Location / setting: Remote. Employment type: Full-time.
- Salary: ₹29,30,000 – ₹46,90,000 per year.
- Benefits: health insurance, paid time off, life insurance.
- From the recruiter email: *"Your background in full-stack development and proficiency
  with React could be a great match for this Software Engineer II role"*; the role
  relates to *"innovative search and matching technology"*.
- Public listings for Indeed's Software Engineer II describe designing and building
  software powering shared platforms, services and products used across the company,
  including job recommendation systems operating at significant scale; Bachelor's in
  CS/engineering with strong CS fundamentals typically expected.
- No visa or work-authorization requirement stated; salary quoted in INR.

**Keyword mapping**

| Keyword | In resume? | Supported by experience? | Action |
|---|---|---|---|
| Full-stack development | Yes | Yes — end-to-end ownership at SPFPL and SUCH AI | Emphasise |
| React | Yes | Yes — microfrontends, Module Federation, Vite migration | Emphasise |
| Shared platforms / services | Yes | Yes — domain-agnostic services across 15+ products | Lead with it |
| Scale / distributed systems | Yes | Yes — distributed audit trail, outbox pattern, event queues | Lead with it |
| Node.js / TypeScript | Yes | Yes | Emphasise |
| PostgreSQL / data modelling | Yes | Yes — 15+ table schema, indexing, migrations | Emphasise |
| Python | Yes (skills list) | Not evidenced in any bullet | Keep listed, do not overstate |
| CS fundamentals / degree | Yes — BE Electronics | Degree is Electronics, not CS | Genuine partial gap |
| Java / Go | No | No | **Genuine gap** |
| Search / recommendation systems | No | No | **Genuine gap** |

**Scoring**
- Skill overlap (40%): 34 — full-stack, backend services, platform work all align.
- Technology overlap (20%): 15 — React, Node, TypeScript, PostgreSQL, Redis, Python all
  present; Indeed's backend is reportedly Java/Go-heavy, which is not in the resume.
- Experience alignment (15%): 13 — 6 years comfortably meets an SE II bar.
- Seniority alignment (10%): 7 — SE II reads slightly below his current Senior/platform
  scope, so it is a sideways-to-down title move rather than a stretch.
- Domain relevance (10%): 6 — consumer-scale search/matching versus his enterprise B2B
  fintech background.
- Location suitability (5%): 5 — remote, and he is Mumbai-based.
- Penalties: none. **Total: 80%.**

**ATS report**
- ATS Match: **80%**
- Top matching skills: full-stack development, backend/platform services, distributed
  systems, REST APIs, schema and data modelling, production monitoring.
- Top matching technologies: React, Node.js, TypeScript, PostgreSQL, Redis, AWS.
- Important missing keywords: Java, Go, search / ranking / recommendation systems,
  Kubernetes, Docker.
- Experience match: Strong (6 years vs. a typical 2–5 year SE II band).
- Technical match: Strong on the full-stack and data layer; unproven on Indeed's
  reported JVM/Go backend stack.
- Potential risks: Medium-low. Title is a level below his current scope, and there is no
  demonstrated search/recommendations or JVM experience. Degree is Electronics, not CS.
- Recruiter confidence: High.
- Recommendation: **Strong match — apply.**

**Resume angle:** backend and platform depth first (schema design, outbox pattern,
distributed audit trail, incident response), with React full-stack delivery second.

---

## 2. VelivoHR — Full Stack Engineer — 76% — ACCEPT (provisional)

**Observed data (low confidence on requirements)**
- Location: Mumbai. LinkedIn flagged him as a **"Top applicant"** for this posting and
  it accepts "Apply with resume & profile".
- No job description, salary, employment type, seniority band, experience requirement,
  education requirement or visa requirement was available. VelivoHR appears to be a
  recruitment/HR firm, so the end client is not identified.

**Keyword mapping:** only the role title and location could be mapped. "Full Stack
Engineer" and "Mumbai" both match the resume directly; everything else is unverified.

**Scoring**
- Skill overlap (40%): 30 — exact title-level match, but no JD to confirm specifics.
- Technology overlap (20%): 14 — unknown stack; his TypeScript/React/Node/PostgreSQL
  set covers the common Indian full-stack posting.
- Experience alignment (15%): 13 — 6 years suits a standard full-stack engineer role.
- Seniority alignment (10%): 8 — title sits at or just below his current level.
- Domain relevance (10%): 6 — unknown domain.
- Location suitability (5%): 5 — Mumbai, his home city.
- Penalties: none identified (none could be identified without a JD). **Total: 76%.**

**ATS report**
- ATS Match: **76%** — provisional, computed without a job description.
- Top matching skills: full-stack ownership, end-to-end feature delivery, RBAC and
  authentication, approval workflows.
- Top matching technologies: React, Next.js, TypeScript, Node.js, PostgreSQL, Vite,
  Module Federation.
- Important missing keywords: cannot be determined — no JD available.
- Experience match: Likely strong.
- Technical match: Likely strong for a mainstream JavaScript full-stack role.
- Potential risks: **Medium — scoring rests on the job title and location alone.** Read
  the actual posting before applying; if it turns out to be PHP/.NET/Java-based, or a
  junior or 10+ year role, the fit drops sharply.
- Recruiter confidence: Medium-high, given the "Top applicant" signal.
- Recommendation: **Apply after reading the posting** — the resume is ready to send.

**Resume angle:** breadth and end-to-end delivery, leading with frontend depth
(React/Next.js, microfrontends, Vite migration) balanced against Node.js/PostgreSQL.

---

## Rejected jobs

### 3. Quantiphi — Architect – Software Development — 58%
Public listings for this role describe **10+ years of experience** and a hands-on
architect remit across ReactJS, NodeJS, Python and Postgres, designing scalable,
fault-tolerant cloud-native architectures. The technology overlap is genuinely excellent
(18/20 — React, Node, Python and PostgreSQL are all on the resume), but the resume shows
6 years and no architect-titled role. Scored 70 before penalties, then reduced for
*experience clearly below requirement* and *architect role beyond current profile*.
**Worth revisiting in 2–3 years, or worth a speculative application only if a listing
confirms the 5–14 year band some aggregators show.**

### 4. Fullstack Lead — "Foreign IT Consulting MNC" (Naukri, early access) — 64%
₹33–38 Lacs PA. Anonymous employer, no job description, no technology stack given.
Lead-level title is a reasonable step up, but every location offered (Hyderabad, Mysuru,
Chennai, Bengaluru) requires relocation from Mumbai, and no requirements could be
verified. Below threshold mainly on location and unverifiable fit.

### 5. Fullstack Lead — "Firm in IT Services Sector" (Naukri, early access) — 55%
₹38–44 Lacs PA. Listed location is **"Canada, Chennai"**, implying a possible
Canadian work-authorization or visa requirement. The resume evidences no Canadian work
authorization, which triggers the mandatory work-authorization penalty. Anonymous
employer and no job description compound the uncertainty.

### 6. Software Engineering Manager — "Leading Indian MNC in BPO" (Naukri) — 46%
₹41–57 Lacs PA, Bengaluru. This is a **people-management** role. The resume shows
technical leadership and ownership (wrote PRDs, integrated his platform into another
team's project) but **no line-management or direct-report experience**, which is the core
requirement of an EM title. Combined with a Bengaluru relocation and a BPO domain far
from his fintech/AI product background, this is the weakest match of the six.

---

## Honest gaps across the board

These appear in none of the resume material and were **not** written into any generated
document:

- Java, Go, C++, .NET
- Docker, Kubernetes, Terraform, container orchestration
- Kafka (RabbitMQ is on the resume; Kafka is not)
- GCP or Azure (AWS only)
- Search, ranking or recommendation systems
- Formal people management / direct reports
- Computer Science degree (degree is BE Electronics)
- Any certification
