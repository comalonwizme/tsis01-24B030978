"""Automated checks of the personal website with Playwright.

Usage:
    python check_site.py BASE_URL [--browsers chromium,webkit] [--out DIR] [--no-axe]

BASE_URL is the local server (e.g. the one started with `python3 -m http.server -d src 8000`)
or the deployed HTTPS site. Results: DIR/results-<browser>.json, screenshots in DIR,
and a human-readable summary on stdout. Exit code 1 if any check fails.

Checks (IDs are used in docs/tests.csv):
  C01 language buttons exist; clicking each sets <html lang> and aria-pressed
  C02 title, meta description, img alt, nav labels and all data-i18n texts match the language
  C03 all 8 data-sections present
  C04 meta charset utf-8, viewport meta, non-empty title (index and 404)
  C05 every <img> has non-empty alt
  C06 no horizontal scroll at 375 px in kk/ru/en; nav and language buttons visible
  C07 every link and asset answers 200 (mailto skipped; #anchors must exist)
  C08 no insecure resources (insecure requests, or insecure URL strings in served HTML/CSS/JS except the SVG xmlns)
  C09 no console errors or page errors
  C10 a missing path returns 404 and shows the site's own 404 page with language buttons
  C11 /404.html: language buttons work, link back home
  C12 contact form: empty and invalid e-mail show messages in the current language
  C13 contact form: valid input leads to a mailto: link (fails while no public e-mail is set)
  C14 anchor navigation: nav link scrolls the section heading into view below the sticky header
  C15 language choice persists after reload; ?lang= overrides the saved choice
  C16 keyboard: first Tab focuses the skip link; Tab reaches the language buttons; focus is visible
  C17 content: education has >= 2 entries (KBTU + previous school); subjects list has 5-8 items
  C18 NeuroDent card contains no links or images
  C19 privacy section shows the localStorage / no-cookies statement in each language
  C20 graceful failure: JavaScript disabled shows English content; blocked localStorage still switches
  C21 axe-core (WCAG 2 A/AA rules) finds no violations (axe loaded from an HTTPS CDN)
"""
import argparse
import json
import re
import sys
import time
from pathlib import Path
from urllib.parse import urljoin, urlparse

from playwright.sync_api import sync_playwright

LANGS = ("kk", "ru", "en")
SECTIONS = ("intro", "education", "subjects", "activities", "projects", "plans", "contact", "privacy")
AXE_URLS = (
    "https://cdnjs.cloudflare.com/ajax/libs/axe-core/4.10.2/axe.min.js",
    "https://cdn.jsdelivr.net/npm/axe-core@4.10.2/axe.min.js",
)
INSECURE_RE = re.compile(r"(?<!xmlns=\")http:/{2}", re.I)


class Report:
    def __init__(self, browser):
        self.browser = browser
        self.checks = {}

    def add(self, cid, ok, detail):
        entry = self.checks.setdefault(cid, {"ok": True, "details": []})
        entry["ok"] = entry["ok"] and bool(ok)
        entry["details"].append(("PASS " if ok else "FAIL ") + str(detail))


def new_page(browser, width=1280, height=800, **kw):
    ctx = browser.new_context(viewport={"width": width, "height": height}, **kw)
    page = ctx.new_page()
    page.errors = []
    page.on("console", lambda m: page.errors.append(m.text) if m.type == "error" else None)
    page.on("pageerror", lambda e: page.errors.append(str(e)))
    return ctx, page


def settle(page, ms=700):
    page.wait_for_timeout(ms)


