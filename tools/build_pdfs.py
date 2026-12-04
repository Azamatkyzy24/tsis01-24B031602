"""Build submission/01_Report.pdf and submission/03_AI_Evidence.pdf from the Markdown/CSV sources.

The Markdown and CSV files are the working sources; these PDFs are generated from them, so both say
the same thing. Usage:  python3 tools/build_pdfs.py
Needs: pip install markdown ; Google Chrome or Chromium on PATH (used to print HTML to PDF).
"""
import csv
import html
import json
import pathlib
import re
import shutil
import subprocess
import tempfile

import markdown

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
OUT = ROOT / "submission"
SUB = json.loads((ROOT / "submission.json").read_text(encoding="utf-8"))

CSS = """
@page { size: A4; margin: 18mm 16mm 18mm 16mm; }
body { font-family: "Noto Sans", "DejaVu Sans", Arial, sans-serif; font-size: 10.5pt; line-height: 1.45; color: #1c2330; }
h1 { font-size: 20pt; color: #00576d; margin: 0 0 6pt; page-break-before: always; }
h1.first { page-break-before: avoid; }
h2 { font-size: 13.5pt; color: #00576d; margin: 14pt 0 5pt; border-bottom: 1px solid #d9d4ca; padding-bottom: 2pt; }
h3 { font-size: 11.5pt; margin: 10pt 0 4pt; }
p, li { orphans: 3; widows: 3; }
table { border-collapse: collapse; width: 100%; margin: 6pt 0 10pt; font-size: 8.8pt; page-break-inside: auto; }
tr { page-break-inside: avoid; }
th, td { border: 1px solid #cfc9bd; padding: 3pt 5pt; vertical-align: top; text-align: left; }
th { background: #eef5f6; }
code { font-family: "DejaVu Sans Mono", monospace; font-size: 8.8pt; background: #f3f1ec; padding: 0 2pt; overflow-wrap: anywhere; }
pre { background: #f3f1ec; padding: 6pt; font-size: 8.3pt; white-space: pre-wrap; overflow-wrap: anywhere; border-radius: 4px; }
pre code { background: none; padding: 0; }
blockquote { margin: 6pt 0; padding: 4pt 10pt; border-left: 3px solid #00657f; background: #f7f9fa; }
img { max-width: 100%; max-height: 210mm; display: block; margin: 6pt auto; border: 1px solid #ddd; }
.cover { text-align: left; padding-top: 50mm; }
.cover h1 { font-size: 26pt; page-break-before: avoid; }
.cover table { width: auto; font-size: 10.5pt; margin-top: 18pt; }
.cover td { border: none; padding: 3pt 14pt 3pt 0; }
.muted { color: #5a6272; }
.toc li { margin: 2pt 0; }
.figure-caption { text-align: center; font-size: 9pt; color: #5a6272; margin-top: -2pt; }
"""


def md(path_or_text, demote=True):
    text = path_or_text.read_text(encoding="utf-8") if isinstance(path_or_text, pathlib.Path) else path_or_text
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    if demote:  # file's "# Title" becomes h2, "##" becomes h3
        text = re.sub(r"^(#{1,5}) ", lambda m: "#" + m.group(1) + " ", text, flags=re.M)
    return markdown.markdown(text, extensions=["tables", "fenced_code", "sane_lists"])


def csv_table(path, cols=None, widths=None):
    rows = list(csv.reader(path.open(encoding="utf-8")))
    head, body = rows[0], rows[1:]
    idx = [head.index(c) for c in cols] if cols else list(range(len(head)))
    out = ["<table><tr>" + "".join(f"<th>{html.escape(head[i])}</th>" for i in idx) + "</tr>"]
    for r in body:
        out.append("<tr>" + "".join(f"<td>{html.escape(r[i])}</td>" for i in idx) + "</tr>")
    return "\n".join(out) + "</table>"


def img(rel, caption):
    p = (ROOT / rel).resolve()
    return f'<img src="{p.as_uri()}" alt="{html.escape(caption)}"><p class="figure-caption">{html.escape(caption)}</p>'


def cover(title):
    rows = [("Student", SUB["full_name"]), ("Student ID", SUB["student_id"]), ("Group", SUB["group"]),
            ("Course", "Software Engineering — TSIS #01, Kazakh-British Technical University"),
            ("Website", SUB["site_url"]), ("Repository", SUB["repo_url"]),
            ("Release", SUB["release_tag"]), ("AI / vibe-coding platform", SUB["vibe_platform"]),
            ("Date", "December 2026")]
    trs = "".join(f"<tr><td class='muted'>{html.escape(a)}</td><td>{html.escape(b)}</td></tr>" for a, b in rows)
    return f"<section class='cover'><h1 class='first'>{html.escape(title)}</h1><p class='muted'>Vibe-coded trilingual personal website</p><table>{trs}</table></section>"


