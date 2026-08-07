# ATS Optimization Report — Version 1, AI Full-Stack Engineer

**Date:** 2026-08-07
**Source:** LinkedIn job alert (jobalerts-noreply@linkedin.com, 2026-08-06)
**Job link:** https://www.linkedin.com/jobs/view/4437280533/
**Base resume used:** `SA1135_1_7932 (1).pdf` (most current version in repo — 6 yrs, SUCH AI, AI-native)

## Important limitation

The LinkedIn alert email contained **only** the role title, company, location, and link. The full
job description at the LinkedIn URL returned **HTTP 403** to automated fetch, and the posting was
not retrievable from Version 1's careers site or via web search. **No job-description text was
available.**

Everything below is therefore scored against:
- the role title (**AI Full-Stack Engineer**),
- the company and location (**Version 1, Mumbai Metropolitan Region**),
- the criteria in Sagar's own saved LinkedIn job alert, which this posting was matched against:
  *"Full-stack engineer with backend architecture focus (Node.js, PostgreSQL, microservices) who's
  AI-native — built and shipped an LLM agent with orchestration, tool use, and RAG. Looking for
  roles building AI-powered products or agentic systems, not just using AI tools. 6 years
  experience, Mumbai-based."*

**No JD requirements, responsibilities, salary, visa terms, education requirements, or deadline
were invented.** Open the posting and re-verify before applying.

## Fit score

| Dimension | Weight | Score | Notes |
|---|---|---|---|
| Skill overlap | 40% | 33/40 | Full-stack + AI/LLM engineering both present and deep. Unverified against actual JD. |
| Technology overlap | 20% | 16/20 | Node.js, React/Next.js, TypeScript, PostgreSQL, AWS, LLM stack all on resume. |
| Experience alignment | 15% | 13/15 | 6 years, matches a mid-to-senior engineer title. |
| Seniority alignment | 10% | 9/10 | "Engineer" (not Principal/Staff/Architect) — well matched. |
| Domain relevance | 10% | 6/10 | Version 1 is an enterprise technology services firm; Sagar's background is enterprise/fintech product engineering. Plausible but unconfirmed. |
| Location suitability | 5% | 5/5 | Mumbai Metropolitan Region; Sagar is Mumbai-based. |
| **Overall** | **100%** | **82%** | **Accepted** (threshold 70%) |

No deductions applied — no mandatory certification, work-authorization, visa, or language
requirement was visible, because no JD text was available. This is an absence of evidence, not a
confirmed absence of requirements.

## ATS match: 82% (estimated, JD-blind)

### Top matching skills
- Full-stack ownership (API and data model through frontend)
- LLM agent design and delivery (orchestration, tool use, prompt and context management)
- Backend architecture (microservices, event-driven, outbox pattern)
- Authentication, RBAC, and approval-engine design
- PostgreSQL schema and data modeling

### Top matching technologies
- TypeScript, JavaScript, Node.js, Express, NestJS
- React, Next.js, Vite, Module Federation
- PostgreSQL, Redis, RabbitMQ
- AWS (Lambda, S3, Amplify, Cognito)
- OpenAI, Claude, Grok; RAG and embeddings

### Potentially missing keywords
Cannot be determined — no JD text. Common gaps against typical AI full-stack postings, based on
what is *absent from the resume*:
- Docker / Kubernetes — not on the resume
- Kafka — not on the resume (RabbitMQ is)
- Vector databases by name (Pinecone, pgvector, Weaviate) — resume says "RAG and embeddings" only
- Azure / GCP — resume shows AWS only
- LangChain / LlamaIndex / agent frameworks by name — not on the resume
- Terraform / IaC — not on the resume

### Experience match
Strong. 6 years, currently in an AI-native full-stack role, with the specific "shipped an LLM
agent" experience that distinguishes this profile from generic full-stack candidates.

### Technical match
Strong on Node.js / TypeScript / React / PostgreSQL / AWS / LLM integration.
Unproven on containers, orchestration, and non-AWS clouds.

### Potential risks
- **Medium — JD unverified.** The posting may require technologies absent from the resume (see
  above), a different seniority band, or a compensation range that does not fit.
- **Low — tenure.** SUCH AI started November 2025; a recruiter may ask about the short current tenure.
- **Low — AI depth framing.** The agent shipped to *pre-production*, not general availability. The
  resume and cover letter both state this accurately; do not let it be read as a GA launch.

### Recruiter confidence
High, conditional on the JD matching the title.

### Recommendation
**Strong match — apply after reading the actual job description.** Verify the required stack and
seniority on the posting; if it demands Kubernetes, Kafka, or Azure as hard requirements, the score
drops materially.

## Self-review checklist

- [x] ATS friendly — single column, standard headings, no tables, columns, icons, graphics, emojis, text boxes, headers, or footers
- [x] Text extracts cleanly from the PDF
- [x] No fabricated information — every line traces to `SA1135_1_7932 (1).pdf`; contact URLs from `Sagar Jha Resume.pdf` / `My Resume.pdf`
- [x] No duplicated bullets
- [x] No keyword stuffing — terminology mirrored naturally, no JD text copied
- [x] Employer names unchanged
- [x] Dates unchanged
- [x] Strong action verbs (Designed, Built, Generalized, Replaced, Delivered, Migrated, Integrated)
- [x] Consistent tense
- [x] Contact details preserved
- [x] Technologies truthful
- [x] Recruiter friendly and skimmable
- [x] Length: 2 pages

## Tailoring applied (vs. base resume)

- Headline changed to **"AI-Native Full-Stack Engineer · TypeScript · Node.js · React/Next.js · LLM Agents"**
- Summary rewritten to lead with the LLM agent delivery and AI-native stack before the platform work
- Skills reordered: **AI & LLM Engineering moved to first**, Backend promoted above Frontend
- SUCH AI bullets reordered: PostgreSQL microservice/outbox bullet promoted above the auth bullet to
  strengthen the backend-architecture signal named in the alert criteria
- Older roles (Pangea, Avotrix, Techera) condensed to one line each
- No content added, removed, or altered in substance