def run(base, browser_name, browser, out, use_axe):
    r = Report(browser_name)
    base = base.rstrip("/") + "/"
    base_origin = "{0.scheme}://{0.netloc}".format(urlparse(base))
    insecure_requests = []

    # ---------- C01, C02, C03, C04, C05, C09 on index.html, switching by clicking ----------
    ctx, page = new_page(browser)
    page.on("request", lambda req: insecure_requests.append(req.url)
            if req.url.startswith("http:") and not req.url.startswith(base_origin) else None)
    page.goto(base, wait_until="networkidle")
    settle(page)
    head = page.evaluate("""() => ({
        charset: (document.querySelector('meta[charset]') || {}).getAttribute
                 ? document.querySelector('meta[charset]').getAttribute('charset') : null,
        viewport: !!document.querySelector('meta[name=viewport][content*="width=device-width"]'),
        title: document.title,
        sections: [...document.querySelectorAll('[data-section]')].map(s => s.dataset.section)
    })""")
    r.add("C04", (head["charset"] or "").lower() == "utf-8" and head["viewport"] and head["title"].strip(),
          f"index: charset={head['charset']} viewport={head['viewport']} title={head['title']!r}")
    missing = [s for s in SECTIONS if s not in head["sections"]]
    r.add("C03", not missing, f"sections found={head['sections']} missing={missing}")

    for lang in ("kk", "ru", "en", "kk"):
        btn = page.locator(f'[data-testid="lang-{lang}"]')
        if btn.count() != 1:
            r.add("C01", False, f"button lang-{lang} count={btn.count()}")
            continue
        btn.click()
        settle(page, 200)
        state = page.evaluate("""(lang) => {
            const t = k => window.I18n.t(k, lang);
            const bad = [...document.querySelectorAll('[data-i18n]')]
                .filter(el => el.textContent !== t(el.dataset.i18n)).map(el => el.dataset.i18n);
            const navBad = [...document.querySelectorAll('.site-nav a')]
                .filter(a => a.textContent !== t(a.dataset.i18n)).map(a => a.dataset.i18n);
            const desc = document.querySelector('meta[name=description]').getAttribute('content');
            const imgs = [...document.images];
            return {
                htmlLang: document.documentElement.lang,
                pressed: [...document.querySelectorAll('[data-testid^="lang-"]')]
                           .filter(b => b.getAttribute('aria-pressed') === 'true').map(b => b.dataset.testid),
                titleOk: document.title === t('meta.title'),
                descOk: desc === t('meta.description'),
                altOk: imgs.every(i => i.alt === t(i.dataset.i18nAttr.split(':')[1])),
                navBad, bad,
                noAlt: imgs.filter(i => !i.getAttribute('alt') || !i.getAttribute('alt').trim()).length,
                title: document.title
            };
        }""", lang)
        r.add("C01", state["htmlLang"] == lang and state["pressed"] == [f"lang-{lang}"],
              f"click lang-{lang}: html lang={state['htmlLang']} pressed={state['pressed']}")
        r.add("C02", state["titleOk"] and state["descOk"] and state["altOk"] and not state["navBad"] and not state["bad"],
              f"{lang}: title={state['title']!r} desc={state['descOk']} alt={state['altOk']} "
              f"navMismatch={state['navBad']} textMismatch={state['bad']}")
        r.add("C05", state["noAlt"] == 0, f"{lang}: images without alt={state['noAlt']}")
    page.screenshot(path=str(out / f"{browser_name}-index-kk-desktop.png"), full_page=True)

    # ---------- C07, C08: links and assets ----------
    urls = set()
    hashes = set()
    for path in ("", "404.html"):
        page.goto(urljoin(base, path), wait_until="networkidle")
        found = page.evaluate("""() => [
            ...[...document.querySelectorAll('a[href]')].map(a => a.getAttribute('href')),
            ...[...document.querySelectorAll('link[href]')].map(l => l.getAttribute('href')),
            ...[...document.querySelectorAll('script[src],img[src]')].map(e => e.getAttribute('src'))
        ]""")
        for href in found:
            if href.startswith("mailto:"):
                continue
            if href.startswith("#"):
                hashes.add(href[1:])
                continue
            full = urljoin(urljoin(base, path), href)
            frag = urlparse(full).fragment
            if frag:
                hashes.add(frag)
            urls.add(full.split("#")[0])
    page.goto(base, wait_until="networkidle")
    ids = set(page.evaluate("() => [...document.querySelectorAll('[id]')].map(e => e.id)"))
    missing_ids = sorted(h for h in hashes if h and h not in ids)
    r.add("C07", not missing_ids, f"anchors checked={sorted(hashes)} missing={missing_ids}")
    req = ctx.request
    for u in sorted(urls):
        if u.startswith("http:") and not u.startswith(base_origin):
            r.add("C08", False, f"insecure link {u}")
        try:
            resp = req.head(u, timeout=15000) if not u.startswith(base_origin) else req.get(u, timeout=15000)
            if resp.status in (403, 405) and not u.startswith(base_origin):
                resp = req.get(u, timeout=15000)
            r.add("C07", resp.status == 200, f"{resp.status} {u}")
            ctype = resp.headers.get("content-type", "")
            if u.startswith(base_origin) and any(t in ctype for t in ("html", "css", "javascript")):
                hits = INSECURE_RE.findall(resp.text())
                r.add("C08", not hits, f"{u}: insecure URL strings={len(hits)}")
        except Exception as exc:  # network error = failed link
            r.add("C07", False, f"ERROR {u}: {exc}")
    r.add("C08", not insecure_requests, f"insecure network requests={insecure_requests}")
    r.add("C09", not page.errors, f"index console/page errors={page.errors}")
    ctx.close()

    # ---------- C06: 375 px ----------
    for lang in LANGS:
        ctx, page = new_page(browser, 375, 740)
        page.goto(urljoin(base, f"?lang={lang}"), wait_until="networkidle")
        settle(page)
        m = page.evaluate("""() => {
            const vis = el => { const r = el.getBoundingClientRect(); return r.width > 0 && r.height > 0
                && r.right <= document.documentElement.clientWidth + 1; };
            return {
                scrollWidth: document.documentElement.scrollWidth,
                clientWidth: document.documentElement.clientWidth,
                buttons: [...document.querySelectorAll('[data-testid^="lang-"]')].filter(vis).length,
                navLinks: [...document.querySelectorAll('.site-nav a')].filter(vis).length,
                navTotal: document.querySelectorAll('.site-nav a').length
            };
        }""")
        ok = m["scrollWidth"] <= m["clientWidth"] and m["buttons"] == 3 and m["navLinks"] == m["navTotal"]
        r.add("C06", ok, f"{lang} 375px: scrollWidth={m['scrollWidth']} clientWidth={m['clientWidth']} "
                         f"visible buttons={m['buttons']} nav={m['navLinks']}/{m['navTotal']}")
        page.screenshot(path=str(out / f"{browser_name}-index-{lang}-375.png"), full_page=True)
        r.add("C09", not page.errors, f"{lang} 375px errors={page.errors}")
        ctx.close()

    # ---------- C10: missing path; C11: 404.html ----------
    ctx, page = new_page(browser)
    resp = page.goto(urljoin(base, "this-page-does-not-exist-404-check"), wait_until="networkidle")
    has_buttons = page.locator('[data-testid="lang-kk"]').count() == 1
    r.add("C10", resp is not None and resp.status == 404 and has_buttons,
          f"missing path: status={resp.status if resp else None} site 404 page with language buttons={has_buttons}")
    page.screenshot(path=str(out / f"{browser_name}-missing-path.png"), full_page=True)
    # D-04: the deliberate 404 makes Chromium log "Failed to load resource ... 404" for the main document.
    # That message is expected for this request only; any other error still fails C09.
    unexpected = [e for e in page.errors if "status of 404" not in e]
    r.add("C09", not unexpected, f"missing path: unexpected errors={unexpected} "
                                 f"(expected 404 messages ignored={len(page.errors) - len(unexpected)})")
    page.errors.clear()
    page.goto(urljoin(base, "404.html"), wait_until="networkidle")
    settle(page)
    for lang in LANGS:
        page.click(f'[data-testid="lang-{lang}"]')
        st = page.evaluate("(l) => ({lang: document.documentElement.lang, title: document.title,"
                           " ok: document.title === window.I18n.t('notfound.metaTitle', l)})", lang)
        r.add("C11", st["lang"] == lang and st["ok"], f"404.html {lang}: html lang={st['lang']} title={st['title']!r}")
    home = page.locator("[data-home-link]")
    r.add("C11", home.count() == 1, f"home link present={home.count() == 1}")
    if home.count() == 1:
        home.click()
        page.wait_for_load_state("networkidle")
        r.add("C11", urlparse(page.url).path in ("/", "/index.html"), f"home link leads to {page.url}")
    page.screenshot(path=str(out / f"{browser_name}-404-page.png"), full_page=True)
    r.add("C09", not page.errors, f"404 errors={page.errors}")
    ctx.close()

    # ---------- C12, C13: contact form ----------
    for lang in LANGS:
        ctx, page = new_page(browser, 375, 740)
        page.goto(urljoin(base, f"?lang={lang}"), wait_until="networkidle")
        page.click("#contact-form button[type=submit]")
        msgs = page.evaluate("""(l) => {
            const t = k => window.I18n.t(k, l);
            const txt = id => document.getElementById(id).textContent;
            return { name: txt('cf-name-error') === t('form.error.name'),
                     email: txt('cf-email-error') === t('form.error.emailRequired'),
                     message: txt('cf-message-error') === t('form.error.message'),
                     focus: document.activeElement.id,
                     sample: txt('cf-email-error') };
        }""", lang)
        r.add("C12", msgs["name"] and msgs["email"] and msgs["message"] and msgs["focus"] == "cf-name",
              f"{lang} empty submit: messages match={msgs['name'] and msgs['email'] and msgs['message']} "
              f"focus={msgs['focus']} sample={msgs['sample']!r}")
        page.fill("#cf-name", "Test Visitor")
        page.fill("#cf-email", "not-an-email")
        page.fill("#cf-message", "A test message for validation.")
        page.click("#contact-form button[type=submit]")
        bad = page.evaluate("(l) => document.getElementById('cf-email-error').textContent === window.I18n.t('form.error.email', l)", lang)
        r.add("C12", bad, f"{lang} invalid e-mail message shown in {lang}={bad}")
        if lang == "en":
            page.screenshot(path=str(out / f"{browser_name}-form-errors-en.png"), full_page=False)
            navigations = []
            page.on("framenavigated", lambda f: navigations.append(f.url))
            page.fill("#cf-email", "visitor@example.com")
            page.click("#contact-form button[type=submit]")
            settle(page, 300)
            status = page.evaluate("document.getElementById('cf-status').textContent")
            opened = status == page.evaluate("window.I18n.t('form.status.opening','en')")
            r.add("C13", opened, f"valid form: status={status!r}")
        r.add("C09", not page.errors, f"{lang} form errors={page.errors}")
        ctx.close()

    # ---------- C14: anchor navigation ----------
    for width in (1280, 375):
        ctx, page = new_page(browser, width, 800)
        page.goto(base, wait_until="networkidle")
        page.click('.site-nav a[href$="#projects"]')
        settle(page, 1200)
        pos = page.evaluate("""() => ({
            hash: location.hash,
            top: document.getElementById('projects-title').getBoundingClientRect().top,
            header: document.querySelector('.site-header').getBoundingClientRect().bottom,
            vh: window.innerHeight
        })""")
        ok = pos["hash"] == "#projects" and pos["header"] <= pos["top"] < pos["vh"]
        r.add("C14", ok, f"{width}px: hash={pos['hash']} heading top={pos['top']:.0f} header bottom={pos['header']:.0f}")
        ctx.close()

    # ---------- C15: persistence ----------
    ctx, page = new_page(browser)
    page.goto(base, wait_until="networkidle")
    page.click('[data-testid="lang-ru"]')
    page.reload(wait_until="networkidle")
    after = page.evaluate("document.documentElement.lang")
    stored = page.evaluate("localStorage.getItem('lang')")
    r.add("C15", after == "ru", f"after clicking RU and reload: html lang={after} stored={stored!r}")
    keys = page.evaluate("Object.keys(localStorage)")
    r.add("C15", keys == ["lang"], f"localStorage keys={keys}")
    page.click('[data-testid="lang-en"]')
    page.goto(urljoin(base, "?lang=kk"), wait_until="networkidle")
    over = page.evaluate("document.documentElement.lang")
    r.add("C15", over == "kk", f"stored en + ?lang=kk: html lang={over}")
    ctx.close()

    # ---------- C16: keyboard ----------
    ctx, page = new_page(browser)
    page.goto(base, wait_until="networkidle")
    settle(page)
    seen, invisible = [], []
    for _ in range(40):
        page.keyboard.press("Tab")
        info = page.evaluate("""() => {
            const el = document.activeElement; const cs = getComputedStyle(el);
            return { id: el.dataset.testid || el.id || el.className || el.tagName,
                     tag: el.tagName,
                     visible: (cs.outlineStyle !== 'none' && parseFloat(cs.outlineWidth) > 0) || cs.boxShadow !== 'none' };
        }""")
        if info["tag"] == "BODY":
            break
        seen.append(info["id"])
        if not info["visible"]:
            invisible.append(info["id"])
    r.add("C16", bool(seen) and seen[0] == "skip-link", f"first Tab focus={seen[0] if seen else None}")
    r.add("C16", all(f"lang-{l}" in seen for l in LANGS), f"Tab reaches language buttons={all(f'lang-{l}' in seen for l in LANGS)} ({len(seen)} stops)")
    r.add("C16", not invisible, f"focus without visible outline={invisible}")
    ctx.close()

    # ---------- C17, C18, C19: content ----------
    ctx, page = new_page(browser)
    page.goto(base, wait_until="networkidle")
    c = page.evaluate("""() => ({
        eduEntries: document.querySelectorAll('[data-section=education] .card').length,
        subjects: document.querySelectorAll('[data-section=subjects] li').length,
        ndLinks: [...document.querySelectorAll('[data-section=projects] .card')]
                  .filter(c => c.textContent.includes('NeuroDent'))
                  .map(c => c.querySelectorAll('a, img, picture, video').length)
    })""")
    r.add("C17", c["eduEntries"] >= 2, f"education entries={c['eduEntries']} (need KBTU + previous school)")
    r.add("C17", 5 <= c["subjects"] <= 8, f"subject items={c['subjects']} (need 5-8)")
    r.add("C18", c["ndLinks"] == [0], f"NeuroDent card links/images={c['ndLinks']}")
    for lang in LANGS:
        page.click(f'[data-testid="lang-{lang}"]')
        ok = page.evaluate("""(l) => { const s = document.querySelector('[data-section=privacy]').textContent;
            return s.includes(window.I18n.t('privacy.storage', l)) && s.includes('localStorage'); }""", lang)
        r.add("C19", ok, f"{lang}: privacy storage statement shown={ok}")
    ctx.close()

    # ---------- C20: graceful failure ----------
    ctx, page = new_page(browser, java_script_enabled=False)
    page.goto(base, wait_until="load")
    try:
        text = page.locator("[data-section=education] h2").inner_text(timeout=10000)
        lang_attr = page.locator("html").get_attribute("lang")
        r.add("C20", text.strip() == "Education" and lang_attr == "en", f"JS disabled: education heading={text!r} html lang={lang_attr}")
    except Exception:  # e.g. a hosting anti-bot page that needs JavaScript never shows the content
        r.add("C20", False, f"JS disabled: page content not reached (url={page.url}, title={page.title()!r})")
    ctx.close()
    ctx, page = new_page(browser)
    page.add_init_script("""Object.defineProperty(window, 'localStorage', { get() { throw new Error('blocked'); } });""")
    page.goto(base, wait_until="networkidle")
    page.click('[data-testid="lang-kk"]')
    blk = page.evaluate("document.documentElement.lang")
    r.add("C20", blk == "kk" and not page.errors, f"localStorage blocked: switch to kk -> html lang={blk} errors={page.errors}")
    ctx.close()

    # ---------- C21: axe-core ----------
    if use_axe:
        ctx, page = new_page(browser, bypass_csp=True)
        loaded = False
        for lang in LANGS:
            page.goto(urljoin(base, f"?lang={lang}"), wait_until="networkidle")
            settle(page)
            for url in AXE_URLS:
                try:
                    page.add_script_tag(url=url)
                    loaded = True
                    break
                except Exception:
                    continue
            if not loaded:
                r.add("C21", False, "axe-core could not be loaded from the CDN")
                break
            res = page.evaluate("""async () => { const r = await axe.run(document,
                { runOnly: { type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa'] } });
                return r.violations.map(v => ({ id: v.id, impact: v.impact, nodes: v.nodes.length })); }""")
            r.add("C21", not res, f"{lang}: axe violations={res}")
        ctx.close()

    return r


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("base")
    ap.add_argument("--browsers", default="chromium")
    ap.add_argument("--out", default="docs/evidence/tests")
    ap.add_argument("--no-axe", action="store_true")
    args = ap.parse_args()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)

    failed_total = 0
    origin = "{0.scheme}://{0.netloc}".format(urlparse(args.base))
    lines = []
    with sync_playwright() as p:
        for name in args.browsers.split(","):
            browser = getattr(p, name).launch()
            started = time.strftime("%Y-%m-%d %H:%M:%S")
            rep = run(args.base, name, browser, out, not args.no_axe)
            data = {"base_url": "<BASE_URL>", "base_host": urlparse(args.base).netloc,
                    "base_scheme": urlparse(args.base).scheme, "browser": name,
                    "browser_version": browser.version, "started": started, "checks": rep.checks}
            browser.close()
            # The base origin is replaced by <BASE_URL> so saved evidence carries no plain-HTTP URL of the local server.
            text = json.dumps(data, ensure_ascii=False, indent=2).replace(origin, "<BASE_URL>")
            (out / f"results-{name}.json").write_text(text, encoding="utf-8")
            lines.append(f"=== {name} {data['browser_version']} on {data['base_host']} ({data['base_scheme']}) at {started}")
            for cid in sorted(rep.checks):
                c = rep.checks[cid]
                failed_total += 0 if c["ok"] else 1
                lines.append(f"{'PASS' if c['ok'] else 'FAIL'} {cid}")
                for d in c["details"]:
                    lines.append("      " + d.replace(origin, "<BASE_URL>"))
            lines.append("")
    lines.append(f"SUMMARY: {failed_total} failing check group(s)")
    summary = "\n".join(lines) + "\n"
    (out / f"summary-{args.browsers.replace(',', '-')}.txt").write_text(summary, encoding="utf-8")
    print(summary)
    sys.exit(1 if failed_total else 0)

if __name__ == "__main__":
    main()
