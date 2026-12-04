"""Keep the HTML in sync with src/js/i18n.js.

1. Checks every entry in window.TEXTS has non-empty kk, ru and en values.
2. Copies the English text into every [data-i18n] element and every
   [data-i18n-attr] attribute of src/index.html and src/404.html, so the page
   reads correctly without JavaScript (review finding R-03, test T-25).
3. Reports keys used in the HTML but not defined, and keys defined but unused.

Usage:  python3 tools/sync_fallback.py          # fix the HTML in place
        python3 tools/sync_fallback.py --check  # only report; exit code 1 if anything is wrong
Needs Node.js (to read the JavaScript file exactly as the browser does).
"""
import html
import json
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
I18N = ROOT / "src" / "js" / "i18n.js"
PAGES = [ROOT / "src" / "index.html", ROOT / "src" / "404.html"]
LANGS = ("kk", "ru", "en")


def load_texts():
    js = 'global.window={};require(process.argv[1]);process.stdout.write(JSON.stringify(window.TEXTS))'
    out = subprocess.check_output(["node", "-e", js, str(I18N)])
    return json.loads(out)


def main():
    check_only = "--check" in sys.argv
    texts = load_texts()
    problems = []

    for key, entry in texts.items():
        for lang in LANGS:
            if not str(entry.get(lang, "")).strip():
                problems.append(f"missing {lang} text for '{key}'")
        if set(entry) - set(LANGS):
            problems.append(f"unknown language code in '{key}': {sorted(set(entry) - set(LANGS))}")

    used = set()
    changed_files = []
    for page in PAGES:
        src = page.read_text(encoding="utf-8")
        new = src

        # element text: <tag ... data-i18n="key" ...>TEXT</tag>  (all translated elements are leaves)
        def fix_text(m):
            key = m.group(2)
            used.add(key)
            if key not in texts:
                return m.group(0)               # reported below
            return m.group(1) + html.escape(texts[key]["en"], quote=False)
        new = re.sub(r'(<[^>]*\sdata-i18n="([^"]+)"[^>]*>)([^<]*)', fix_text, new)

        # attributes: data-i18n-attr="aria-label:key;content:key2"
        def fix_attrs(m):
            tag = m.group(0)
            spec = re.search(r'data-i18n-attr="([^"]+)"', tag).group(1)
            for pair in spec.split(";"):
                attr, key = [p.strip() for p in pair.split(":")]
                used.add(key)
                if key not in texts:
                    problems.append(f"{page.name}: key '{key}' is not defined")
                    continue
                value = html.escape(texts[key]["en"], quote=True)
                if re.search(rf'\s{attr}="[^"]*"', tag):
                    tag = re.sub(rf'(\s{attr}=")[^"]*(")', lambda a: a.group(1) + value + a.group(2), tag, count=1)
                else:
                    tag = tag[:-1].rstrip("/").rstrip() + f' {attr}="{value}">'
            return tag
        new = re.sub(r'<[^>]*\sdata-i18n-attr="[^"]+"[^>]*>', fix_attrs, new)

        for key in re.findall(r'data-i18n="([^"]+)"', new):
            if key not in texts:
                problems.append(f"{page.name}: key '{key}' is not defined")

        if new != src:
            changed_files.append(page.name)
            if not check_only:
                page.write_text(new, encoding="utf-8")

    unused = sorted(k for k in texts if k not in used)
    print(f"{len(texts)} keys, {len(used)} used in HTML")
    if unused:
        print("defined but not used in HTML (fine if app.js uses them, e.g. form.*):", ", ".join(unused))
    if changed_files:
        print(("would update: " if check_only else "updated English fallback in: ") + ", ".join(changed_files))
    else:
        print("HTML fallback already matches English")
    for p in sorted(set(problems)):
        print("PROBLEM:", p)
    if problems or (check_only and changed_files):
        sys.exit(1)


if __name__ == "__main__":
    main()