def print_pdf(body, target):
    with tempfile.TemporaryDirectory() as tmp:
        page = pathlib.Path(tmp) / "doc.html"
        page.write_text(f"<!DOCTYPE html><html lang='en'><head><meta charset='utf-8'><style>{CSS}</style></head><body>{body}</body></html>", encoding="utf-8")
        chrome = shutil.which("google-chrome") or shutil.which("chromium") or shutil.which("chromium-browser")
        subprocess.run([chrome, "--headless", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                        "--allow-file-access-from-files", f"--print-to-pdf={target}", page.as_uri()],
                       check=True, capture_output=True)
    print("wrote", target.relative_to(ROOT))


def report():
    parts = [cover("TSIS #01 — Report")]
    toc = ["1. Requirements baseline and Agile plan (T1)", "2. Content, privacy and ethics (T2)",
           "3. Software design and UML (T3)", "4. Vibe-coded implementation (T4)",
           "5. Three-language experience (T5)", "6. Testing, security and quality (T6)",
           "7. AI workflow and agentic review (T7)", "8. Deployment and launch (T8)",
           "9. Reflection", "10. Supervision checkpoints"]
    parts.append("<h1>Contents</h1><ol class='toc'>" + "".join(f"<li>{html.escape(t.split('. ', 1)[1])}</li>" for t in toc) + "</ol>")

    parts.append("<h1>1. Requirements baseline and Agile plan (T1)</h1>" + md(DOCS / "01_requirements.md"))
    parts.append("<h2>Requirements, user stories and acceptance criteria (requirements.csv)</h2>" + csv_table(DOCS / "requirements.csv"))

    parts.append("<h1>2. Content, privacy and ethics (T2)</h1>" + md(DOCS / "02_content_privacy.md"))

    parts.append("<h1>3. Software design and UML (T3)</h1>" + md(DOCS / "03_design.md"))
    for rel, cap in [("docs/diagrams/rendered/sitemap.png", "Sitemap (diagrams/sitemap.mmd)"),
                     ("docs/diagrams/rendered/wireframe_desktop.png", "Desktop wireframe, ≥ 1100 px (diagrams/wireframe_desktop.svg)"),
                     ("docs/diagrams/rendered/wireframe_mobile.png", "Mobile wireframe (diagrams/wireframe_mobile.svg)"),
                     ("docs/diagrams/rendered/sequence_language_switch.png", "Sequence diagram: language switching"),
                     ("docs/diagrams/rendered/class.png", "Class diagram: JavaScript modules"),
                     ("docs/diagrams/rendered/component.png", "Component diagram")]:
        parts.append(img(rel, cap))

    impl = (DOCS / "evidence" / "initial-prompt.md").read_text(encoding="utf-8")
    log = subprocess.run(["git", "log", "--reverse", "--format=%h %ad %s", "--date=format:%Y-%m-%d %H:%M"],
                         cwd=ROOT, capture_output=True, text=True).stdout.strip()
    parts.append("<h1>4. Vibe-coded implementation (T4)</h1>"
                 + md("# Repository and instructions\n\nThe repository follows the required structure "
                      "(see README.md). `AGENTS.md` gives AI agents and contributors the scope, commands, "
                      "conventions and acceptance criteria. Generated files were inspected: no packages, no "
                      "framework, no placeholder text, no fabricated claims and no secrets are in `src/`. "
                      "Facts the AI did not know were left as marked placeholders until I supplied them.\n\n"
                      "The site is semantic HTML (`header`, `nav`, `main`, `section`, `footer`), one stylesheet "
                      "with custom properties, and plain JavaScript. Content (`js/i18n.js`) is separate from "
                      "presentation (`css/style.css`) and behaviour (`js/app.js`).")
                 + md(impl)
                 + img("docs/evidence/first-output_desktop_en.png", "First usable output, desktop, English (with placeholders)")
                 + img("docs/evidence/redesign_desktop_kk.png", "Final pastel design after the redesign (exchange 07), desktop, Kazakh")
                 + md("# Commit history\n\n```\n" + log + "\n```"))

    texts_count = len(re.findall(r'^  "[^"]+": \{', (ROOT / "src/js/i18n.js").read_text(encoding="utf-8"), flags=re.M))
    parts.append("<h1>5. Three-language experience (T5)</h1>" + md(f"""# Coverage

- **{texts_count} text entries**, each with Kazakh, Russian and English: all content, navigation labels, buttons,
  validation messages, `aria-label`s, `<title>` and meta description (tests T-01, T-02, T-17).
- Language buttons KK / RU / EN on every page (`index.html`, `404.html`), always outside the mobile menu,
  with `aria-pressed` showing the active language. Switching sets `<html lang>` to `kk`, `ru` or `en`.
- UTF-8 everywhere (`<meta charset="utf-8">`, `AddDefaultCharset UTF-8`); Kazakh letters ә ғ қ ң ө ұ ү і checked
  in the browser (T-02) and on the deployed site (T-30).
- Structure and terminology are identical in all languages, because there is only one page and one dictionary (DD-01).

# Translation review

Machine-assisted texts were reviewed by me, a native Kazakh and Russian speaker. Six problems were
found and fixed (tests T-27, T-28; `ai/exchange-03.md`), for example «Сәлем, мен Айданамын» instead of a word-for-word
copy of "Hi, I'm Aidana", and plain-language explanations of "cookie" and "localStorage".
""") + img("docs/evidence/manual/m04_hosted_kk_desktop.png", "Deployed site in Kazakh (first launch, before the pastel redesign)"))

    parts.append("<h1>6. Testing, security and quality (T6)</h1>" + md(DOCS / "04_testing.md"))
    parts.append("<h2>Executed tests (tests.csv)</h2>" + csv_table(DOCS / "tests.csv", ["test_id", "ac_id", "category", "steps", "actual", "result", "fix"]))

    parts.append("<h1>7. AI workflow and agentic review (T7)</h1>" + md(DOCS / "05_ai_review.md"))
    parts.append("<h1>8. Deployment and launch (T8)</h1>" + md(DOCS / "06_deployment.md")
                 + img("docs/evidence/manual/deploy_htdocs_files.png", "Files uploaded to htdocs (taken before the placeholder files index2.html and the note file were deleted)")
                 + img("docs/evidence/manual/t35_hosted_redesign_laptop_en_dark.png", "Deployed site after the redesign, laptop, dark mode (T-35)")
                 + img("docs/evidence/manual/t36_hosted_kk_titles.png", "Live site after the redesign, Kazakh titles (T-36)")
                 + img("docs/evidence/manual/t38_hosted_phone_en_intro.png", "Live site after the redesign on my iPhone (T-38)")
                 + img("docs/evidence/manual/t31_classmate_iphone_ru_projects.png", "Deployed site on my classmate's iPhone 15, Russian (T-31)"))
    parts.append("<h1>9. Reflection</h1>" + md(DOCS / "07_reflection.md"))
    parts.append("<h1>10. Supervision checkpoints</h1>" + md(DOCS / "08_checkpoints.md"))
    print_pdf("\n".join(parts), OUT / "01_Report.pdf")


