"""Build docs/tests.csv from tests/results_*.json plus the static test descriptions below.
Manual tests are kept in docs/manual_tests.csv and appended as they are (only real, executed tests)."""
import csv, json, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
SPEC = {
 "T-01": ("AC-01", "language", "Open home in EN, click RU", "All [data-i18n] texts Russian, html lang=ru, title Russian"),
 "T-02": ("AC-02", "language", "Click KK", "All texts Kazakh, html lang=kk, Kazakh letters ә ғ қ ң ө ұ ү і shown"),
 "T-03": ("AC-01", "language", "Click EN after KK", "All texts English, aria-pressed true only on EN"),
 "T-04": ("AC-03", "navigation", "Click Education in the navigation (1280 px)", "Education section in view with KBTU, major and real high school name"),
 "T-07": ("AC-06", "links", "Inspect every link in Projects", "All links https, target=_blank, rel contains noopener"),
 "T-08": ("AC-07", "forms", "Switch to RU, submit empty form", "Three Russian error messages, focus on name field, no navigation"),
 "T-09": ("AC-07", "forms", "Fill invalid e-mail, switch to KK, submit", "Kazakh e-mail error, aria-invalid=true"),
 "T-10": ("AC-08", "forms", "Fill valid fields in EN, submit", "Navigation to mailto:aid_azamatkyzy@kbtu.kz with subject and message"),
 "T-11": ("AC-09", "privacy", "Read Privacy section in kk, ru, en", "Mentions cookies and localStorage in every language"),
 "T-12": ("AC-10", "language", "Click RU, reload; open ?lang=kk; open / again", "RU after reload; KK from link; RU again (link not saved)"),
 "T-13": ("AC-11", "accessibility", "Press Tab twice from page load", "Skip link focused first, next element has visible outline"),
 "T-14": ("AC-12", "accessibility", "Count images without alt, role=img without label", "0 and 0"),
 "T-15": ("AC-12", "accessibility", "axe-core WCAG 2.1 A/AA scan in kk/ru/en: 1280 px light and dark, and 375 px", "No violations"),
 "T-16": ("", "grader markers", "Open / and /404.html", "utf-8, viewport, title, 3 language buttons on both; all 8 data-section blocks"),
 "T-17": ("", "translation", "Compare dictionary keys across languages and HTML", "Same keys in kk/ru/en, no empty or TODO values, no undefined keys"),
 "T-18": ("", "security", "Scan HTML and texts", "No http:// refs, no third-party scripts, no inline handlers, no phone numbers"),
 "T-19": ("", "links", "Check in-page anchors, loaded files, unknown URL", "No broken anchors, no failed files, unknown URL gives 404"),
 "T-20": ("", "performance", "Fresh load in new browser context", "Total < 500 KB, load event < 2000 ms"),
 "T-21": ("AC-04", "responsive", "Open at 375 px in kk, ru, en", "scrollWidth <= 375, menu and KK/RU/EN visible"),
 "T-22": ("AC-05", "responsive", "375 px: open menu, choose Projects; open menu, press Esc", "Menu closes after link and after Esc; Projects in view"),
 "T-23": ("", "error handling", "Collect console errors during the whole run", "No JavaScript errors on real pages"),
 "T-24": ("", "error handling", "Open page with JavaScript disabled", "English content visible, no hidden sections, form hidden, e-mail link visible"),
 "T-25": ("", "translation", "JavaScript disabled: compare HTML text with English dictionary", "No differences"),
 "T-26": ("", "navigation", "Scroll to bottom, click footer Privacy", "Privacy section highlighted and focused"),
}
FIX = {
 "T-04": "First run FAILED: high school was a TODO placeholder; filled with Aidana's facts (commit 28c7666)",
 "T-10": "First run FAILED: e-mail placeholder; real address added (commit 28c7666)",
 "T-17": "First run FAILED: 30 TODO values; real content added (commit 28c7666)",
 "T-15": "FAILED after review R-07 (label-content-name-mismatch); aria-label changed to 'KK — Қазақша' (commit e30e5e0). FAILED after the redesign when 375 px was added (brand link without a name on phones); fixed with a visually-hidden name (exchange 07)",
 "T-12": "Made stricter after review R-04: ?lang= no longer saved (commit 5096ddf)",
 "T-24": "Added after review R-01: form leaked message into URL without JS; form now hidden (commit e30e5e0)",
 "T-25": "Added after review R-03: HTML fallback had drifted from English (commits e30e5e0, b1dc6b5)",
 "T-26": "Added after defect found by Aidana: footer Privacy link gave no feedback (commit 4da1e69)",
}
rows = []
for tag in ("local", "hosted"):
    f = ROOT / "tests" / f"results_{tag}.json"
    if not f.exists():
        continue
    data = json.loads(f.read_text(encoding="utf-8"))
    for r in data["results"]:
        ac, cat, steps, exp = SPEC[r["test_id"]]
        tid = r["test_id"] if tag == "local" else "T-%02d" % (40 + int(r["test_id"][2:]))   # hosted run: T-41 … T-66
        where = "local (python http.server)" if tag == "local" else "deployed site " + data["base"]
        rows.append([tid, ac, cat, f"[{where}, {data['browser']}] {steps}", exp, r["actual"], r["result"],
                     data["date"], r["evidence"] or f"tests/results_{tag}.json", FIX.get(r["test_id"], "") if tag == "local" else ""])
manual = ROOT / "docs" / "manual_tests.csv"
if manual.exists():
    with manual.open(encoding="utf-8") as fh:
        rd = csv.reader(fh); next(rd)
        rows += [row for row in rd if row]
rows.sort(key=lambda r: int(r[0][2:]))
with (ROOT / "docs" / "tests.csv").open("w", encoding="utf-8", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["test_id", "ac_id", "category", "steps", "expected", "actual", "result", "date", "evidence", "fix"])
    w.writerows(rows)
acs = {r[1] for r in rows if r[1]}
print(len(rows), "tests;", "ACs covered:", sorted(acs))
