# Job Digest & ATS Optimization Report — 6 August 2026

Source of truth: `SA1135_1_7932 (1).pdf` (the current resume — SUCH AI, Nov 2025–Present).
Nothing in any generated document goes beyond what that resume states.

## Data-quality note (read this first)

The alert emails carry **title, company, location, experience band and salary only**.
LinkedIn, Naukri and Indeed all returned HTTP 403 to direct fetches, so **no full job
description was retrieved for any posting**. Scores below are built from:

1. verified alert-email fields, and
2. publicly documented stack information for the same company/role family, clearly
   marked where used.

Treat "required skills" as *indicative, not confirmed*. Open each link and re-check
before applying.

---

## Summary

| | |
|---|---|
| Jobs found (deduplicated) | 9 |
| Qualified (≥70%) | 3 |
| Rejected (<70%) | 6 |

---

## Qualified

### 1. Senior Software Engineer — Node.js · Datavruti.com · 89%

- **Location:** Mumbai · **Salary:** ₹35L–₹50L/yr · **Experience:** 3–8 yrs · **Deadline:** not stated
- **Link:** https://www.naukri.com/aurus/job-listings-040826033932
- **Why:** the only posting whose headline requirement — senior-level Node.js — is the exact
  centre of his resume, at his level, in his city, with a disclosed band above his profile's weight.

| Component | Weight | Score |
|---|---|---|
| Skill overlap | 40 | 36 |
| Technology overlap | 20 | 16 |
| Experience alignment | 15 | 15 |
| Seniority alignment | 10 | 10 |
| Domain relevance | 10 | 7 |
| Location suitability | 5 | 5 |
| **Total** | **100** | **89** |

- **ATS match:** 89%
- **Top matching skills:** Node.js, PostgreSQL, REST APIs, microservices, event-driven architecture, RBAC, authentication
- **Top matching technologies:** Node.js, Express, NestJS, PostgreSQL, Redis, RabbitMQ, AWS Lambda
- **Missing / unverified keywords:** Kafka, Docker, Kubernetes, GraphQL — none present in the resume;
  the posting may or may not require them (JD unavailable)
- **Experience match:** strong — 6 yrs inside the 3–8 band
- **Technical match:** strong
- **Risks:** low on fit; medium on information — the hiring company is unnamed
  ("an IT Services & Consulting company", posted via Datavruti.com), so team and product are unknown
- **Recruiter confidence:** high
- **Recommendation:** strong match — apply first
- **Files:** `Sagar_Jha_Resume_Datavruti_Senior_Software_Engineer_Nodejs.pdf`,
  `Sagar_Jha_Cover_Letter_Datavruti_Senior_Software_Engineer_Nodejs.pdf`
- **Tailoring:** backend-first. Skills lead with Backend → Databases → Architecture → Auth.
  Bullets promote the PostgreSQL schema design, outbox pattern, distributed audit trail and
  RabbitMQ work; frontend and AI move down but stay visible.

### 2. Full Stack Engineer · DigiPlus IT · 86%

- **Location:** Mumbai Metropolitan Region · **Salary:** not disclosed · **Deadline:** not stated
- **Link:** https://www.linkedin.com/jobs/view/4448193059/
- **Flagged "Top applicant" by LinkedIn.**
- **Why:** full-stack React + Node at his exact experience level, and DigiPlus's published
  full-stack postings ask for RAG pipelines, embeddings and vector search — an unusual overlap
  with his shipped agent work.

| Component | Weight | Score |
|---|---|---|
| Skill overlap | 40 | 35 |
| Technology overlap | 20 | 15 |
| Experience alignment | 15 | 15 |
| Seniority alignment | 10 | 9 |
| Domain relevance | 10 | 7 |
| Location suitability | 5 | 5 |
| **Total** | **100** | **86** |

- **ATS match:** 86%
- **Top matching skills:** React, Node.js, REST APIs, full-stack ownership, RAG, embeddings, LLM integration
- **Top matching technologies:** React, Next.js, Vite, Module Federation, Node.js, PostgreSQL, OpenAI/Claude
- **Missing keywords:** GraphQL, .NET, Angular, Vue.js, Selenium/Playwright, vector databases —
  **genuinely absent from the resume**, do not claim them
- **Experience match:** strong (published band 5–6 yrs; he has 6)
- **Technical match:** strong on the JS/AI side, gap on .NET and test automation
- **Risks:** medium — this specific requisition's JD could not be retrieved; the stack above
  comes from other DigiPlus full-stack postings and may not match this req