def ai_evidence():
    parts = [cover("TSIS #01 — AI Evidence")]
    parts.append("<h1>Overview</h1>" + md("""# Tool and model

All exchanges used **Claude (claude.ai)** in agent mode with file and shell tools, model **Claude Opus 5.5**.
Exchange 06 was run by a separate reviewer agent that had not written the code.

Each exchange below contains the exact prompt, the complete response, the output used, problems found, changes
made and verification sources. The generated files themselves are in the repository history; commits are referenced.
""") + "<table><tr><th>#</th><th>Stage</th><th>Prompt summary</th></tr>" + "".join(
        f"<tr><td>{i}</td><td>{html.escape(stage)}</td><td>{html.escape(summary)}</td></tr>" for i, stage, summary in _ex_index()) + "</table>")
    for f in sorted((ROOT / "ai").glob("exchange-*.md")):
        text = f.read_text(encoding="utf-8")
        fm = re.match(r"---\n(.*?)\n---\n", text, flags=re.S)
        meta = dict(line.split(": ", 1) for line in fm.group(1).splitlines() if ": " in line)
        body = text[fm.end():]
        head = (f"<h1>Exchange {meta['id']} — {html.escape(meta['stage'])}</h1>"
                f"<p class='muted'>Date: {meta['date']} · Tool: {html.escape(meta['tool'])} · Model: {html.escape(meta['model'])}</p>")
        parts.append(head + md(body))
    parts.append("<h1>Evaluation</h1>" + md(DOCS / "05_ai_review.md"))
    print_pdf("\n".join(parts), OUT / "03_AI_Evidence.pdf")


def _ex_index():
    for f in sorted((ROOT / "ai").glob("exchange-*.md")):
        t = f.read_text(encoding="utf-8")
        i = re.search(r"^id: (\d+)", t, flags=re.M).group(1)
        st = re.search(r"^stage: (.+)$", t, flags=re.M).group(1)
        summ = re.search(r"## Prompt summary\n\n(.+?)\n\n", t, flags=re.S).group(1).replace("\n", " ")
        yield i, st, summ


if __name__ == "__main__":
    report()
    ai_evidence()
