# Exact initial prompt

Tool: Claude (claude.ai, agent mode with code tools) · Model: Claude Opus 5.5 · Date: 2026-12-04, 10:27 (UTC+5)

The prompt was this exact message. Three files were attached to it:
`tsis01-template.zip`, `TSIS_01_Submission_Guide.pdf` and `Lesson_14_-_Software_Engineering_-_TSIS_01.pdf`
(the course brief, the submission guide and the repository template). A screenshot of the
MS Teams assignment page was attached too.

```
let's do this assignment
```

The assistant then asked nine questions about the content (group, high school, subjects,
achievements, activities, projects, plans, contact, photo). The site was generated from
the requirements (`docs/requirements.csv`) and the design (`docs/03_design.md`), which
were written before any code. The context the assistant used is listed in `ai/exchange-01.md`.

# First usable output

`docs/evidence/first-output/` holds a copy of `src/` exactly as the first working version
was generated, with screenshots `first-output_desktop_en.png` (1280 px, English) and
`first-output_mobile_kk.png` (375 px, Kazakh). The version was usable: all eight sections, three
languages, mobile menu and form validation worked. It still had TODO markers where personal facts
had not yet been confirmed by Aidana (high school, completed subjects, e-mail). These were filled
in later and are not invented.
