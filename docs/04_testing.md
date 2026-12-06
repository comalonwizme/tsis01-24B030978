# Testing, security and quality

Test cases with real results are in [tests.csv](tests.csv). All results below come from runs on 2026-12-06 against the **local** server; deployed-site tests are added only after deployment (see [06_deployment.md](06_deployment.md)).

## Automated checks

Tool: [`docs/evidence/scripts/check_site.py`](evidence/scripts/check_site.py) (Python + Playwright). It takes the base URL as an argument, so the same script runs against the local server and the deployed HTTPS site.

```bash
# 1. serve the site (serve.py applies the same 404 rule as .htaccess; plain http.server does not)
python3 docs/evidence/scripts/serve.py 8000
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

- i18n key parity: [`docs/evidence/scripts/check_i18n.py`](evidence/scripts/check_i18n.py) (since exchange 05; missing / empty / undefined keys are errors, unused or untranslated keys are warnings). Run: `python3 docs/evidence/scripts/check_i18n.py`. Earlier runs used a Node one-off check (exchanges 02 and 08).
- Secret scan of the full git history: `git log -p | grep -iE "password|token|secret|ftp"` → [security-git-history.txt](evidence/tests/security-git-history.txt) (T-22).
- Insecure URL scan of `src/` and of added lines in history → [security-insecure-urls.txt](evidence/tests/security-insecure-urls.txt) (T-23).

Browsers: Chromium 159.0.8154.6 and Firefox 159.0 (Playwright builds). WebKit was **not tested**: `playwright install webkit` stopped because the host is missing WebKit's system libraries (`libicu74`, `libxml2`), which Playwright only provides for Ubuntu/Debian. A test on a real Safari/iOS device is part of the manual checklist below.

Run results (local server, 2026-12-06):

| Run | Evidence | Chromium | Firefox | Failing groups |
| --- | --- | --- | --- | --- |
| 1. Testing stage | `docs/evidence/tests/` | 17/21 | 18/21 | C09 (Chromium only), C10, C13, C17 |
| 2. After content update (exchange 08) | `docs/evidence/tests/run-2-content/` | 18/21 | not run | C09, C10, C17 |
| 3. After debugging fixes | `docs/evidence/tests/run-3-debugging/` | 20/21 | 20/21 | C17 (previous high school not provided) |
| 4. After refactoring (exchange 05) | `docs/evidence/tests/run-4-refactoring/` | 20/21 | 20/21 | C17 (unchanged; behaviour preserved). `check_i18n.py`: OK, 89 keys per language, 1 expected warning |
| 5. After review fixes (exchange 06) | `docs/evidence/tests/run-5-review/` | 20/21 | 20/21 | C17 (unchanged); no-JS form hidden (T-30); 0 axe violations |
| 6. After the student's content facts (exchange 09) | `docs/evidence/tests/run-6-content/` | 21/21 | 21/21 | none; 0 axe violations |
| 7. Hosted site https://24b030978.rf.gd (exchange 07) | `docs/evidence/tests/run-7-deployed/` | 19/21 | 19/21 | C10 and C20: hosting anti-bot check (see 06_deployment.md); 0 axe violations |

## Traceability (AC → test → result)

Generated from `requirements.csv` and `tests.csv` by `docs/evidence/scripts/traceability.py`; do not edit by hand.

<!-- traceability:start -->
| AC | User story | FR | Tests (in run order) | Results | Current status (latest test) |
| --- | --- | --- | --- | --- | --- |
| AC-01 | US-01 | FR-01 | T-01 | PASS | PASS |
| AC-02 | US-01 | FR-01 | T-02 | PASS | PASS |
| AC-03 | US-02 | FR-02 | T-03 | PASS | PASS |
| AC-04 | US-02 | FR-02 | T-04 | PASS | PASS |
| AC-05 | US-03 | FR-11 | T-05 | PASS | PASS |
| AC-06 | US-03 | FR-11 | T-06, T-29 | PASS, PASS | PASS |
| AC-07 | US-04 | FR-04 | T-07, T-32 | FAIL, PASS | PASS |
| AC-08 | US-04 | FR-04 | T-08, T-24 | FAIL, PASS | PASS |
| AC-09 | US-05 | FR-07 | T-09 | PASS | PASS |
| AC-10 | US-05 | FR-07 | T-10, T-36 | PASS, FAIL | FAIL |
| AC-11 | US-06 | FR-09 | T-11 | PASS | PASS |
| AC-12 | US-06 | FR-09 | T-12, T-25, T-35 | FAIL, PASS, FAIL | FAIL |
| AC-13 | US-07 | FR-12 | T-13, T-14, T-26 | PASS, FAIL, PASS | PASS |
| AC-14 | US-08 | FR-10 | T-15, T-38 | PASS, PASS | PASS |
| AC-15 | US-09 | FR-11 | T-16 | PASS | PASS |

Tests without an AC: T-17 (accessibility, PASS), T-18 (error-handling, FAIL), T-19 (error-handling, PASS), T-20 (browser, FAIL), T-21 (browser, PASS), T-22 (security, PASS), T-23 (security, PASS), T-27 (error-handling, PASS), T-28 (browser, PASS), T-30 (security, PASS), T-31 (accessibility, PASS), T-33 (manual, PASS), T-34 (deployed, FAIL), T-37 (deployed, FAIL).
Totals: 38 tests, 28 PASS, 10 FAIL.
<!-- traceability:end -->

## Manual user testing

Status: **Performed (reported by the student).** On 2026-12-06 the student reported that the manual test with another person took place and that everything worked ("Тестирование прошло, все классно"). Only this summary was provided: the tester, device, browser and notes per checklist item were not recorded, so the table holds only what is known (T-33). TODO(STUDENT): optionally add the tester's initials and device.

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
| 1 | Not recorded | Not recorded | Not recorded | Checklist 1–10 | Student's report: everything worked | None reported |

Issues found here go to `tests.csv` with category `manual` and to the defect table below.

## Defects and corrections

Every FAIL from the testing stage was analysed (root cause first), fixed with its own commit and re-tested; the original rows in `tests.csv` keep their FAIL result, with the fix column filled and a re-test row added. The 375 px screenshots in kk, ru and en were also inspected, and an element-by-element overflow scan was run (T-29): no overflow or clipping was found, so no layout defect was recorded. axe-core reported 0 violations in every run, so there was no accessibility defect to fix.

| Defect | test_id | Root cause | Fix | Commit |
| --- | --- | --- | --- | --- |
| D-01a | T-07 | Content missing: the previous high school was not provided (programme and faculty were later provided) | Programme and faculty added; the school added after the student provided it (exchange 09); re-test T-32 PASS | 717bf34, b3f3c2e |
| D-01b | T-08 → T-24 | Content missing: no subjects were provided at implementation time | 8 subjects from the student's list, with one-line descriptions in kk/ru/en | 717bf34 |
| D-02 | T-12 → T-25 | `CONTACT_EMAIL` was empty because no public e-mail had been approved | Student approved aliaidarmm0@gmail.com; set as the mailto target | 717bf34 |
| D-03 | T-14 → T-26 | Test environment: Python `http.server` does not read `.htaccess`, so `ErrorDocument 404 /404.html` was never applied locally | `docs/evidence/scripts/serve.py` serves `404.html` with status 404 for missing paths, mirroring production; the Apache rule itself is checked after deployment | 999d53b |
| D-04 | T-18, T-20 → T-27, T-28 | Test defect: the deliberate missing-path request makes Chromium log "Failed to load resource … 404"; `check_site.py` kept that message in the page's error list and reported it under the next check | The expected 404 message is ignored only for that request; any other console error still fails C09 | e8cd73d |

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
