# T7. AI workflow and agentic review

## AI workflow

All AI work used **Claude (claude.ai, agent mode with file and shell tools), model Claude Opus 5.5**.
Each exchange is saved in [`ai/`](../ai/) (seven exchanges; 07 is the visual redesign after launch) with the exact prompt, the complete response and an evaluation.

Context engineering: the assistant did not start from a vague prompt. It received the course
brief, the submission guide and the template. Before generating code, requirements
(`docs/requirements.csv`) and the design (`docs/03_design.md`) were written, and I answered
questions about my real facts. The reviewer agent got the requirements file, the design file,
the grader's hard rules, the hosting constraints and the test script. These are listed in the prompt in
[`ai/exchange-06.md`](../ai/exchange-06.md).

## How the exchanges came about

After the first exchanges, the assistant told me which workflow stages still had no exchange and gave example
prompts (exchange 02, end of the reply). I did not stage those exchanges with prepared answers. The testing and
debugging exchanges (03, 04) came from real problems I found myself in the preview: wrong Kazakh and Russian
wording and a footer link that seemed dead. For refactoring (05) I used the suggested wording ("refactor the code
to make translations easier to maintain") because it described a real maintenance problem: changing one sentence
meant editing three places. The redesign (07) was my own idea after launch.

## Context given to the agent

A separate reviewer agent was started. It had not seen the code being written. It was given:

- the repository map (`src/` file list) and an instruction to only review, not edit;
- `docs/requirements.csv` (FR, NFR, US, AC) and `docs/03_design.md`;
- the grader rules from the submission guide (`data-testid`, `data-section`, meta tags, alt text, 375 px, HTTPS, privacy);
- the hosting constraint (InfinityFree, PHP `mail()` restricted);
- the test script `tests/run_checks.py` and a running local server, so it could verify claims;
- the required output format: numbered findings with file, lines, category, severity, problem and fix.

The agent returned 12 findings (R-01 … R-12), none high severity. **Each finding was checked
by hand before a decision was made.** For example, R-01 was reproduced by submitting the form with
JavaScript disabled, and R-04 by opening `?lang=ru` and reading `localStorage`.

## Review findings

| ID | Suggestion | Decision | Reason | Evidence (commit, file, test) |
| --- | --- | --- | --- | --- |
| R-01 | Without JS the form submits as GET and puts the message in the URL; hide the form when JS is off | accepted | Reproduced: URL became `/?name=…&message=…`. That breaks FR-08 and the privacy promise | commit `e30e5e0`, `src/css/style.css` (`.js .form`), test T-24 |
| R-02 | Add a Content-Security-Policy and HSTS | corrected | CSP added, but with `form-action 'none'` instead of `'self' mailto:` because the form never submits (the e-mail app is opened by `location.href`, not by a form submission). HSTS is postponed until HTTPS on the free subdomain is checked; a wrong HSTS cannot be undone quickly for visitors | commit `7182e86`, `src/.htaccess`, hosted check in 06_deployment.md |
| R-03 | English fallback text in HTML drifted from the `en` dictionary; add a test | accepted | Four differences confirmed. A new automated check stops it from happening again | commits `e30e5e0`, `b1dc6b5`, test T-25 |
| R-04 | `?lang=` and auto-detected language were saved permanently | accepted | Confirmed in `localStorage`. A shared link should not overwrite the visitor's own choice, and the privacy text says only "your choice" is saved | commit `5096ddf`, `src/js/app.js` `apply(lang, persist)`, test T-12 |
| R-05 | Navigation has no Privacy link (FR-11) | accepted | FR-11 requires a link to every section | commit `e30e5e0`, `src/index.html`, key `nav.privacy` |
| R-06 | 404 page has no navigation and no menu button | accepted | Keeps the header consistent; the grader may open 404 too | commit `28af357`, `src/404.html` |
| R-07 | Give language buttons `aria-label="Қазақша"` etc. | corrected | Applied exactly as suggested, the axe scan (T-15) then **failed** with `label-content-name-mismatch` (WCAG 2.5.3): the accessible name must contain the visible text "KK". Changed to `aria-label="KK — Қазақша"` | commit `e30e5e0`, test T-15 |
| R-08 | Hard-coded colours break the custom-property convention | accepted | Matches AGENTS.md conventions; also makes dark mode consistent | commit `e30e5e0`, `--danger`, `--overlay-shadow` |
| R-09 | Comment refers to a non-existent `check_i18n.py` | accepted | Misleading comment | commit `28af357`, `src/js/i18n.js` line 2 |
| R-10 | Reveal animation hides content (opacity 0); also move scripts to end of body | corrected | Opacity removed, animation is now transform-only, so content is never invisible. Moving the scripts was **not** done: `defer` in `<head>` already runs after parsing, so it would not remove the short English → Kazakh switch | commit `e30e5e0`, `src/css/style.css` |
| R-11 | Privacy doc says student ID is omitted, but the repo URL shows it | accepted | The doc was inaccurate; the repo name is required by the course | commit `b1dc6b5`, `docs/02_content_privacy.md` |
| R-12 | Add 7-day cache headers and wrap `Options -Indexes` in `IfModule` | rejected | During the deadline we will re-upload several times; long caching would show visitors (and the grader) old CSS/JS. InfinityFree already applies its own caching. `Options -Indexes` is kept unwrapped because if the host does not support it, a 500 error appears immediately in the hosted test and can be fixed, while a silently ignored setting would leave folder listing open | `src/.htaccess` unchanged for this finding; hosted check T-19 |

Totals: **8 accepted, 3 corrected, 1 rejected.**

## Verification after the review

`python3 tests/run_checks.py http://localhost:8765` after the fixes: 20 passed, 3 failed. The 3
failures were only the placeholders waiting for my real facts (T-04, T-10, T-17). The
final results are in [`tests.csv`](tests.csv).
