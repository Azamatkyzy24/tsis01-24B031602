# Agent instructions

Instructions for any AI coding agent (and any human) working on this repository.
Read this file, `docs/requirements.csv` and `docs/03_design.md` before changing code.

## Scope

- A static, trilingual (kk / ru / en) personal website of Aidana Azamatkyzy, hosted on InfinityFree over HTTPS.
- Everything published lives in `src/` and is uploaded as-is to `htdocs/`.
- In scope: the eight content blocks, language switching, mobile menu, client-side contact form, 404 page.
- Out of scope: login, databases, server code (PHP), analytics, cookies, third-party scripts, CDNs, fonts or images from other sites.

## Commands

```bash
# run the site locally
python3 -m http.server 8765 --directory src          # open http://localhost:8765

# one-time setup for the checks
pip install playwright && python3 -m playwright install chromium
cd tests && npm install && cd ..                      # downloads axe-core

# after changing texts: check translations and copy English into the HTML fallback
python3 tools/sync_fallback.py            # add --check to only report

# run all automated checks (local or hosted)
python3 tests/run_checks.py http://localhost:8765
python3 tests/run_checks.py https://24b031602.freedev.app

# render the diagrams
npx -p @mermaid-js/mermaid-cli mmdc -i docs/diagrams/sitemap.mmd -o docs/diagrams/rendered/sitemap.png
```

There is no build step. Do not add one.

**Deploying a change:** bump the `?v=` version on the CSS and JS links in `index.html` and `404.html`
(e.g. `style.css?v=20261204b` → `?v=20261205a`), then upload. Without it browsers and the host keep the old files.

## Conventions

- **Texts**: every visible text, `title`, `alt`, `aria-label`, placeholder and validation message
  is one entry in `window.TEXTS` in `src/js/i18n.js`, with the three languages side by side:
  `"projects.p1d": { kk: "…", ru: "…", en: "…" }`. Entries are grouped under a comment per section.
  Mark elements with `data-i18n="key"` or `data-i18n-attr="attr:key"`. Key names: `section.item`.
- **English fallback**: never edit the English text inside `index.html` / `404.html` by hand; run
  `python3 tools/sync_fallback.py`, which copies it from `i18n.js` and reports missing translations.
- **Safety**: insert texts with `textContent` / `setAttribute`, never `innerHTML`. No inline `on*=` handlers, no inline `<script>`.
- **Grader markers** must not be renamed: `data-testid="lang-kk|lang-ru|lang-en|menu"` and
  `data-section="intro|education|subjects|activities|projects|plans|contact|privacy"`.
- **CSS**: colours, radius and spacing only through the custom properties in `:root` (pastel palette `--pink`, `--lavender`, `--mint`, `--peach`, `--sky`, `--butter`; text colours `--ink`, `--muted`, `--accent`, `--accent-2` must keep AA contrast); menu breakpoint 1099 px, one column below 900 px, small phones 560 px.
- **Fonts**: only the self-hosted Nunito (body) and Caveat (handwritten titles) in `src/fonts/`; never load fonts from a CDN.
- **Hidden text**: never use `display: none` on text that names a link or button; use the visually-hidden pattern so it keeps its accessible name.
- **Accessibility**: semantic landmarks, headings in order, touch targets ≥ 44 px, visible `:focus-visible`, respect `prefers-reduced-motion`.
- **Links**: only `https://`; external links get `target="_blank" rel="noopener noreferrer"` and a translated "opens in a new tab" hint.
- **Privacy**: never add a phone number, address, grades, student documents, private photos or names of other people without written permission.
- **Commits**: small, meaningful, prefixed `feat:`, `fix:`, `docs:`, `test:`, `refactor:`, `chore:`.
- **Facts**: do not invent achievements, dates or skills. If a fact is unknown, ask the owner.

## Acceptance criteria

A change is done when:

1. `python3 tools/sync_fallback.py --check` reports no problems and `python3 tests/run_checks.py http://localhost:8765` shows **0 failed** checks.
2. All acceptance criteria AC-01 … AC-12 in `docs/requirements.csv` still pass (`docs/tests.csv`).
3. The page has no horizontal scroll at 375 px in kk, ru and en.
4. New or changed texts were reviewed by Aidana in Kazakh and Russian.
5. `git grep -nE "password|token|api[_-]?key|secret"` finds nothing sensitive.

- Public repository: no secrets or private data.
- All hosting platforms, URLs and assets use HTTPS.
