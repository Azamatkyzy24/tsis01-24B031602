# T1. Requirements baseline and Agile plan

Machine-readable source: [`requirements.csv`](requirements.csv). This file explains it.
Written before any code was generated.

## Target audience

| Audience | What they need from the site |
| --- | --- |
| Recruiters and internship mentors (QA, data analytics) | Education, skills, projects and contact in under a minute |
| KBTU teachers and supervisors | Evidence of subjects, projects and a working multilingual site |
| Classmates, Korean-course groupmates, family | A friendly introduction in Kazakh or Russian |

## User goals

1. Read the site in Kazakh, Russian or English and switch at any moment (FR-01).
2. Find education and subjects quickly (FR-03, FR-04).
3. See real projects and skills (FR-06).
4. Contact the owner without seeing private data (FR-08, NFR-03).
5. Use the site comfortably on a phone (FR-11, NFR-01).

## Scope

In scope: a static personal website with eight content blocks (intro, education, subjects,
activities, projects, plans, contact, privacy), three complete languages, a mobile menu,
a client-side contact form and launch on InfinityFree over HTTPS.

## Constraints

- Hosting: free InfinityFree plan and free subdomain; nothing may be bought.
- InfinityFree free hosting heavily restricts PHP `mail()` (most messages are rejected). Sending through an external
  SMTP service would mean storing a mail password on the server, which adds a secret to protect.
- Deadline: 6 December 2026, 23:59 (UTC+5). Individual work.
- Public repository: no secrets, no private data, also in history.
- Automated grader requires the `data-testid` and `data-section` markers in the submission guide.

## Risks

| ID | Risk | Likelihood | Impact | Mitigation |
| --- | --- | --- | --- | --- |
| RK-01 | Machine-like or wrong Kazakh/Russian translation | Medium | High | Owner (native kk/ru speaker) reviews every string |
| RK-02 | Oversharing personal data | Medium | High | Classification table in 02_content_privacy.md |
| RK-03 | AI invents achievements or facts | Medium | High | Every claim checked against owner's answers; fabricated text removed |
| RK-04 | InfinityFree HTTPS or caching problems at launch | Medium | Medium | Deploy early, test the public URL, keep a local copy |
| RK-05 | Layout breaks on small screens | Low | Medium | Automated 375 px overflow test |
| RK-06 | Deadline pressure | High | Medium | Two short iterations, must-haves first |

## Exclusions

- No login or private area (`has_auth: false`), so no private photos are published at all.
- No database, CMS, analytics, cookies or third-party scripts.
- No grades, phone number, address, ID numbers or documents.
- Languages beyond kk/ru/en (Korean is a possible later improvement).

## Backlog and iterations

| Priority | Item | Requirements | Iteration |
| --- | --- | --- | --- |
| 1 | Page skeleton, all 8 sections, semantic HTML | FR-02..FR-09, NFR-02, NFR-09 | 1 |
| 2 | Three-language dictionary and switcher | FR-01, US-01, NFR-07 | 1 |
| 3 | Responsive layout and mobile menu | FR-11, NFR-01, US-03 | 1 |
| 4 | Real content checked by owner | FR-03..FR-07, NFR-03 | 1 |
| 5 | Contact form with translated validation | FR-08, US-05 | 2 |
| 6 | Remember language, `?lang=` links | FR-10, US-07 | 2 |
| 7 | Accessibility pass: skip link, focus, reduced motion | NFR-02, US-08 | 2 |
| 8 | Security and performance pass, no external assets | NFR-04, NFR-05 | 2 |
| 9 | Projects with safe public links | FR-06, US-04 | 2 |
| 10 | Deployment to InfinityFree and hosted tests | T8 | 2 |

**Iteration 1** (4 Dec 2026, morning): items 1–4, a working local version.
**Iteration 2** (4 Dec 2026, from midday): items 5–10, quality, security and launch.

The plan allowed iteration 2 to run until the deadline (6 Dec); in practice both iterations were
completed on 4 December, as the commit dates show.

### What changed between iterations

- The first plan had a PHP contact form. InfinityFree free hosting restricts `mail()` and SMTP would need a
  stored password, so FR-08
  became a client-side form that opens the visitor's own e-mail client. It also stores no data.
- FR-10 (remember language) moved from iteration 1 to 2 because the switcher had to work first.
- No teacher checkpoint took place before submission (see [08_checkpoints.md](08_checkpoints.md)); changes in
  iteration 2 came from the agentic review, the automated tests and Aidana's own manual review.
