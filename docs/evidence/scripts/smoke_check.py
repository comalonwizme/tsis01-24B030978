"""Smoke check of the local or deployed site with Playwright (Chromium).

Usage: python smoke_check.py BASE_URL [SCREENSHOT_DIR PREFIX]
For each language and viewport (1280 px, 375 px) it opens BASE_URL/?lang=xx and reports:
html lang, title, horizontal overflow, console errors, failed requests, missing alt text.
If SCREENSHOT_DIR is given, it saves PREFIX-<lang>-<desktop|mobile>.png full-page screenshots.
"""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

base = sys.argv[1].rstrip("/")
shot_dir = Path(sys.argv[2]) if len(sys.argv) > 2 else None
prefix = sys.argv[3] if len(sys.argv) > 3 else "shot"
viewports = {"desktop": (1280, 800), "mobile": (375, 740)}
problems = 0

with sync_playwright() as p:
    browser = p.chromium.launch()
    for lang in ("kk", "ru", "en"):
        for name, (w, h) in viewports.items():
            page = browser.new_page(viewport={"width": w, "height": h})
            errors, failed = [], []
            page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
            page.on("pageerror", lambda e: errors.append(str(e)))
            page.on("requestfailed", lambda r: failed.append(r.url))
            page.on("response", lambda r: failed.append(f"{r.status} {r.url}") if r.status >= 400 else None)
            page.goto(f"{base}/?lang={lang}", wait_until="networkidle")
            page.wait_for_timeout(800)  # let the intro fade-in finish
            info = page.evaluate("""() => ({
                lang: document.documentElement.lang,
                title: document.title,
                overflow: document.documentElement.scrollWidth - window.innerWidth,
                noAlt: [...document.images].filter(i => !i.getAttribute('alt')).length,
                pressed: [...document.querySelectorAll('[data-testid^=lang-]')]
                          .filter(b => b.getAttribute('aria-pressed') === 'true').map(b => b.dataset.testid),
                sections: [...document.querySelectorAll('[data-section]')].map(s => s.dataset.section).join(',')
            })""")
            ok = (info["lang"] == lang and info["overflow"] <= 0 and not errors and not failed
                  and info["noAlt"] == 0 and info["pressed"] == [f"lang-{lang}"])
            problems += 0 if ok else 1
            print(f"{'OK  ' if ok else 'FAIL'} {lang} {name:7} lang={info['lang']} overflow={info['overflow']} "
                  f"noAlt={info['noAlt']} pressed={info['pressed']} errors={errors} failed={failed}")
            print(f"     title={info['title']!r} sections={info['sections']}")
            if shot_dir:
                shot_dir.mkdir(parents=True, exist_ok=True)
                page.screenshot(path=str(shot_dir / f"{prefix}-{lang}-{name}.png"), full_page=True)
            page.close()
    browser.close()

print("RESULT:", "all checks passed" if problems == 0 else f"{problems} check(s) failed")
sys.exit(1 if problems else 0)
