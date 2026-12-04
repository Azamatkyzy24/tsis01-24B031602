"""Automated checks for the personal website (T6).

Usage:
    python -m http.server 8765 --directory src      # in another terminal, for local tests
    python tests/run_checks.py http://localhost:8765
    python tests/run_checks.py https://<your-subdomain>   # same checks on the hosted site

Needs: pip install playwright && python -m playwright install chromium
       cd tests && npm install        (downloads axe-core for the accessibility check)

Writes tests/results.json and screenshots to docs/evidence/tests/.
Each check maps to a test ID in docs/tests.csv.
"""
import json
import pathlib
import re
import sys
import datetime
import urllib.parse

from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
EVID = ROOT / "docs" / "evidence" / "tests"
EVID.mkdir(parents=True, exist_ok=True)
BASE = (sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8765").rstrip("/")
TAG = "hosted" if BASE.startswith("https://") and "localhost" not in BASE else "local"
AXE = ROOT / "tests" / "node_modules" / "axe-core" / "axe.min.js"

LANGS = ["kk", "ru", "en"]
SECTIONS = ["intro", "education", "subjects", "activities", "projects", "plans", "contact", "privacy"]
results = []


def record(test_id, ok, actual, evidence=""):
    results.append({"test_id": test_id, "result": "PASS" if ok else "FAIL",
                    "actual": actual, "evidence": evidence, "base": BASE})
    print(f"{test_id}: {'PASS' if ok else 'FAIL'} — {actual}")


def shot(page, name):
    path = EVID / f"{TAG}_{name}.png"
    page.screenshot(path=str(path))
    return str(path.relative_to(ROOT)).replace("\\", "/")


def load_dict(page):
    return page.evaluate("window.I18N")


def visible_texts_match(page, lang):
    """Every [data-i18n] element shows exactly the dictionary value for lang."""
    return page.evaluate("""(lang) => {
        const d = window.I18N[lang]; const bad = [];
        document.querySelectorAll('[data-i18n]').forEach(el => {
            const k = el.getAttribute('data-i18n');
            if (el.textContent !== d[k]) bad.push(k);
        });
        return bad;
    }""", lang)


def in_viewport(page, selector):
    return page.evaluate("""(s) => { const r = document.querySelector(s).getBoundingClientRect();
        return r.top < window.innerHeight && r.bottom > 0; }""", selector)


def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(args=["--no-sandbox"])
        ctx = browser.new_context(viewport={"width": 1280, "height": 800}, reduced_motion="reduce")
        page = ctx.new_page()
        console_errors = []
        page.on("console", lambda m: console_errors.append(m.text) if m.type == "error" else None)
        page.on("pageerror", lambda e: console_errors.append(str(e)))
        responses = []
        page.on("response", lambda r: responses.append(r))

        page.goto(BASE + "/?lang=en", wait_until="networkidle")
        d = load_dict(page)

        # T-01 / AC-01: switch to Russian
        page.click('[data-testid="lang-ru"]')
        bad = visible_texts_match(page, "ru")
        lang = page.evaluate("document.documentElement.lang")
        title = page.title()
        record("T-01", not bad and lang == "ru" and title == d["ru"]["meta.title"],
               f"html lang={lang}; {len(bad)} untranslated elements; title in Russian={title == d['ru']['meta.title']}",
               shot(page, "t01_ru"))

        # T-02 / AC-02: switch to Kazakh, Kazakh letters present
        page.click('[data-testid="lang-kk"]')
        bad = visible_texts_match(page, "kk")
        lang = page.evaluate("document.documentElement.lang")
        body = page.inner_text("body")
        letters = [c for c in "әғқңөұүі" if c in body.lower()]
        record("T-02", not bad and lang == "kk" and len(letters) >= 6,
               f"html lang={lang}; {len(bad)} untranslated elements; Kazakh letters shown: {''.join(letters)}",
               shot(page, "t02_kk"))

        # T-03 / AC-01: back to English, aria-pressed correct
        page.click('[data-testid="lang-en"]')
        bad = visible_texts_match(page, "en")
        pressed = page.evaluate("""[...document.querySelectorAll('.lang-switch button')]
            .map(b => b.dataset.lang + '=' + b.getAttribute('aria-pressed')).join(',')""")
        record("T-03", not bad and page.evaluate("document.documentElement.lang") == "en" and pressed == "kk=false,ru=false,en=true",
               f"{len(bad)} untranslated elements; aria-pressed: {pressed}", shot(page, "t03_en"))

        # T-04 / AC-03: Education link in navigation
        page.click('.site-nav a[href="#education"]')
        page.wait_for_timeout(300)
        edu = page.inner_text('[data-section="education"]')
        ok = in_viewport(page, "#education") and "KBTU" in edu and "TODO" not in edu
        record("T-04", ok, f"Education in view={in_viewport(page, '#education')}; contains KBTU={'KBTU' in edu}; "
               f"high school filled={'TODO' not in edu}", shot(page, "t04_education"))

        # T-07 / AC-06: project links are HTTPS, open in new tab, safe rel
        links = page.evaluate("""[...document.querySelectorAll('[data-section="projects"] a')]
            .map(a => ({href: a.href, target: a.target, rel: a.rel}))""")
        ok = links and all(l["href"].startswith("https://") and l["target"] == "_blank" and "noopener" in l["rel"] for l in links)
        record("T-07", bool(ok), f"{len(links)} project links; all https + target=_blank + noopener={bool(ok)}")

        # T-08 / AC-07: empty form in Russian
        page.click('[data-testid="lang-ru"]')
        url_before = page.url
        page.click('#contact-form button[type="submit"]')
        errs = page.evaluate("[...document.querySelectorAll('#contact-form .error')].map(e => e.textContent)")
        expected = [d["ru"]["form.errName"], d["ru"]["form.errEmailEmpty"], d["ru"]["form.errMessage"]]
        focused = page.evaluate("document.activeElement.id")
        record("T-08", errs == expected and page.url == url_before and focused == "cf-name",
               f"messages={errs}; focus on {focused}; page did not navigate={page.url == url_before}",
               shot(page, "t08_form_empty_ru"))

        # T-09 / AC-07: invalid e-mail in Kazakh, error re-translated on language change
        page.fill("#cf-name", "Test")
        page.fill("#cf-email", "not-an-email")
        page.fill("#cf-message", "Hello, this is a test message.")
        page.click('[data-testid="lang-kk"]')
        page.click('#contact-form button[type="submit"]')
        err = page.text_content("#cf-email-err")
        invalid = page.get_attribute("#cf-email", "aria-invalid")
        record("T-09", err == d["kk"]["form.errEmail"] and invalid == "true",
               f"e-mail error='{err}'; aria-invalid={invalid}", shot(page, "t09_form_invalid_kk"))

        # T-10 / AC-08: valid form opens a mailto: link with subject and body
        cdp = ctx.new_cdp_session(page)
        cdp.send("Page.enable")
        requested = []
        cdp.on("Page.frameRequestedNavigation", lambda e: requested.append(e.get("url", "")))
        page.click('[data-testid="lang-en"]')
        page.fill("#cf-email", "visitor@example.com")
        page.click('#contact-form button[type="submit"]')
        page.wait_for_timeout(500)
        mail = next((u for u in requested if u.startswith("mailto:")), "")
        q = urllib.parse.parse_qs(urllib.parse.urlparse(mail).query)
        ok = mail and "Test" in q.get("subject", [""])[0] and "Hello, this is a test message." in q.get("body", [""])[0]
        to = urllib.parse.urlparse(mail).path
        record("T-10", bool(ok) and "TODO" not in to,
               f"navigation requested to mailto:{to}; subject='{q.get('subject', [''])[0]}'; body contains message={bool(ok)}",
               shot(page, "t10_form_valid_en"))

        # T-11 / AC-09: privacy statement in every language
        oks = []
        for lg in LANGS:
            page.click(f'[data-testid="lang-{lg}"]')
            txt = page.inner_text('[data-section="privacy"]')
            oks.append("localStorage" in txt and "cookie" in txt.lower())
        record("T-11", all(oks), f"privacy mentions cookies and localStorage in kk/ru/en: {oks}")

        # T-12 / AC-10: clicked language remembered after reload; ?lang= applies but is not saved (review R-04)
        page.click('[data-testid="lang-ru"]')
        page.goto(BASE + "/", wait_until="networkidle")
        after_reload = page.evaluate("document.documentElement.lang")
        page.goto(BASE + "/?lang=kk", wait_until="networkidle")
        from_url = page.evaluate("document.documentElement.lang")
        page.goto(BASE + "/", wait_until="networkidle")
        still_saved = page.evaluate("document.documentElement.lang")
        record("T-12", after_reload == "ru" and from_url == "kk" and still_saved == "ru",
               f"after click RU + reload lang={after_reload}; with ?lang=kk lang={from_url}; "
               f"next visit without ?lang lang={still_saved} (link did not overwrite the choice)")

        # T-13 / AC-11: keyboard — first Tab focuses the skip link, focus outline visible
        page.goto(BASE + "/?lang=en", wait_until="networkidle")
        page.keyboard.press("Tab")
        first = page.evaluate("document.activeElement.className")
        visible = page.evaluate("getComputedStyle(document.activeElement).top")
        page.keyboard.press("Tab")
        outline = page.evaluate("getComputedStyle(document.activeElement).outlineStyle")
        record("T-13", first == "skip-link" and outline not in ("none", ""),
               f"first focus={first} (top={visible}); next element outline={outline}", shot(page, "t13_focus"))

        # T-14 / AC-12: alt text on all images; role=img has a label
        imgs = page.evaluate("""({
            noAlt: [...document.images].filter(i => !(i.getAttribute('alt')||'').trim()).length,
            imgs: document.images.length,
            roleImgNoLabel: [...document.querySelectorAll('[role=img]')].filter(e => !(e.getAttribute('aria-label')||'').trim()).length
        })""")
        record("T-14", imgs["noAlt"] == 0 and imgs["roleImgNoLabel"] == 0,
               f"<img> count={imgs['imgs']}, without alt={imgs['noAlt']}; role=img without label={imgs['roleImgNoLabel']}")

        # T-15 / AC-12: axe-core accessibility scan (WCAG 2 A/AA) in all languages, light and dark
        if AXE.exists():
            total = []
            for scheme in ("light", "dark"):
                page.emulate_media(color_scheme=scheme, reduced_motion="reduce")
                for lg in LANGS:
                    page.goto(BASE + f"/?lang={lg}", wait_until="networkidle")
                    page.add_script_tag(path=str(AXE))
                    res = page.evaluate("""async () => { const r = await axe.run(document,
                        {runOnly: {type: 'tag', values: ['wcag2a','wcag2aa','wcag21a','wcag21aa']}});
                        return r.violations.map(v => v.id + ' (' + v.nodes.length + ')'); }""")
                    total += [f"{scheme}/{lg}: {v}" for v in res]
            page.emulate_media(color_scheme="light")
            # same scan on a 375 px phone screen (found a nameless brand link once the name was hidden)
            phone = browser.new_context(viewport={"width": 375, "height": 740}, reduced_motion="reduce")
            pp = phone.new_page()
            for lg in LANGS:
                pp.goto(BASE + f"/?lang={lg}", wait_until="networkidle")
                pp.add_script_tag(path=str(AXE))
                res = pp.evaluate("""async () => { const r = await axe.run(document,
                    {runOnly: {type: 'tag', values: ['wcag2a','wcag2aa','wcag21a','wcag21aa']}});
                    return r.violations.map(v => v.id + ' (' + v.nodes.length + ')'); }""")
                total += [f"375px/{lg}: {v}" for v in res]
            phone.close()
            record("T-15", not total, "axe-core WCAG 2.1 A/AA violations (1280 px light+dark, 375 px): " + ("none" if not total else "; ".join(total)))
        else:
            record("T-15", False, "axe-core not installed (run npm install in tests/)")

        # T-16: required markers on every main page
        problems = []
        for path in ["/", "/404.html"]:
            page.goto(BASE + path, wait_until="networkidle")
            m = page.evaluate("""({
                charset: (document.querySelector('meta[charset]')||{}).getAttribute ? document.querySelector('meta[charset]').getAttribute('charset').toLowerCase() : '',
                viewport: !!document.querySelector('meta[name=viewport]'),
                title: document.title.trim().length,
                buttons: ['kk','ru','en'].filter(l => document.querySelector('[data-testid=lang-'+l+']')).length
            })""")
            if m["charset"] != "utf-8" or not m["viewport"] or m["title"] < 10 or m["buttons"] != 3:
                problems.append(f"{path}: {m}")
        page.goto(BASE + "/", wait_until="networkidle")
        found = page.evaluate("[...document.querySelectorAll('[data-section]')].map(s => s.dataset.section)")
        missing = [s for s in SECTIONS if s not in found]
        record("T-16", not problems and not missing,
               f"pages with missing meta/buttons: {problems or 'none'}; missing data-section: {missing or 'none'}")

        # T-17: translation completeness — same keys, no empty values, no TODO placeholders
        keys = {lg: set(d[lg]) for lg in LANGS}
        allk = set().union(*keys.values())
        missing = {lg: sorted(allk - keys[lg]) for lg in LANGS if allk - keys[lg]}
        todo = sorted({f"{lg}:{k}" for lg in LANGS for k, v in d[lg].items() if not v.strip() or "TODO" in v})
        html_todo = "TODO" in page.content()
        used = set(page.evaluate("""[...document.querySelectorAll('[data-i18n]')].map(e => e.dataset.i18n)
            .concat([...document.querySelectorAll('[data-i18n-attr]')].flatMap(e => e.dataset.i18nAttr.split(';').map(p => p.split(':')[1])))"""))
        undefined = sorted(k for k in used if k not in d["en"])
        record("T-17", not missing and not todo and not html_todo and not undefined,
               f"{len(allk)} keys; missing per language: {missing or 'none'}; empty/TODO values: {len(todo)}; "
               f"TODO in HTML: {html_todo}; keys used but not defined: {undefined or 'none'}")

        # T-18: security — no http:// assets, no third-party scripts, no inline handlers, no phone numbers
        html = page.content()
        http_refs = re.findall(r'(?:src|href)="http://[^"]+"', html)
        ext_scripts = page.evaluate("""[...document.scripts].filter(s => s.src && new URL(s.src).host !== location.host).map(s => s.src)""")
        inline_handlers = re.findall(r'\son[a-z]+="', html)
        text_all = " ".join(page.evaluate("Object.values(window.I18N).flatMap(Object.values)"))
        phones = re.findall(r'(?:\+7|8)[\s(-]*7\d{2}[\s)-]*\d{3}[\s-]*\d{2}[\s-]*\d{2}', html + text_all)
        record("T-18", not http_refs and not ext_scripts and not inline_handlers and not phones,
               f"http:// refs={len(http_refs)}; third-party scripts={len(ext_scripts)}; inline handlers={len(inline_handlers)}; phone numbers={len(phones)}")

        # T-19: links and files — every in-page anchor has a target, every local file loads, 404 works
        anchors = page.evaluate("""[...document.querySelectorAll('a[href^="#"]')].map(a => a.getAttribute('href'))
            .filter(h => h.length > 1 && !document.getElementById(h.slice(1)))""")
        bad_files = [f"{r.status} {r.url}" for r in responses if r.status >= 400 and BASE in r.url and "404.html" not in r.url and "nope" not in r.url]
        errors_before_404 = list(console_errors)
        r404 = page.goto(BASE + "/this-page-does-not-exist", wait_until="networkidle")
        nf_ok = r404.status == 404 if TAG == "hosted" else True   # python http.server has no custom 404
        record("T-19", not anchors and not bad_files and nf_ok,
               f"broken in-page anchors={anchors or 'none'}; failed local files={bad_files or 'none'}; "
               f"unknown URL status={r404.status}" + ("" if TAG == "hosted" else " (custom 404 page only on hosting)"))

        # T-20: performance — total transfer size, load time
        ctx2 = browser.new_context(viewport={"width": 1280, "height": 800})
        page2 = ctx2.new_page()
        page2.goto(BASE + "/?lang=en", wait_until="load")
        perf = page2.evaluate("""(() => { const all = performance.getEntriesByType('navigation')
            .concat(performance.getEntriesByType('resource'));
            return {bytes: all.reduce((s, e) => s + (e.decodedBodySize || 0), 0), files: all.length,
                    load: Math.round(performance.getEntriesByType('navigation')[0].loadEventStart)}; })()""")
        kb = perf["bytes"] / 1024
        record("T-20", kb < 500 and perf["load"] < 2000,
               f"total size {kb:.0f} KB in {perf['files']} files; load event after {perf['load']} ms")
        ctx2.close()

        # T-26: in-page link to a section already on screen gives visible feedback (defect found by Aidana)
        page.goto(BASE + "/?lang=en", wait_until="networkidle")
        page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
        page.wait_for_timeout(300)
        page.click('.site-footer a[href="#privacy"]')
        page.wait_for_timeout(200)
        flashed = page.evaluate("document.getElementById('privacy').classList.contains('flash')")
        focused = page.evaluate("document.activeElement.id")
        record("T-26", flashed and focused == "privacy",
               f"footer Privacy link at page bottom: section highlighted={flashed}; focus moved to #{focused}",
               shot(page, "t26_privacy_highlight"))

        # T-21 / AC-04: 375 px — no horizontal scroll in any language; menu and language buttons visible
        mob = browser.new_context(viewport={"width": 375, "height": 740}, is_mobile=True, has_touch=True, reduced_motion="reduce")
        mp = mob.new_page()
        rows = []
        ev = ""
        for lg in LANGS:
            mp.goto(BASE + f"/?lang={lg}", wait_until="networkidle")
            sw = mp.evaluate("Math.max(document.documentElement.scrollWidth, document.body.scrollWidth)")
            vis = all(mp.is_visible(f'[data-testid="{t}"]') for t in ["menu", "lang-kk", "lang-ru", "lang-en"])
            rows.append((lg, sw, vis))
            if lg == "kk":
                ev = shot(mp, "t21_mobile_kk")
        record("T-21", all(sw <= 375 and vis for _, sw, vis in rows),
               "; ".join(f"{lg}: scrollWidth={sw}px, buttons visible={vis}" for lg, sw, vis in rows), ev)

        # T-22 / AC-05: mobile menu → Projects, menu closes; Esc closes menu
        mp.goto(BASE + "/?lang=ru", wait_until="networkidle")
        mp.click('[data-testid="menu"]')
        opened = mp.get_attribute('[data-testid="menu"]', "aria-expanded")
        ev = shot(mp, "t22_menu_open")
        mp.click('#site-nav a[href="#projects"]')
        mp.wait_for_timeout(400)
        closed = mp.get_attribute('[data-testid="menu"]', "aria-expanded")
        proj = in_viewport(mp, "#projects")
        mp.click('[data-testid="menu"]')
        mp.keyboard.press("Escape")
        esc = mp.get_attribute('[data-testid="menu"]', "aria-expanded")
        record("T-22", opened == "true" and closed == "false" and proj and esc == "false",
               f"aria-expanded after open={opened}, after choosing Projects={closed}; Projects in view={proj}; after Esc={esc}", ev)
        mob.close()

        # T-23: no JavaScript errors during all of the above
        record("T-23", not errors_before_404, f"console errors on real pages (the deliberate 404 request is excluded): {errors_before_404 or 'none'}")

        # T-24: graceful failure — page readable with JavaScript disabled, form hidden (review R-01)
        nojs = browser.new_context(java_script_enabled=False, viewport={"width": 1280, "height": 800})
        np_ = nojs.new_page()
        np_.goto(BASE + "/", wait_until="load")
        txt = np_.inner_text("main")
        hidden = np_.evaluate("[...document.querySelectorAll('[data-section]')].filter(s => getComputedStyle(s).opacity === '0' || getComputedStyle(s).visibility === 'hidden').length")
        form_shown = np_.is_visible("#contact-form")
        email_shown = np_.is_visible("#email-link")
        record("T-24", "Education" in txt and hidden == 0 and not form_shown and email_shown,
               f"without JavaScript: English content visible={'Education' in txt}; hidden sections={hidden}; "
               f"form shown={form_shown} (must be hidden); e-mail link shown={email_shown}", shot(np_, "t24_nojs"))

        # T-25: English fallback in HTML equals the en dictionary (review R-03)
        en = d["en"]
        drift = np_.evaluate("""(en) => [...document.querySelectorAll('[data-i18n]')]
            .filter(e => e.textContent !== en[e.dataset.i18n]).map(e => e.dataset.i18n)""", en)
        record("T-25", not drift, f"elements whose HTML fallback differs from I18N.en: {drift or 'none'}")
        nojs.close()

        browser.close()

    out = ROOT / "tests" / f"results_{TAG}.json"
    out.write_text(json.dumps({"date": datetime.date.today().isoformat(), "base": BASE, "browser": "Chromium (Playwright)",
                               "results": results}, ensure_ascii=False, indent=2), encoding="utf-8")
    fails = sum(r["result"] == "FAIL" for r in results)
    print(f"\n{len(results) - fails} passed, {fails} failed -> {out.relative_to(ROOT)}")


if __name__ == "__main__":
    run()
