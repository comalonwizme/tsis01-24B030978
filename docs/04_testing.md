# Testing, security and quality

Test cases with real results are in [tests.csv](tests.csv). All results below come from runs on 2026-12-06 against the **local** server; deployed-site tests are added only after deployment (see [06_deployment.md](06_deployment.md)).

## Automated checks

Tool: [`docs/evidence/scripts/check_site.py`](evidence/scripts/check_site.py) (Python + Playwright). It takes the base URL as an argument, so the same script runs against the local server and the deployed HTTPS site.

```bash
# 1. serve the site
python3 -m http.server -d src 8000
# 2. in another shell (Playwright installed: pip install playwright && python -m playwright install chromium firefox)
python docs/evidence/scripts/check_site.py BASE_URL --browsers chromium
python docs/evidence/scripts/check_site.py BASE_URL --browsers firefox
# BASE_URL = the local server address (127.0.0.1:8000) or the deployed https:// URL
# 3. regenerate the traceability table below
python3 docs/evidence/scripts/traceability.py
```

Output: `docs/evidence/tests/results-<browser>.json` (every check with details), `summary-<browser>.txt` (human-readable) and screenshots in `docs/evidence/tests/`. The base URL is written as `<BASE_URL>` in saved files.

| Check | What is verified | Used by |
| --- | --- | --- |
| C01 | Buttons `lang-kk/ru/en` exist; a click sets `<html lang>` and `aria-pressed` on the active button only | T-01, T-02 |
| C02 | Title, meta description, img alt, nav labels and every `data-i18n` text equal the strings of the chosen language | T-01, T-02 |
| C03 | All 8 `data-section` blocks present | T-20, T-21 |
| C04 | `meta charset=utf-8`, viewport meta, non-empty title | T-20, T-21 |
| C05 | Every `<img>` has non-empty alt | T-01 |
| C06 | 375 px: `scrollWidth <= clientWidth` in kk/ru/en; buttons and nav visible | T-06 |
| C07 | Every link/asset on index.html and 404.html answers 200 (external: HEAD, then GET); mailto skipped; `#anchors` exist | T-10 |
| C08 | No insecure network requests; no insecure URL strings in served HTML/CSS/JS (SVG `xmlns` excluded) | T-10 |
| C09 | No console errors or page errors | T-18 |
| C10 | A missing path returns 404 with the site's own 404 page | T-14 |
| C11 | `/404.html`: language buttons work, home link works | T-13 |
| C12 | Contact form: empty / invalid e-mail → messages in the current language, focus on the first invalid field | T-11 |
| C13 | Contact form: valid input → status message and `mailto:` link | T-12 |
| C14 | Nav link "Projects" scrolls the heading into view below the sticky header (1280 and 375 px) | T-05 |
| C15 | Choice persists after reload; `?lang=` overrides the saved value; localStorage holds only `lang` | T-03, T-04 |
| C16 | Keyboard: first Tab = skip link; Tab reaches the language buttons; visible focus outline on every stop | T-16 |
| C17 | Content: education ≥ 2 entries; subjects 5–8 items | T-07, T-08 |
| C18 | NeuroDent card has no links or images | T-09 |
| C19 | Privacy statement shown in kk/ru/en | T-15 |
| C20 | JavaScript disabled → English content; localStorage blocked → switching still works | T-19 |
| C21 | axe-core 4.10.2 (WCAG 2.0/2.1 A + AA rules) → 0 violations, loaded from an HTTPS CDN | T-17 |

Other automated checks:

- i18n key parity (same 61 keys in kk/ru/en; every key used in HTML exists): Node check, recorded in [ai/exchange-02.md](../ai/exchange-02.md).
- Secret scan of the full git history: `git log -p | grep -iE "password|token|secret|ftp"` → [security-git-history.txt](evidence/tests/security-git-history.txt) (T-22).
- Insecure URL scan of `src/` and of added lines in history → [security-insecure-urls.txt](evidence/tests/security-insecure-urls.txt) (T-23).

Browsers: Chromium 159.0.8154.6 and Firefox 159.0 (Playwright builds). WebKit was **not tested**: `playwright install webkit` stopped because the host is missing WebKit's system libraries (`libicu74`, `libxml2`), which Playwright only provides for Ubuntu/Debian. A test on a real Safari/iOS device is part of the manual checklist below.

Run results (local server, 2026-12-06): Chromium 17 of 21 check groups pass, Firefox 18 of 21. Failing groups: C17 and C13 (missing student facts and public e-mail), C10 (the local server ignores `.htaccess`), C09 (Chromium only).

## Traceability (AC → test → result)

Generated from `requirements.csv` and `tests.csv` by `docs/evidence/scripts/traceability.py`; do not edit by hand.

<!-- traceability:start -->
| AC | User story | FR | Tests | Results | Status |
| --- | --- | --- | --- | --- | --- |
| AC-01 | US-01 | FR-01 | T-01 | PASS | PASS |
| AC-02 | US-01 | FR-01 | T-02 | PASS | PASS |
| AC-03 | US-02 | FR-02 | T-03 | PASS | PASS |
| AC-04 | US-02 | FR-02 | T-04 | PASS | PASS |
| AC-05 | US-03 | FR-11 | T-05 | PASS | PASS |
| AC-06 | US-03 | FR-11 | T-06 | PASS | PASS |
| AC-07 | US-04 | FR-04 | T-07 | FAIL | FAIL |
| AC-08 | US-04 | FR-04 | T-08 | FAIL | FAIL |
| AC-09 | US-05 | FR-07 | T-09 | PASS | PASS |
| AC-10 | US-05 | FR-07 | T-10 | PASS | PASS |
| AC-11 | US-06 | FR-09 | T-11 | PASS | PASS |
| AC-12 | US-06 | FR-09 | T-12 | FAIL | FAIL |
| AC-13 | US-07 | FR-12 | T-13, T-14 | PASS, FAIL | FAIL |
| AC-14 | US-08 | FR-10 | T-15 | PASS | PASS |
| AC-15 | US-09 | FR-11 | T-16 | PASS | PASS |

