# T3. Software design and UML

All diagram sources are editable Mermaid (`.mmd`) or SVG files in [`diagrams/`](diagrams/).
PNG renders for the report are in `diagrams/rendered/` (made with `mmdc`).

## Sitemap and wireframes

| Artefact | Source |
| --- | --- |
| Sitemap | [`diagrams/sitemap.mmd`](diagrams/sitemap.mmd) |
| Desktop wireframe (≥ 1100 px) | [`diagrams/wireframe_desktop.svg`](diagrams/wireframe_desktop.svg) |
| Mobile wireframe (375 px) | [`diagrams/wireframe_mobile.svg`](diagrams/wireframe_mobile.svg) |

The site is one main page (`index.html`) with eight anchored sections and a `404.html`
page. On wide screens, the sections sit in a two-column grid under a full-width intro. On mobile,
everything stacks in one column and the navigation moves into a menu button. The language
buttons stay outside the menu so they are always one tap away.

## UML diagrams

| Diagram | Type | Source |
| --- | --- | --- |
| Language switching | Sequence | [`diagrams/sequence_language_switch.mmd`](diagrams/sequence_language_switch.mmd) |
| JavaScript modules | Class | [`diagrams/class.mmd`](diagrams/class.mmd) |
| Deployment and files | Component | [`diagrams/component.mmd`](diagrams/component.mmd) |

## Architecture and page structure

A static site with no server code and no build step:

```
src/
  index.html      main page, eight <section data-section="..."> blocks
  404.html        not-found page with the same header and language buttons
  .htaccess       HTTPS redirect, custom 404, security headers
  css/style.css   all styles; colours and spacing are CSS custom properties
  js/i18n.js      texts: one entry per key with kk / ru / en side by side
  js/app.js       language switcher, mobile menu, contact form, reveal animation
  favicon.svg     own initials icon
  img/aidana.jpg  profile photo (480 × 480, no metadata)
  fonts/          Nunito and Caveat (woff2, SIL OFL 1.1) + licence texts
tools/
  sync_fallback.py  checks translations, copies English into the HTML fallback
```

`index.html` contains the English text as a fallback, so the page is readable even if
JavaScript fails. That fallback is generated from `i18n.js` by `tools/sync_fallback.py`, so it
cannot drift from the dictionary (review R-03). `i18n.js` stores each key once with its three
translations side by side (`window.TEXTS`) and builds the per-language tables (`window.I18N`)
that `app.js` reads. Every translatable element has a `data-i18n="key"` attribute; attributes
use `data-i18n-attr="attr:key"` (for example `aria-label` or `placeholder`).

## Navigation

- A sticky header holds the name, the section links and the KK / RU / EN buttons.
- Section links are in-page anchors (`#education`, `#projects`, ...), so the browser's back
  button and shared links work.
- Below 1100 px, the links move into a panel opened by `data-testid="menu"`. The button has
  `aria-expanded`. Choosing a link or pressing `Esc` closes the panel.
- A skip link ("Skip to content") is the first focusable element.

## Language switching

See the sequence diagram. The initial language is chosen in this order:

1. `?lang=kk|ru|en` in the URL (so a link can open a given language);
2. the value saved in `localStorage`;
3. the browser language if it starts with `kk`, `ru` or `en`;
4. English.

When a language is applied, `app.js` sets `<html lang>`, the `<title>`, the meta
description, every `[data-i18n]` text and attribute, and `aria-pressed` on the buttons.
Text is inserted with `textContent`, never `innerHTML`, so a dictionary mistake cannot inject
markup.

## Storage

| Data | Where | Why |
| --- | --- | --- |
| Site content | `js/i18n.js` in the repository | One place to edit, versioned in Git |
| Chosen language | Visitor's `localStorage` (`lang`) | Remember choice (FR-10); no cookie, nothing sent to a server |
| Contact messages | Not stored | Form opens the visitor's own e-mail client |

## Design decisions and trade-offs

### DD-01: One page and a JavaScript dictionary, not three copies of the HTML

| Option | For | Against |
| --- | --- | --- |
| **Chosen:** one `index.html` + `i18n.js` | Structure is identical in every language by construction; one place to change layout; switching is instant without reloading | Search engines index mainly the English fallback; needs JavaScript for kk/ru |
| Three folders `/kk/`, `/ru/`, `/en/` | Each language works without JavaScript and is indexed separately | Every layout change must be done three times; translations drift apart |

Reason: for a small personal site, keeping the three languages consistent matters more than
SEO. The English fallback keeps the page usable without JavaScript.

### DD-02: Client-side `mailto:` form instead of a PHP mail form

| Option | For | Against |
| --- | --- | --- |
| **Chosen:** validate in the browser, then open a `mailto:` link | No server code, nothing stored, no SMTP password to protect; works on free hosting | Visitor needs an e-mail program set up; no delivery confirmation |
| PHP form with an external SMTP service | Message is sent directly from the site | InfinityFree restricts `mail()`; SMTP needs a stored password (secret); needs spam protection and server validation |

Reason: privacy and security (NFR-03, NFR-04) are more important than convenience here. The
e-mail address is also shown as plain text so it can be copied.

### DD-03: No CSS framework and no CDNs; fonts self-hosted

| Option | For | Against |
| --- | --- | --- |
| **Chosen:** hand-written CSS with custom properties; two open-licence fonts (Nunito, Caveat) served from `src/fonts/` | No third-party requests, small page, no mixed-content risk; the fonts give the site its own handwritten, friendly character and cover all Kazakh letters | More CSS to write by hand; two font licences to record (SIL OFL 1.1) |
| Bootstrap / Tailwind / Google Fonts from a CDN | Fast to build, known components | External request on every visit (privacy: the visitor's IP goes to a third party), unused CSS, CDN must stay on HTTPS |

The first version used system fonts only. During the visual redesign (pastel "scrapbook" look, exchange 07)
the fonts were added as local files, so the "no external requests" rule still holds. The browser downloads only
the subsets a page needs (`unicode-range`): about 100 KB for one language.

### Visual design

Pastel palette (pink, lavender, mint, peach, sky, butter) on a soft colour-blob background, cards that look
taped into a scrapbook (a different washi-tape colour per section), hand-written section titles with a
squiggle underline, rounded pill buttons and a gently floating avatar. Text colours stay dark on light (and
light on dark in dark mode) to keep WCAG AA contrast; the animation stops when the visitor prefers reduced motion.

## Reused components

None. All HTML, CSS, JavaScript, icons and the favicon were written for this project with AI
assistance (see `ai/`) and reviewed line by line. Licences are listed in
[`LICENSES.md`](../LICENSES.md).
