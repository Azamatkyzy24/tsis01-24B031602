---
id: 6
date: 2026-12-04
tool: Claude (claude.ai agent mode) — separate reviewer sub-agent with file and shell tools
model: Claude Opus 5.5
stage: review
---
## Prompt summary

An independent reviewer agent, which did not write the code, was asked to review `src/`
against the requirements, security, accessibility and maintainability. It got the
requirements, the design, the grader rules, the hosting constraints and the test script.
It was told not to edit files and to verify each claim.

## Exact prompt

```text
You are a code reviewer for a student's personal website (KBTU Software Engineering course, TSIS #01). Review the code in /home/claude/repo/src (index.html, 404.html, .htaccess, css/style.css, js/app.js, js/i18n.js, favicon.svg) against the requirements, security, accessibility and maintainability. Do NOT edit any files — review only.

Context:
- Requirements: /home/claude/repo/docs/requirements.csv (FR, NFR, user stories, acceptance criteria). Design: /home/claude/repo/docs/03_design.md. Conventions: none yet beyond the comments in the files.
- Hard rules from the course submission guide that a grading script checks: language buttons on every main page with data-testid="lang-kk", "lang-ru", "lang-en" (mobile menu button data-testid="menu"); switching language changes <html lang>; content blocks marked data-section = intro, education, subjects, activities, projects, plans, contact, privacy; meta charset utf-8, viewport meta, meaningful <title>; every image has alt text; no horizontal scroll at 375 px; HTTPS everywhere, no broken links, no http:// assets; no secrets or private data (phone, address, grades, documents) in the public repo.
- Hosting: InfinityFree free plan (Apache-compatible .htaccess; PHP mail() restricted, so the contact form is a client-side mailto form).
- Known and intentional: strings containing TODO / TODO_EMAIL / TODO_SCHOOL_NAME are placeholders waiting for the student's real facts — mention once, do not count as a finding.
- An automated check script exists at /home/claude/repo/tests/run_checks.py; a local server serves src/ at http://localhost:8765 if you want to try things (python3 with playwright and chromium is available; you may write scratch scripts under /tmp only).

Output: a numbered list of findings R-01, R-02, ... Each with: file and line(s), category (requirements / security / accessibility / maintainability / performance), severity (high/medium/low), what is wrong, and a concrete suggested change (code snippet where useful). Include 8–15 findings, most important first. Be specific and verify each claim by reading the code; do not invent problems. Keep the whole report under 1200 words.
```

## Complete response

I reviewed the code in /home/claude/repo/src against the requirements, security, accessibility and maintainability, and found 12 issues. None of them are high severity. All the grader's hard rules pass. I ran tests/run_checks.py against localhost:8765 and got 19 passed, 3 failed. The 3 failures (T-04, T-10, T-17) are only the known TODO / TODO_EMAIL / TODO_SCHOOL_NAME placeholders, which I don't count as findings. The page has no horizontal scroll at 320 or 375 px in kk, ru or en, on both index.html and 404.html. axe reports 0 violations.

I did not edit any source files. However, running the check script rewrote the screenshots in docs/evidence/tests/ (the code was unchanged, so they show the same thing, but the timestamps are new). It also rewrote tests/results_local.json; I restored that file from a copy I made just before the run.

**R-01 — src/index.html:160–179 — security/privacy — medium**
The form has no `action` or `method`, so without JavaScript it submits as a GET to the same page. I confirmed this in a no-JS browser: the URL became `/?name=Test&email=a%40b.co&message=secret+message+here`. The message goes to the InfinityFree access logs and browser history. That contradicts FR-08 and the form note ("does not send your data").
Fix: hide the form when JS is off. In CSS: `.form { display:none } .js .form { display:grid }`. The plain mailto link stays visible. Alternatively use `action="mailto:…" method="post" enctype="text/plain"`.

