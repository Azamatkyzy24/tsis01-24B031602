---
id: 2
date: 2026-12-04
tool: Claude (claude.ai, agent mode with file and shell tools)
model: Claude Opus 5.5
stage: implementation
---
## Prompt summary

Aidana answered the nine content questions from exchange 01 and attached a screenshot of the
public GitHub repository of her Web Development team project (Academic Mobility Portal). The
assistant replaced every placeholder with these facts in all three languages.

## Exact prompt

Attachment: screenshot of `github.com/yu1op-pro/WebProject` (public; README describes the
Academic Mobility Portal, Angular + Django).

```text
1. Group: Tuesday 13:00-16:00. 2. Previous high school: School-Gymnasium No. 86 named after Gabit Musrepov.  3.Algorithms and Data Structures, Computer Architecture, Databases, Object-Oriented Programming and Design, Web Development, IT Infrastructure and Computer Networks. 4.Won a grant for Java Development with AI Tools course with EPAM x TechOrda directed by AstanaHub,and learning it since November (it will end ~June), Completed the course "White Hacker" on Stepik with 93%. Defended OOP Final team project with 100% points where I was the team leader. 5. the Korean course at the Embassy's Education Center, gym, reading. 6.GymFlow, intro to ML project, this Web project and Smart Campus project too. Don't need to name classmates. 7.. QA / data analytics internship, possibly grad study in Korea 8.aid_azamatkyzy@kbtu.kz, linkedin www.linkedin.com/in/aidana-azamatkyzy-b97779350, 9.Don't need to add a photo.
```

## Complete response

The assistant changed `src/js/i18n.js` (115 keys in kk/ru/en) and `src/index.html`. It re-ran the
automated checks (23 passed, 0 failed) and sent two screenshots (Kazakh desktop, Russian
mobile). Its reply:

> All your answers are now on the site, and all 23 automated checks pass (0 TODO markers left). The two previews show the Kazakh version on desktop and the Russian version on a phone.
>
> **What changed:**
> - **Education:** School-Gymnasium No. 86 named after Gabit Musrepov.
> - **Subjects:** your 6 completed subjects, plus this semester's 4.
> - **Achievements:** the EPAM x TechOrda grant (Astana Hub, Nov 2026 – ~June 2027), team leader of the OOP final project, and the Stepik "White Hacker" and "Software Testing from Scratch" courses.
> - **Hobbies:** Korean, gym and reading.
> - **Projects:** Smart Campus, GymFlow, the ML project, **Academic Mobility Portal** (linked to the public `yu1op-pro/WebProject` repo) and this website. No classmates are named.
> - **Contact:** your KBTU e-mail and LinkedIn. **Plans:** a QA/data internship and a possible master's in Korea.
>
> **Please check three things:**
> 1. **I left out "93%" and "100% points."** The brief forbids publishing grades, and course scores are close enough that a grader could count them. If you want them back, tell me and I'll add them.
> 2. **Group:** I put "Tuesday 13:00–16:00", as you wrote. If you also have an official group code (like "IS-2403"), send it, because the form probably expects that.
> 3. **Kazakh and Russian wording:** the brief says you must review the translations yourself. Read through both previews and send me anything that sounds unnatural.
>
> The WebProject repo belongs to a teammate. It's already public, but it's polite to tell them you're linking to it.
>
> **Next:** I'll write the testing, deployment and reflection documents and build the report PDF, the AI-evidence PDF and the presentation. To get the remaining real AI exchanges, send these prompts one at a time in your own words:
> - **testing:** "run all the tests and fill in tests.csv"
> - **debugging:** paste anything that looks wrong once you open the site on your phone, or "check the hosted site for errors" after you deploy
> - **refactoring:** "refactor the code to make the translations easier to maintain"

## Output used

- New texts in kk/ru/en for the high school, 6 completed subjects, 3 achievements, 3 hobbies,
  the Academic Mobility Portal project, plans, contact and LinkedIn (commit `28c7666`).
- Updated privacy classification, README and `submission.json` (commit `4ac5027`).

## Problems found

- The assistant first planned to list the EPAM course under hobbies. Aidana's answer showed it is a
  won grant, so it was moved to achievements.
- The scores "93%" and "100% points" were not published, because the brief forbids grades. This was flagged to Aidana for her decision.
- "Group: Tuesday 13:00-16:00" is a practice time slot, not a group code. This was flagged for confirmation.
- Kazakh and Russian texts were written by the AI. They must be reviewed by Aidana (a native speaker); see exchange notes in later commits.
- After the update, the Education card stretched to the height of the Subjects card and left a large empty area.
  Fixed with `align-items: start` on the grid.

## Changes made

Commits `28c7666` (content), `4ac5027` (docs), `70ce650` (test results).

## Verification sources

- Aidana's own answers (this prompt) and the public README of `yu1op-pro/WebProject` (screenshot).
- `python3 tests/run_checks.py http://localhost:8765`: 23 passed, 0 failed (T-17 confirms no
  TODO left and all 115 keys exist in three languages; T-25 confirms the HTML fallback equals English).
- Width check at 320–1280 px in all languages: no horizontal overflow.
