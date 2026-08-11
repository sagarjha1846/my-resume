# Job Digest & ATS Report — 11 August 2026

**Source of truth:** `SA1135_1_7932 (1).pdf` (most current resume in this repo — 6 years, SUCH AI present role).
Two projects (Invoice Management & Approval Workflow, OTP-based MFA Service) were drawn from `My Resume.pdf` in the same repo.
No content outside these resumes was invented.

## Summary

| | |
|---|---|
| Job alert emails found (last 24h) | 2 (LinkedIn ×1 digest, Indeed ×1 match) |
| Job listings extracted | 5 |
| Unique jobs after dedup | 4 |
| Qualified (≥70%) | 4 |
| Rejected (<70%) | 0 |

**Deduplicated:** *Senior Software Engineer – Fullstack* appeared twice — once under **Fospha** and once under **Blenheim Chalcot India**. Same role, same Greenhouse job description (IDs 8068993 / 8068992); Fospha is a Blenheim Chalcot venture. Merged into one entry with both application links.

## Data-quality caveat

The network egress proxy in this environment blocks `linkedin.com`, `greenhouse.io`, `indeed.com` and `bebee.com`. Full job descriptions could **not** be fetched directly. JD detail below was reconstructed from web-search result summaries of the same postings, plus the alert email content. **Confidence varies by job and is stated per entry — verify requirements on the live posting before applying.**

---

## 1. Nova Labs — Founding Engineer

- **Location / Mode:** Mumbai & Bangalore, Hybrid
- **Type:** Full-time
- **Fit score:** **87%**
- **ATS match:** 88%
- **Deadline:** 19 August 2026 (per the Internshala mirror of this posting)
- **Apply:** https://www.linkedin.com/jobs/view/4451312281/
- **JD confidence:** Medium — reconstructed from an Internshala listing for "Nova Labs / Founding Engineer / Mumbai / Hybrid / agentic AI for financial institutions". Very likely the same req, not confirmed.

**One-line reason:** Agentic AI *plus* financial-services domain is the exact overlap of his last two roles — the strongest match in the batch.

**Score breakdown**

| Dimension | Weight | Score |
|---|---|---|
| Skill overlap | 40 | 37 |
| Technology overlap | 20 | 17 |
| Experience alignment | 15 | 15 |
| Seniority alignment | 10 | 3 |
| Domain relevance | 10 | 10 |
| Location suitability | 5 | 5 |
| **Total** | **100** | **87** |

**Top matching skills:** LLM orchestration & agent tooling · agentic AI platform work · PostgreSQL schema design · TypeScript · React · secure financial data handling (Argon2, asymmetric JWT, RBAC, audit trail, VAPT) · foundational architecture ownership · full-stack breadth

**Missing / weaker keywords:** AWS CloudFormation (resume has Lambda, S3, Amplify, Cognito — not IaC) · Python as a primary backend language (listed, no production depth shown) · ML/model training (resume is LLM-application layer, not modelling)

**⚠ Major flag — verify before applying:** the mirrored listing states **₹3,60,000/year** and **"no experience required"** (fresher-level). That is far below a 6-year profile. Fit on *skills* is excellent; fit on *level and compensation* is not. Confirm the actual band and seniority with the company before spending time on this one. The 10-point seniority deduction above reflects this.

**Risk:** Medium (compensation/level mismatch, not capability)
**Recruiter confidence:** High on capability
**Recommendation:** Strong technical match — **clarify level and comp first**

**Files:** `Sagar_Jha_Resume_NovaLabs_FoundingEngineer.pdf` · `Sagar_Jha_CoverLetter_NovaLabs_FoundingEngineer.pdf`

---

## 2. Fospha (Blenheim Chalcot) — Senior Software Engineer, Fullstack

- **Location / Mode:** Mumbai (company spans London, Mumbai, Austin)
- **Type:** Full-time
- **Fit score:** **82%**
- **ATS match:** 84%
- **Deadline:** Not stated
- **Apply:** https://www.linkedin.com/jobs/view/4441316677/ (Fospha) · https://www.linkedin.com/jobs/view/4442110914/ (Blenheim Chalcot listing of the same role)
- **JD confidence:** High — consistent detail recovered for both Greenhouse postings.

**One-line reason:** Senior full-stack ownership with real React/Next.js depth and an AI-first team model he already works in; the gap is that their backend is Python.

**Score breakdown**

| Dimension | Weight | Score |
|---|---|---|
| Skill overlap | 40 | 34 |
| Technology overlap | 20 | 12 |
| Experience alignment | 15 | 15 |
| Seniority alignment | 10 | 10 |
| Domain relevance | 10 | 6 |
| Location suitability | 5 | 5 |
| **Total** | **100** | **82** |

**Top matching skills:** React / Next.js · full-stack ownership design→production · microservices · SQL & PostgreSQL (modelling, query optimization, indexing) · REST APIs · system design & infrastructure input · CI/CD, monitoring, incident response · 6 yrs vs 5+ required · AI-first working style (uses LLMs daily, shipped an agent)

**Missing / weaker keywords:** **Python-based backend microservices** (their stated backend; his production backend is Node.js / NestJS / TypeScript) · **dbt** (listed as strong plus — absent) · **GraphQL** (absent; REST only) · marketing-measurement / adtech domain

**Risk:** Medium — the Python backend requirement is the single real blocker. The cover letter names this openly rather than papering over it.
**Recruiter confidence:** Medium-High
**Recommendation:** Apply — strong on everything except backend language

**Files:** `Sagar_Jha_Resume_Fospha_SeniorSWE_Fullstack.pdf` · `Sagar_Jha_CoverLetter_Fospha_SeniorSWE_Fullstack.pdf`