- **Recruiter confidence:** high
- **Recommendation:** strong match — verify the JD, then apply
- **Files:** `Sagar_Jha_Resume_DigiPlusIT_Full_Stack_Engineer.pdf`,
  `Sagar_Jha_Cover_Letter_DigiPlusIT_Full_Stack_Engineer.pdf`
- **Tailoring:** AI-native + full-stack. Skills lead with AI-Native → Frontend → Backend.
  Bullets promote the LLM agent v1, microfrontends/Module Federation and the CRA→Vite migration.

### 3. Software Engineer II · Indeed · 77%

- **Location:** Remote · **Salary:** ₹29,30,000–₹46,90,000/yr · **Type:** Full-time
- **Benefits listed:** health insurance, paid time off, life insurance
- **Link:** https://in.indeed.com/ (employer-sourced match email; open the "View job" link in the
  original Indeed email — the tracking URL is single-use and not reproduced here)
- **Why:** Indeed's own outreach cites his full-stack and Node.js background; remote removes the
  location constraint entirely.

| Component | Weight | Score |
|---|---|---|
| Skill overlap | 40 | 32 |
| Technology overlap | 20 | 14 |
| Experience alignment | 15 | 12 |
| Seniority alignment | 10 | 7 |
| Domain relevance | 10 | 7 |
| Location suitability | 5 | 5 |
| **Total** | **100** | **77** |

- **ATS match:** 77%
- **Top matching skills:** full-stack development, Node.js, React, PostgreSQL, system design, production ownership
- **Top matching technologies:** TypeScript, Node.js, React, PostgreSQL, Redis, AWS
- **Missing keywords:** Java, Scala, Kubernetes, Kafka, GraphQL — absent from the resume
- **Experience match:** above the band — SWE II is typically 2–5 yrs and he has 6; the salary range
  is below the Datavruti posting despite a broadly similar seniority
- **Technical match:** good
- **Risks:** medium — down-levelling. Worth asking the recruiter whether SWE III is open before applying
- **Recruiter confidence:** medium-high
- **Recommendation:** good match — apply, but raise levelling early
- **Files:** `Sagar_Jha_Resume_Indeed_Software_Engineer_II.pdf`,
  `Sagar_Jha_Cover_Letter_Indeed_Software_Engineer_II.pdf`
- **Tailoring:** product engineering and scale. Skills lead with Languages → Backend → Frontend →
  Databases → Architecture & Practices. Bullets promote platform reach (15+ products), the audit
  trail, code review/CI/CD and the Lambda race-condition debugging.

---

## Rejected

| Company | Role | Location | Score | Reason |
|---|---|---|---|---|
| Bentley Systems | Senior Software Engineer | Hybrid – Pune | 48% | Bentley's Pune senior roles are C#/.NET + ASP.NET based; **no C# or .NET anywhere in the resume**. Also 7–10 yrs required vs 6, and Pune hybrid requires relocation from Mumbai. |
| Accenture in India | Technology Architect | Mumbai | 55% | Architect-level role beyond the current profile; Accenture architect tracks typically expect 10–15 yrs. |
| Accenture in India | Custom Software Engineer (4448361224) | Mumbai | ~63% | JD unavailable. Accenture uses this one title across wildly different stacks (SAP ABAP, Data Analytics/Python, AWS serverless) with bands commonly 7.5–15 yrs. Cannot confirm a stack match. |
| Accenture in India | Custom Software Engineer (4448375367) | Mumbai | ~63% | Same as above. |
| Accenture in India | Custom Software Engineer (4448358444) | Mumbai | ~63% | Same as above. |
| Accenture in India | Custom Software Engineer (4448359838) | Mumbai | ~63% | Same as above. |

**Worth a manual look:** the four Accenture "Custom Software Engineer" reqs were rejected for
*missing information*, not for a demonstrated mismatch. Some variants of this title ask for
Python + Generative AI, which would score well. If you open one and it turns out to be the
GenAI variant, say so and a tailored pair can be generated for it.

---

## Self-review performed on every generated document

- ATS-friendly: single column, standard headings, no tables/columns/icons/graphics/emojis/text
  boxes/headers/footers; text extracts cleanly (verified by re-parsing each PDF)
- Two defects were found and fixed on revision: bullet glyphs that extracted as `(cid:127)` and
  detached from their text, and an `L&T` ampersand that rendered as `L&T;`
- No fabricated skills, technologies, employers, dates, metrics, projects, certifications or education
- Employer names and all dates identical to the source resume
- Contact details preserved
- Every metric (15+ products, 5+ products, 15+ tables, 4,000+ files, 40%, 2 weeks, 3 products)
  traced back to the source resume
- Length: resumes 2 pages, cover letters 1 page / 206–214 words (target 150–250)