Tests without an AC: T-17 (accessibility, PASS), T-18 (error-handling, FAIL), T-19 (error-handling, PASS), T-20 (browser, FAIL), T-21 (browser, PASS), T-22 (security, PASS), T-23 (security, PASS).
Totals: 23 tests, 17 PASS, 6 FAIL.
<!-- traceability:end -->

## Manual user testing

Status: **Not performed yet.** It must be done by at least one other person on a real device. TODO(STUDENT): run the session and fill in the table. Use only the tester's first name or initials (with their consent).

Checklist for the tester (give them the site URL, no other instructions):

1. Open the site on your phone. Switch the language to Kazakh, then Russian, then English. Is everything translated? Is anything cut off or overlapping?
2. Reload the page. Does it stay in the language you chose last?
3. Using the menu, go to "Projects", then "Contact". Did you land on the right section?
4. Find where the student studies, the programme and the previous school.
5. Find what the student has built. Is anything unclear or exaggerated?
6. In the contact form, press the button with everything empty. Are the error messages clear and in the current language?
7. Fill the form with a wrong e-mail, then a correct one, and press the button. What happens?
8. Type a non-existent address (for example `/abc`). What do you see, and can you get back?
9. On a computer, use only the Tab and Enter keys: can you reach the language buttons and the menu, and can you always see where you are?
10. Overall: what was confusing, slow or missing?

| # | Tester (first name or initials) | Device | Browser | Task (checklist item) | Observed result | Issue |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | TODO(STUDENT) | | | | | |

Issues found here go to `tests.csv` with category `manual` and to the defect table below.

## Defects and corrections

Filled during debugging (exchange 04). Failing tests at the end of the testing stage:

| Defect | Test(s) | Description | Status |
| --- | --- | --- | --- |
| D-01 | T-07, T-08 | Education lacks the previous high school; subjects list is empty | Open: waiting for student facts |
| D-02 | T-12 | Contact form cannot open a mail client: no public e-mail configured | Open: waiting for student decision |
| D-03 | T-14 | Missing path on the local server shows the server's default page instead of 404.html | Open: to analyse in exchange 04 |
| D-04 | T-18, T-20 | Chromium logs a console error during the missing-path check | Open: to analyse in exchange 04 |

## HTTPS, input validation, secrets, authentication, failure handling, backup

**HTTPS.** Every link and asset in `src/` is relative or `https://`; the only insecure-looking string is the SVG `xmlns` namespace identifier, which is never requested (T-10, T-23). `src/.htaccess` redirects HTTP to HTTPS (301), sends HSTS, and sets `upgrade-insecure-requests` in the CSP. These server rules can only be verified on InfinityFree (deployment stage); the local Python server ignores `.htaccess`.

**Security headers.** `.htaccess` sets `X-Content-Type-Options: nosniff`, `Referrer-Policy: strict-origin-when-cross-origin`, `X-Frame-Options: DENY`, `Permissions-Policy`, and a CSP with `script-src 'self'` and `style-src 'self'`; the pages contain no inline scripts or inline styles, so nothing needs `'unsafe-inline'`. To be verified on the deployed site.

**Input validation.** The only input is the contact form. Validation is client-side (name 2–80, e-mail pattern and ≤ 120, message 10–2000 characters; `maxlength` on the fields), with messages in kk/ru/en (T-11). It is a usability aid, not a security boundary: nothing is sent to a server, the form only builds a `mailto:` link with `encodeURIComponent`, and all text is inserted with `textContent`, never `innerHTML`, so input cannot inject markup.

**Secret handling.** The site needs no secrets. `.gitignore` excludes `.env`, keys and logs; FTP and hosting credentials are never written to the repository. The full-history scan found no secret values (T-22). Commits use the GitHub no-reply address.

**Authentication.** None (`has_auth: false`). The site has no private content and no server-side state, so a login would protect nothing; the course also gives no credit for a cosmetic login. Not having one removes password storage, session handling and brute-force risks.

**Graceful failure.**
- Unknown URL: `ErrorDocument 404 /404.html` serves a trilingual 404 page with a home link (T-13 locally; T-14 shows the local server does not apply `.htaccess`, so the real check is on the deployed site).
- JavaScript disabled or `i18n.js` failing: the HTML carries complete English content and anchor navigation still works (T-19); `main.js` exits early if the i18n engine is missing.
- `localStorage` unavailable (private mode, blocked storage): reads and writes are wrapped in `try/catch`; switching still works, only persistence is lost (T-19).
- A missing translation key falls back to English instead of showing a raw key.

**Backup.** The source of truth is the public GitHub repository (every commit pushed) plus the local clone; the hosted copy can be rebuilt by uploading `src/`. Release tag `v1.0` will mark the submitted version. TODO(STUDENT): optionally keep an extra offline copy (e.g. a zip of the repository on another drive).
