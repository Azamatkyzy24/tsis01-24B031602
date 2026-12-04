# TSIS #01 personal website

A trilingual (Kazakh, Russian, English) personal website, built through a documented
vibe-coding workflow: requirements → design → AI-assisted implementation → testing → agentic
review → launch.

## Student

- **Name:** Azamatkyzy Aidana
- **Student ID:** 24B031602
- **Group:** Software Engineering practice, Tuesday 13:00–16:00
- **Programme:** Information Systems, Kazakh-British Technical University (KBTU)
- **Course:** Software Engineering, TSIS #01

## Links

- **Website (HTTPS):** https://24b031602.freedev.app/
- **Repository:** https://github.com/Azamatkyzy24/tsis01-24B031602
- **Release:** tag `v1.0`
- **AI / vibe-coding platform:** Claude (claude.ai), model Claude Opus 5.5. Exchanges are in [`ai/`](ai/)

## Scope

One main page with eight sections (`intro`, `education`, `subjects`, `activities`, `projects`,
`plans`, `contact`, `privacy`) and a 404 page. Three complete languages with a switcher on
every page, a responsive layout from 375 px, a client-side contact form (opens the visitor's
e-mail app, stores nothing) and no login. See [`docs/01_requirements.md`](docs/01_requirements.md)
for the scope, exclusions and acceptance criteria.

## How to run

```bash
python3 -m http.server 8765 --directory src        # then open http://localhost:8765
```

Automated checks (Chromium via Playwright + axe-core):

```bash
pip install playwright && python3 -m playwright install chromium
cd tests && npm install && cd ..
python3 tests/run_checks.py http://localhost:8765            # local
python3 tests/run_checks.py https://24b031602.freedev.app         # hosted site
```

Deployment: upload the **contents** of `src/` (including the hidden `.htaccess`) to `htdocs/`
in the InfinityFree File Manager. Details in [`docs/06_deployment.md`](docs/06_deployment.md).

## Repository map

```
README.md            this file
AGENTS.md            rules for AI agents and contributors: scope, commands, conventions, acceptance criteria
LICENSES.md          source, owner and licence of every item
submission.json      data for the submission form
src/                 the website exactly as uploaded to htdocs
  index.html, 404.html, .htaccess, favicon.svg, css/style.css, js/app.js, js/i18n.js
tools/               sync_fallback.py (translation check, English fallback generator)
tests/               run_checks.py (automated checks), results_*.json
docs/
  01_requirements.md … 08_checkpoints.md   T1–T8 documentation
  requirements.csv   FR, NFR, user stories, acceptance criteria
  tests.csv          executed tests and traceability to acceptance criteria
  diagrams/          Mermaid sources, wireframes (SVG), rendered PNGs
  evidence/          initial prompt, first output, test screenshots, launch screenshots
ai/                  exchange-01.md … AI exchanges (prompt, full response, evaluation)
submission/          01_Report.pdf, 02_Source.txt, 03_AI_Evidence.pdf, 04_Demo.txt, 05_presentation.pptx
```

> This repository is public. Never commit passwords, tokens, test logins or private data.
> Every hosting platform and public URL used in this project must work over HTTPS.
