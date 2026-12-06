# Agent instructions

Instructions for AI coding agents (and humans) working in this repository.

## Scope

- Personal website of Aliaidar Abilmansur (KBTU, student ID 24B030978) in Kazakh (`kk`), Russian (`ru`) and English (`en`), plus its TSIS #01 evidence package.
- Website: `src/index.html` (all content sections) and `src/404.html`. Static HTML + one CSS file + vanilla JS. No backend, no database, no authentication.
- Requirements: `docs/requirements.csv` (FR-xx, NFR-xx, US-xx, AC-xx). Design: `docs/03_design.md`.
- Facts about the student come only from the student. Never invent achievements, grades, certificates, test results, manual tests, checkpoints or AI exchanges. Unknown facts get a `TODO(STUDENT)` marker.

## Commands

```bash
# Serve the site locally (port 8000)
python3 -m http.server -d src 8000

# Helper scripts (checks, PDF/PPTX builds) live in docs/evidence/scripts/
ls docs/evidence/scripts/

# Before tagging a release: no insecure (non-HTTPS) URLs and no TODO(STUDENT) left in src/
grep -rnE "http:/{2}" src/ | grep -v "xmlns=" ; grep -rn "TODO(STUDENT)" src/
# (the only allowed match is the SVG namespace identifier in favicon.svg: it is never fetched)

# Smoke check (Playwright): lang, title, overflow at 375 px, console errors, alt text, screenshots
python docs/evidence/scripts/smoke_check.py BASE_URL [SCREENSHOT_DIR PREFIX]

# Release
git tag v1.0 && git push origin v1.0
```

## Conventions

Structure:
- Keep the course template layout exactly (case-sensitive): `README.md`, `AGENTS.md`, `LICENSES.md`, `submission.json`, `src/`, `docs/`, `ai/`, `submission/`. Do not add new top-level folders; helper scripts go in `docs/evidence/scripts/`.
- `src/` must equal what is uploaded to InfinityFree `htdocs`: `index.html`, `404.html`, `.htaccess`, `favicon.svg`, `robots.txt`, `assets/css/styles.css`, `assets/js/i18n.js`, `assets/js/main.js`.
- No build step, no framework, no npm dependencies in `src/`. System font stack only.

i18n:
- All user-visible strings live in `src/assets/js/i18n.js` as `{ kk: {...}, ru: {...}, en: {...} }` with the same keys in every language.
- Keys are dot-separated; the first segment is the section (`meta`, `nav`, `intro`, `edu`, `subjects`, `projects`, `form`, `privacy`, `notfound`, …); later segments are lower camelCase when they need two words (`intro.ctaProjects`, `form.error.emailRequired`, `notfound.metaTitle`). New keys go into the block of their section; `check_i18n.py` must stay green.
- Text: `data-i18n="key"`. Attributes: `data-i18n-attr="alt:key;aria-label:key2"`. Insert with `textContent`/`setAttribute`, never `innerHTML`.
- The HTML keeps English as default content so the page is readable without JavaScript.
- Language order: `?lang=` → `localStorage` (`lang`, wrapped in try/catch) → `navigator.language` → `en`.

Test hooks (do not rename; checked automatically):
- Language buttons on every main page: `data-testid="lang-kk"`, `data-testid="lang-ru"`, `data-testid="lang-en"`, always visible. No hamburger menu (if one is ever added, its button is `data-testid="menu"`).
- Switching language sets `<html lang>` to `kk` / `ru` / `en` and `aria-pressed="true"` on the active button only.
- Sections: `data-section="intro|education|subjects|activities|projects|plans|contact|privacy"`.
- Every page: `<meta charset="utf-8">`, viewport meta, translated `<title>` and meta description. Every image has translated alt text. No horizontal scrolling at 375 px.

Files and commits:
- Every text file is UTF-8. Documentation (`docs/`, `ai/`, README, AGENTS) is in English; website content is in kk/ru/en.
- Conventional Commits, one logical step per commit: `docs:`, `feat:`, `test:`, `fix:`, `refactor:`, `chore:`.
- Each AI exchange is recorded verbatim in `ai/exchange-NN.md` using the template front matter (`id`, `date`, `tool`, `model`, `stage`).

## Acceptance criteria

Full text in `docs/requirements.csv`; every AC must map to at least one test in `docs/tests.csv`.

| AC | Story | Summary |
| --- | --- | --- |
| AC-01 | US-01 | KK button: all text, title and meta description in Kazakh; `<html lang="kk">` |
| AC-02 | US-01 | RU then EN: `<html lang>` follows; only the active button has `aria-pressed="true"` |
| AC-03 | US-02 | Chosen language survives reload |
| AC-04 | US-02 | `?lang=kk` overrides the saved preference |
| AC-05 | US-03 | Nav link "Projects" scrolls to the projects section |
| AC-06 | US-03 | At 375 px: nav and three language buttons visible, no horizontal scroll |
| AC-07 | US-04 | Education shows KBTU, programme and previous high school |
| AC-08 | US-04 | Each of 5–8 subjects has a one-line description |
| AC-09 | US-05 | NeuroDent card: role and stack only; no repo link, code, client data or screenshots |
| AC-10 | US-05 | Every link and asset is https:// or relative and works |
| AC-11 | US-06 | Invalid form input: translated validation message, no mail client opens |
| AC-12 | US-06 | Valid form: mail client opens with a pre-filled message; nothing stored |
| AC-13 | US-07 | Unknown URL on the deployed site shows the trilingual 404 page with language buttons and a home link |
| AC-14 | US-08 | Privacy section: only the language preference is stored; no cookies or analytics |
| AC-15 | US-09 | Keyboard: skip link first; visible focus on every interactive element |

## Rules

- Public repository: no secrets or private data.
- All hosting platforms, URLs and assets use HTTPS.
- Never commit passwords, tokens, FTP/hosting credentials or test logins, in files or in history. `.env` and logs are ignored by `.gitignore`.
- Never publish a phone number, home address, date of birth, grades, documents or private photos.
- NeuroDent is a commercial secret: no repository links, code, client data or product screenshots.
- No hidden or visible text addressed to graders or AI checking tools.
- No third-party scripts, fonts, analytics or trackers. Every reused item is listed in `LICENSES.md`.
