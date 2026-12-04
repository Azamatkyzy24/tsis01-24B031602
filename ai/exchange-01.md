---
id: 1
date: 2026-12-04
tool: Claude (claude.ai, agent mode with file and shell tools), attached to the claude.ai Project "Aidana"
model: Claude Opus 5.5
stage: planning
---
## Prompt summary

Started the assignment. Attached the course template, the submission guide, the TSIS 01 brief
and a screenshot of the MS Teams assignment page, and asked the assistant to do the assignment.

## Exact prompt

Attachments: `tsis01-template.zip`, `TSIS_01_Submission_Guide.pdf`,
`Lesson_14_-_Software_Engineering_-_TSIS_01.pdf`, screenshot of the Teams assignment page
(deadline 6 December 2026 23:59, 8 points, "Full AI use allowed").

```text
let's do this assignment
```

## Complete response

The assistant read both PDFs and the template. It first sent this message:

> Let's do it. I've read both PDFs and the template. Here's the split, given the Sunday 23:59 deadline:
>
> **What I'll build now:** the full repo (site in kk/ru/en with all the required `data-testid`/`data-section` markers, every `docs/*.md`, requirements.csv, Mermaid diagrams and wireframes, AGENTS/README/LICENSES, submission.json, AI exchange logs from this real chat). I'll also run **real** automated browser tests on the site (375 px, language switching, alt text, links) so tests.csv has genuine results.
>
> **What only you can do:** create the GitHub repo and push, set up InfinityFree and upload `src/`, run one manual test with a classmate, fill in the supervision checkpoints that actually happened, and submit the MS Form. The guide says to report only real tests and checkpoints, so I'll leave those rows marked clearly for you to fill in. I won't invent them.
>
> **I need this from you (short answers are fine):**
> 1. **Group** (e.g. IS-2403)?
> 2. **Previous high school**: name and city
> 3. **Completed KBTU subjects**: 5–8 you want listed (e.g. Databases, OOP, Intro to ML…)
> 4. **Achievements**: any olympiads, certificates, scholarships? (I know about the Stepik "Software Testing from Scratch" course)
> 5. **Activities and hobbies** to show. I'm thinking the Korean course at the Embassy's Education Center, gym, reading, and the EPAM Java course. Anything to add or remove?
> 6. **Projects** to list. My plan is the Smart Campus Room Availability Checker (with your public GitHub `Azamatkyzy24`), GymFlow, and the ML group project. Is it OK to name classmates, or should it just say "team of 5"?
> 7. **Future plans**: e.g. QA / data analytics internship, possibly grad study in Korea?
> 8. **Contact**: which email should I use? Should I add LinkedIn too? There will be no phone number.
> 9. **Photo**: do you want one? If yes, attach it. If not, I'll use an initials avatar.
>
> I'll start with the requirements, design and site structure while you answer.

While waiting, it wrote the requirements, privacy and design documents, diagrams, the first
version of the site, the automated checks, README, AGENTS.md and LICENSES.md (in that order, each
as its own commit). It then ended the turn with this message:

> The groundwork is in place, but the site still has TODO markers where your personal facts go. I'm waiting on your answers to the 9 questions above to fill them in.
>
> **Done so far** (as small commits in a local repo you'll push later):
> - **T1 requirements:** 11 functional and 9 non-functional requirements, 8 user stories, 12 Given/When/Then acceptance criteria, two iterations and a risk table. I checked one design claim before relying on it: InfinityFree severely restricts PHP mail() on free hosting, and most messages sent that way are rejected. That's why the contact form opens the visitor's own email app instead.
> - **T2 privacy:** a public/private/omitted table for every personal detail (no GPA, schedule or classmates' names).
> - **T3 design:** a sitemap, desktop and mobile wireframes, sequence, class and component diagrams in Mermaid, and 3 design decisions with trade-offs.
> - **The site:** one page with all 8 required sections, a KK/RU/EN switcher and a mobile menu. It also has a contact form that shows its error messages in the current language, and a 404 page.
> - **T6 tests:** 24 automated browser checks, including an accessibility scan. 19 pass. The 3 that fail are failing only because of the TODO markers, so they'll pass once your answers are in.
> - **First usable output:** a copy of the first version with screenshots in `docs/evidence/`, plus README, AGENTS.md and LICENSES.md.
>
> An independent AI reviewer is checking the code against the requirements right now. Its findings will become the accepted, corrected and rejected table the assignment asks for (T7).
>
> **Two things for you:**
> 1. **Answer the 9 questions.** That unblocks everything else.
> 2. **Keep sending your prompts in this chat.** Each of your messages and my reply is a real AI exchange for the `ai/` folder. You need at least 6, covering planning, implementation, testing, debugging, refactoring and review. Your answers will be the implementation exchange. After that, short prompts like "run the tests and fix what fails" or "refactor the CSS" cover the rest honestly.

The generated files themselves are in the repository history (commits `e4f8419` … `a3743ff`),
not repeated here.

## Output used

- The split of work (what AI does, what Aidana must do herself) and the nine content questions.
- `docs/requirements.csv` and `docs/01_requirements.md` (T1), `docs/02_content_privacy.md` (T2),
  `docs/03_design.md` and `docs/diagrams/*` (T3), the first version of `src/` (T4/T5),
  `tests/run_checks.py` (T6).

## Problems found

- The assistant did not know some facts (high school, completed subjects, e-mail, group). It left
  clearly marked `TODO` placeholders instead of inventing them. The automated checks fail on these on purpose.
- It suggested "grad study in Korea" as an example plan. This is only a question, not a fact, and it is not on the site.
- Its first idea for the contact form was PHP. It checked the hosting limits and changed to a `mailto:` form (DD-02).

## Changes made

The placeholders stay until Aidana answers the questions. Her answers and the content update are in exchange 02.

## Verification sources

- Course brief and submission guide (attached PDFs).
- InfinityFree forum: PHP `mail()` is heavily restricted on free hosting.
- First run of `tests/run_checks.py`: 19 passed, 3 failed (placeholders), saved in commit `b35b46e`.