**R-02 — src/.htaccess:14–19 — security — medium**
There is no Content-Security-Policy and no HSTS header. NFR-04 ("HTTPS only, no third-party scripts") is only a convention right now, nothing enforces it. The site has no inline scripts or styles, so a strict CSP costs nothing:
```
Header always set Content-Security-Policy "default-src 'self'; img-src 'self' data:; object-src 'none'; base-uri 'self'; form-action 'self' mailto:; frame-ancestors 'none'"
Header always set Strict-Transport-Security "max-age=31536000"
```
Add HSTS only after HTTPS is confirmed working on the free subdomain.

**R-03 — src/index.html:55, 103, 125, 130 vs src/js/i18n.js:252, 284, 300, 302 — maintainability — medium**
The English text in the HTML (what no-JS visitors see) has already drifted from the `en` dictionary:
- line 55 is missing "(QA)"
- line 103: "processes and" vs "processes, and"
- line 125: "for checking which" vs "that shows which"
- line 130: "application and development part" vs "developing the application"

T-01–03 don't catch this because JS overwrites the text.
Fix: copy the en values into the HTML, and add a check in run_checks.py that, with JS disabled, every `[data-i18n]` textContent equals `I18N.en[key]`.

**R-04 — src/js/app.js:71–80 — requirements/privacy — low**
`apply()` calls `save(lang)` even for the first language it picks automatically (from `?lang=`, the browser, or the fallback). I confirmed that opening `?lang=ru` stores `lang=ru` permanently. That conflicts with the privacy text "only your language choice is saved", and a shared link changes the visitor's saved preference.
Fix: `function apply(lang, persist) { …; if (persist) save(lang); }`. Call it with `apply(…, true)` only in the button click handler (line 205).

**R-05 — src/index.html:24–32 — requirements (FR-11) — low**
FR-11 says the navigation links to every section, but the nav has no Privacy link (it is only in the footer, line 192). Intro is reachable only through the brand link.
Fix: add `<li><a href="#privacy" data-i18n="nav.privacy">Privacy</a></li>` and add the key to all three languages, or reword FR-11.

**R-06 — src/404.html:14–25 — requirements/consistency — low**
The 404 page has the language buttons but no nav and no `data-testid="menu"` button. The design says it has "the same header". If the grader treats 404 as a main page, the menu check would fail there.
Fix: reuse the index header with nav links pointing to `/#education` and so on, or state in docs/03_design.md that 404 has no nav on purpose.

**R-07 — src/index.html:36–38 — accessibility — low**
The language buttons' accessible names are "KK", "RU", "EN". `title` is not reliably read by screen readers or shown on touch devices.
Fix: `<button … data-testid="lang-kk" aria-label="Қазақша" lang="kk">KK</button>`. Endonyms are fine untranslated, and this keeps the testids intact.

**R-08 — src/css/style.css:241–243 (also 274) — maintainability — low**
Colours are hard-coded (`#c0392b`, `#b3261e`, `#ff8a80`, `rgb(0 0 0 / .12)`). This breaks the header comment and the AGENTS.md rule "colours only through custom properties". Line 242 also has a pointless `min-height: 0`.
Fix: add `--danger: #b3261e;` in `:root` and `--danger: #ff8a80;` in the dark block, then use `color: var(--danger)` / `border-color: var(--danger)`.

**R-09 — src/js/i18n.js:2 — maintainability — low**
The comment says keys are "Checked by tests/check_i18n.py", but that file doesn't exist. The check is actually T-17 in tests/run_checks.py.
Fix: change the comment to point to T-17 in run_checks.py.

**R-10 — src/js/app.js:12, 184–199 and src/css/style.css:260–261 — performance/UX — low**
The scripts are `defer`, so kk/ru visitors first see the English text and then it switches. On top of that, `.js .reveal` hides every card only after the first paint, so content appears, disappears, then fades in (up to 2.5 s with the safety net). Deep links such as `#contact` can briefly land on an invisible section.
Fix: put the reveal effect only on `transform`, not `opacity`, or drop it. Optionally load `i18n.js` and `app.js` at the end of `<body>` without `defer`, which keeps the "no inline script" rule.