---

## 3. Solar Ladder — Software Developer

- **Location / Mode:** Remote
- **Type:** Full-time · ₹7,00,000 – ₹9,00,000 / year
- **Benefits (from the alert):** Provident Fund, work from home, health insurance, paid sick time, flexible schedule, paid time off
- **Fit score:** **79%**
- **ATS match:** 90% (stack match is near-exact; score is held down by level and domain)
- **Deadline:** Not stated
- **Apply:** Indeed listing — link in the source email *"Software Developer @ Solar Ladder"* (10 Aug 2026). The Indeed tracking URL is single-use; open it from the email rather than copying it.
- **JD confidence:** Medium-Low — only stack keywords (React, Node.js, JavaScript, remote collaboration) and the comp band were recoverable.

**One-line reason:** Closest pure stack match — Node.js, React, PostgreSQL, remote — but pitched below his current level and pay.

**Score breakdown**

| Dimension | Weight | Score |
|---|---|---|
| Skill overlap | 40 | 36 |
| Technology overlap | 20 | 18 |
| Experience alignment | 15 | 12 |
| Seniority alignment | 10 | 5 |
| Domain relevance | 10 | 3 |
| Location suitability | 5 | 5 |
| **Total** | **100** | **79** |

**Top matching skills:** Node.js · React · JavaScript / TypeScript · PostgreSQL · REST APIs · AWS · end-to-end feature ownership · web + mobile delivery

**Missing / weaker keywords:** solar / cleantech / renewable-energy domain · field-operations or CRM domain exposure · title and comp band sit below a 6-year senior profile

**Risk:** Low technically; the real question is whether the level and ₹7–9L band are acceptable.
**Recruiter confidence:** High
**Recommendation:** Apply only if remote-first and the company stage outweigh the comp band

**Files:** `Sagar_Jha_Resume_SolarLadder_SoftwareDeveloper.pdf` · `Sagar_Jha_CoverLetter_SolarLadder_SoftwareDeveloper.pdf`

---

## 4. Air Media — AI Systems Engineer

- **Location / Mode:** Mumbai
- **Type:** Not stated
- **Fit score:** **72%** (provisional)
- **ATS match:** 75% (provisional)
- **Deadline:** Not stated
- **Apply:** https://www.linkedin.com/jobs/view/4450572862/
- **JD confidence:** **Low — the job description could not be retrieved at all.** Scored from the job title, the company, and the LinkedIn "Top applicant" signal only. Treat this entry as a lead to research, not a scored match.

**One-line reason:** His shipped LLM agent and RAG/multi-provider work fit an AI-systems title well, but the role could equally mean ML modelling, which he has not done.

**Score breakdown**

| Dimension | Weight | Score |
|---|---|---|
| Skill overlap | 40 | 28 |
| Technology overlap | 20 | 13 |
| Experience alignment | 15 | 11 |
| Seniority alignment | 10 | 8 |
| Domain relevance | 10 | 7 |
| Location suitability | 5 | 5 |
| **Total** | **100** | **72** |

**Top matching skills:** LLM agent design shipped to pre-production · orchestration, tool use, memory · prompt & context management · RAG and embeddings · multi-model providers (OpenAI, Claude, Grok) · event queues, idempotency, retries, dead-letter queues · distributed audit trail · production monitoring

**Missing / weaker keywords:** ML frameworks (PyTorch, TensorFlow) · model training / fine-tuning · MLOps pipelines · data science and statistics · vector-database products by name · media / adtech domain

**Note on domain:** he did work on a PLC-based platform at **Avotrix Technology (Sony Pictures Networks)** — a media organisation — which is the only media-adjacent line on the resume. It is QA/web support work, not AI, so it earns partial domain credit only.

**Risk:** High — unknown requirements; if the role is modelling-heavy this is a poor fit
**Recruiter confidence:** Medium
**Recommendation:** Read the live posting first, then send. Materials are prepared and the cover letter names the application-vs-modelling distinction directly.

**Files:** `Sagar_Jha_Resume_AirMedia_AISystemsEngineer.pdf` · `Sagar_Jha_CoverLetter_AirMedia_AISystemsEngineer.pdf`

---

## Recurring gaps across this batch

These showed up in more than one posting and are worth closing deliberately:

1. **Python backend depth** — appeared as a core requirement at Fospha and in Nova Labs' stack. Python is on the resume as a language but no production backend work evidences it. This is the highest-leverage gap in the batch.
2. **Infrastructure as code** — AWS CloudFormation / Terraform absent; AWS experience is service-level (Lambda, S3, Amplify, Cognito).
3. **Containers & orchestration** — Docker and Kubernetes appear nowhere on the resume and are near-universal in senior backend postings.
4. **GraphQL** — REST only.
5. **ML/data tooling** — dbt, and the modelling side of AI (PyTorch/TensorFlow, fine-tuning, MLOps).

## Self-review checklist (applied to all 8 documents)

- ATS-friendly: single column, no tables, no columns, no icons, no graphics, no emojis, no text boxes, no headers/footers, standard headings — verified
- Text extracts cleanly from every PDF (checked programmatically)
- No fabricated skills, employers, dates, metrics, projects, certifications or education
- Employer names and all dates identical to the source resume
- Contact details preserved on every document
- Resumes 2 pages; cover letters 1 page, 205–221 words (target 150–250)
- Each resume substantively re-tailored — summary rewritten, skills regrouped and reordered, bullets reordered and reworded, projects selected per role
- Revision pass applied: three claims that drifted beyond resume support (remote/async working style, "used daily by business teams", "translating manual workflows into agent-executable tools") were rewritten to resume-backed wording
