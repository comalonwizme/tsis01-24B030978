"""Check the i18n string table in src/assets/js/i18n.js.

Usage (from the repository root): python3 docs/evidence/scripts/check_i18n.py

Errors (exit code 1):
  - a key missing in kk, ru or en, or an empty value
  - a key used in HTML (data-i18n, data-i18n-attr) or JS (I18n.t('...') / 'form.error.*' literals) that does not exist
Warnings (reported, exit code 0):
  - keys defined but never used
  - kk or ru values identical to en (possibly untranslated; names and codes are expected here)
"""
import re
import sys
from pathlib import Path

SRC = Path("src")
LANGS = ("kk", "ru", "en")
text = (SRC / "assets/js/i18n.js").read_text(encoding="utf-8")

STR = r"'((?:[^'\\]|\\.)*)'|\"((?:[^\"\\]|\\.)*)\""
tables = {}
for lang in LANGS:
    start = text.index(f"    {lang}: {{")
    end = text.index("\n    }", start)
    pairs = re.findall(r"^\s+(?:" + STR + r")\s*:\s*(?:" + STR + r")\s*,?\s*$", text[start:end], re.M)
    tables[lang] = {(a or b): (c if (c or not d) else d) for a, b, c, d in pairs}

errors, warnings = [], []
all_keys = set().union(*(set(t) for t in tables.values()))
for lang in LANGS:
    for k in sorted(all_keys - set(tables[lang])):
        errors.append(f"missing in {lang}: {k}")
    for k, v in tables[lang].items():
        if not v.strip():
            errors.append(f"empty value in {lang}: {k}")

used = set()
for page in SRC.glob("*.html"):
    html = page.read_text(encoding="utf-8")
    used |= set(re.findall(r'data-i18n="([^"]+)"', html))
    for attr in re.findall(r'data-i18n-attr="([^"]+)"', html):
        used |= {pair.split(":")[1].strip() for pair in attr.split(";") if ":" in pair}
for js in SRC.glob("assets/js/*.js"):
    if js.name == "i18n.js":
        continue
    code = js.read_text(encoding="utf-8")
    used |= set(re.findall(r"I18n\.t\('([^']+)'", code))
    used |= set(re.findall(r"'((?:form|notfound|nav|meta)\.[a-zA-Z.]+)'", code))

for k in sorted(used - all_keys):
    errors.append(f"used but not defined: {k}")
unused = sorted(all_keys - used)
for k in unused:
    warnings.append(f"defined but never used: {k}")
same = {lang: sorted(k for k in tables["en"] if tables[lang].get(k) == tables["en"][k]) for lang in ("kk", "ru")}
for lang, keys in same.items():
    for k in keys:
        warnings.append(f"{lang} equals en (check it is meant to be untranslated): {k} = {tables['en'][k]!r}")

print(f"keys: kk={len(tables['kk'])} ru={len(tables['ru'])} en={len(tables['en'])}; used in HTML/JS: {len(used)}")
for e in errors:
    print("ERROR  " + e)
for w in warnings:
    print("WARN   " + w)
print("RESULT:", "OK" if not errors else f"{len(errors)} error(s)", f"/ {len(warnings)} warning(s)")
sys.exit(1 if errors else 0)