**R-11 — src/index.html:139, 192 — privacy (NFR-03) — low**
The repository URL contains the student ID (24B031602). That is required by the course naming rules, but docs/02_content_privacy.md:35 says the student ID is "Omitted from the site", which is not true because the links show it.
Fix: change the doc to "appears only in the repository URL, as the course requires", or link to the profile instead of the repo. README.md:10 also lists the ID; that is acceptable if the course requires it, but it's worth confirming.

**R-12 — src/.htaccess:3–6, 10 — performance/maintainability — low**
There are no cache headers, so CSS and JS are re-checked on every visit. `Options -Indexes` can cause a 500 error on some shared hosts that don't allow overriding Options.
Fix: wrap it in `<IfModule mod_autoindex.c>` and add:
```
<IfModule mod_expires.c>
  ExpiresActive On
  ExpiresByType text/css "access plus 7 days"
  ExpiresByType application/javascript "access plus 7 days"
</IfModule>
```
If you add caching, bump the version in the file names or query strings (`style.css?v=2`) when you deploy changes.

**Checked and found fine:** all text goes in through `textContent`/`setAttribute`, with no `innerHTML`. The mailto subject and body are URL-encoded. External links use https with `noopener noreferrer` and a translated new-tab hint. There are no `http://` assets and no third-party requests. The page has a skip link, `aria-invalid`/`aria-describedby` on form errors, focus moves to the first invalid field, `aria-expanded` and Esc work on the menu, and reduced motion is respected. The 404 page uses absolute paths, which is correct for `ErrorDocument`. All 103 keys exist in kk, ru and en.

**Not verified:** whether the two GitHub repos are public (FR-06), because github.com returned 403 through the sandbox proxy. Also whether the HTTPS redirect works on InfinityFree, which needs the hosted site.

The GymFlow role on the site (application and development) matches what's stored in memory, so there's no issue there.

## Output used

All 12 findings were used to make decisions (see `docs/05_ai_review.md`): 8 accepted,
3 corrected (R-02, R-07, R-10), 1 rejected (R-12).

## Problems found

- **R-07 was wrong as written.** The suggested `aria-label="Қазақша"` removes the visible text
  "KK" from the accessible name. The axe-core scan (T-15) failed with `label-content-name-mismatch`
  (WCAG 2.5.3). Corrected to `aria-label="KK — Қазақша"`.
- **R-02** proposed `form-action 'self' mailto:`, but the form never submits. It opens the e-mail app via
  `location.href`, so `form-action 'none'` is stricter and correct. HSTS was postponed.
- **R-10** suggested moving scripts to the end of `<body>`. That does not change timing compared
  with `defer`, so that part was not applied.
- **R-12** (long cache headers) would make re-uploads near the deadline show stale files, so it was rejected.
- Side effect: the agent's test run regenerated the test screenshots. Nothing else changed, and the agent said so itself.
- Adding the Privacy link (R-05) made the Russian navigation overflow at 900 px. Our own width
  check found this, not the agent. The menu breakpoint was moved to 1099 px.

## Changes made

Commits `e30e5e0`, `7182e86`, `5096ddf`, `28af357`, `b1dc6b5`, `988a878`.
Files: `src/index.html`, `src/404.html`, `src/css/style.css`, `src/js/app.js`, `src/js/i18n.js`,
`src/.htaccess`, `tests/run_checks.py` (new T-25, stricter T-12 and T-24), `docs/02_content_privacy.md`.

## Verification sources

- Reproduced R-01 in a browser with JavaScript disabled (Playwright, `java_script_enabled=False`).
- Reproduced R-04 by opening `?lang=ru` and reading `localStorage`.
- axe-core 4.x WCAG 2.1 A/AA scan (T-15) before and after the R-07 change.
- Width check at 320–1280 px in kk/ru/en (found the 900 px overflow).
- InfinityFree forum and knowledge base on PHP `mail()` restrictions (for the form design).
- `python3 tests/run_checks.py http://localhost:8765`: 20 passed, 3 failed (placeholders only).
