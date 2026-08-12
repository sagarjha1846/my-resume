# Job Digest — 12 August 2026

Sources scanned: LinkedIn, Indeed, Naukri (last 24 hours).

| | |
|---|---|
| Jobs found | 6 |
| Qualified (>= 70%) | 3 |
| Rejected | 3 |

## Limits on this scan

None of the three alert emails contained a full job description — LinkedIn, Indeed
and Naukri alerts carry only title, company, location and salary. The two LinkedIn
job pages could not be opened because `linkedin.com` is blocked by the network
egress policy in this environment.

Scores are therefore based only on the signals actually available (role family,
seniority, location, salary band, employer type). Unknown requirements are marked
unknown rather than assumed.

## Qualified

| # | Role | Employer | Location | Salary | Score |
|---|------|----------|----------|--------|-------|
| 1 | Fullstack Lead | Undisclosed — "Service based B2B Firm in IT Services Domain" | Mumbai, Hyderabad, Bengaluru | ₹28-35 LPA | 75% |
| 2 | Fullstack Lead | Undisclosed — "Firm in IT Services Sector" | Mumbai, Bengaluru | ₹26-35 LPA | 74% |
| 3 | Fullstack Lead | Undisclosed — "Foreign IT Consulting MNC" | Bengaluru | ₹31-38 LPA | 70% |

All three are Naukri TopTier early-access listings (jobIds `230726904011`,
`010726901133`, `270526900606`).

### Why one resume, not three

All three qualified listings are the same anonymised "Fullstack Lead" teaser from a
single Naukri email — no employer name, no technology list, no responsibilities.
They differ only in salary band and city. One properly tailored package serves all
three; three near-identical resumes from identical inputs would be manufactured
differentiation. The cover letter carries `[Company Name]` and `[Date]` placeholders
to fill once an employer is revealed.

## Rejected

| Role | Company | Score | Reason |
|------|---------|-------|--------|
| Senior Staff Engineer - Full Stack | Forbes Advisor, Mumbai | 69% | **Near miss.** Best skill overlap of the day, but "Senior Staff" sits ~2 levels above Senior Software Developer and typically expects 8-12 years vs 5+. Worth a manual look. |
| Architect - Chatbot | Quantiphi, Mumbai | 31% | No NLP, LLM/RAG, Python or ML framework evidence in the resume; Architect title compounds the gap. |
| Part-Time Web Developer (Shopify) | Advera, Remote | 32% | Shopify/Liquid absent from resume; role well below level. Listing contradicts itself (Remote vs In-person). |

## Files

- `Sagar_Jha_Resume_Fullstack_Lead.pdf` — 2 pages, ATS-friendly (standard headings,
  single column, no tables/graphics/headers/footers, selectable text layer)
- `Sagar_Jha_CoverLetter_Fullstack_Lead.pdf` — 1 page, ~250 words

Both are attached to the Gmail draft "Job Digest – 12 Aug 2026". No applications
were submitted and no email was sent.

## Source-resume issues needing a decision

The repo holds several resume versions that contradict each other. The generated
documents use the most complete supported content; nothing was invented to
reconcile them. Worth settling:

1. **Years of experience** — `Sagar Jha Resume.pdf` says "over 4 years";
   `My Resume.pdf` says "over 5 years". Dates run Oct 2019 to present (~6 years).
   Used "over 5 years" as the conservative supported figure.
2. **Title at Shapoorji Pallonji Finance** — two files say Senior Software
   Developer, `SagarJhaMernResume.docx` says Lead Engineer. Kept Senior Software
   Developer; the Lead title was not claimed.
3. **Email typo** — three files print `sagar,jharavi@gmail.com` with a comma.
   Corrected to `sagar.jharavi@gmail.com` in the generated documents; the source
   files still need fixing, as a comma there breaks recruiter replies and some ATS
   parsers.
4. **Unwritten project** — `My Resume.pdf` contains the fragment "AI-Powered
   Contextual Generation App" with no description, dates or technologies. It was
   omitted rather than guessed at. Writing it up is likely the highest-value
   addition available, given how many alerts are AI-oriented.
5. **Education dates** — `My Resume.pdf` shows 06/2019 - 08/2019 for a BE, clearly a
   typo. Used Jun 2015 - Aug 2019.

Separately: the LinkedIn headline on this account advertises Gen AI / LLM agent work
that appears in no resume in this repo. Nothing was written from it — the resume is
the only source of truth. If that experience is real, adding it to the resume would
materially change scoring on AI-oriented roles.
