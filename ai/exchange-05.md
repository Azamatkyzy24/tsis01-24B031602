---
id: 5
date: 2026-12-04
tool: Claude (claude.ai, agent mode with file and shell tools)
model: Claude Opus 5.5
stage: refactoring
---
## Prompt summary

Asked the assistant to refactor the code so that translations are easier to maintain.

## Exact prompt

```text
refactor the code to make translations easier to maintain
```

## Complete response

The assistant first saved the dictionary as JSON so it could compare before and after. It rewrote
`src/js/i18n.js` from three per-language blocks to one entry per key (`window.TEXTS`), with a
small builder that produces the old `window.I18N` tables. It wrote `tools/sync_fallback.py`, tested the
tool with deliberately broken data and restored the file. It updated AGENTS.md, `docs/03_design.md`,
`docs/diagrams/class.mmd` (re-rendered) and README, re-ran all checks (24 passed) and republished the
preview. Its reply:

> The translation refactor is done. Visitors see exactly the same site (I compared all 115 keys before and after: 0 differences), and all 24 checks still pass.
>
> **What changed:**
>
> 1. **Each phrase now keeps its three languages side by side.** Before, `i18n.js` had three separate blocks (all Kazakh, then all Russian, then all English), so changing one sentence meant finding the same key in three places. Now each key is written once:
>    ```js
>    "intro.ctaContact": {
>      kk: "Менімен байланысу",
>      ru: "Написать мне",
>      en: "Contact me"
>    },
>    ```
>    Keys are grouped under a comment for each section (intro, education, subjects…), so a missing or outdated translation is visible at a glance. The file builds the per-language tables that `app.js` already used, so `app.js` didn't need to change.
>
> 2. **New tool: `tools/sync_fallback.py`.** It does two jobs:
>    - It checks that every key has kk, ru and en, and that every key used in the HTML exists.
>    - It copies the English text into `index.html` and `404.html`, which is what people see without JavaScript.
>
>    That turns reviewer finding R-03 (the HTML text drifting from the dictionary) from a manual chore into one command. I tested it by breaking things on purpose: I emptied a Kazakh text and changed an English one. With `--check` it reported both and exited with an error. Without the flag it fixed the HTML. Then I restored the file.
>
> 3. **Docs:** AGENTS.md now explains the new format and says to run the tool after changing any text. The design doc, the class diagram and the README map are updated too.
>
> That completes all six exchange stages: planning, implementation, testing, debugging, refactoring and review. Next I'll write the test docs, the report, the AI-evidence PDF and the presentation. Meanwhile, set up the GitHub repo and InfinityFree and send me the site URL.

## Output used

All of it: new `i18n.js` format, `tools/sync_fallback.py`, updated conventions and diagram (commit `b950bf0`).

## Problems found

- The first draft of `sync_fallback.py` had an unreadable nested `lambda` for replacing element
  text. It worked but nobody could maintain it, so it was rewritten as a named `fix_text()` function before committing.
- The tool needs Node.js to read the JavaScript file. This is a small extra dependency, accepted because
  parsing JavaScript with a regular expression in Python would be fragile. It is documented in the tool's docstring.
- Six `form.*` keys are reported as "not used in HTML". This is expected (only `app.js` uses them), so the
  message says so instead of treating them as errors.

## Changes made

`src/js/i18n.js` (format), `tools/sync_fallback.py` (new), `AGENTS.md`, `README.md`,
`docs/03_design.md`, `docs/diagrams/class.mmd` + `rendered/class.png`.

## Verification sources

- Before/after comparison of all 115 keys × 3 languages in Node: 0 differences.
- `python3 tools/sync_fallback.py --check`: exit 0 on the real files; exit 1 with an emptied kk value and a
  changed en value; the fix mode updated `404.html` correctly; files restored afterwards.
- `python3 tests/run_checks.py http://localhost:8765`: 24 passed, 0 failed.
