---
id: 2
date: 2026-12-06
tool: Claude Code
model: Claude Opus 5.5 (claude-opus-5-5)
stage: implementation
---
## Prompt summary

Initial prompt for the first version of the website (T4). Generate src/ (index.html, 404.html, styles.css, i18n.js, main.js, .htaccess, favicon.svg, robots.txt) following the requirements, design and AGENTS.md; complete kk/ru/en texts using only the personal data block, with correct Kazakh; no placeholders, missing facts become TODO(STUDENT); verify locally with Playwright (no console errors); save the prompt verbatim and the first usable output (copy of src/ plus 6 screenshots); five named commits; update LICENSES.md; record this exchange.

## Exact prompt

```text
Stage: implementation. This message is my INITIAL PROMPT for generating the first version of the website (T4). Save it verbatim in docs/evidence/initial-prompt.md.

Generate the first version of the site in src/, strictly following docs/01_requirements.md, docs/requirements.csv, docs/03_design.md and AGENTS.md:
- src/index.html, src/404.html, src/assets/css/styles.css, src/assets/js/i18n.js, src/assets/js/main.js, src/.htaccess, src/favicon.svg (own inline SVG), src/robots.txt.
- Meet every data-testid, data-section, html lang, meta, alt and 375 px rule from the context. Write complete kk/ru/en texts using only the personal data block. The Kazakh must be correct, with ә ғ қ ң ө ұ ү һ і, and must not read like machine-translation filler. List every phrase whose translation you are unsure of, so I can review it.
- No placeholders such as "Lorem ipsum" or "Your Name". If a fact is missing, add a TODO(STUDENT) to your list instead of inventing anything on the site.
- Verify locally: run `python3 -m http.server -d src 8000` and confirm the page loads with no console errors (use Playwright: `pip install playwright && python -m playwright install chromium` if it is missing).
- Save the FIRST USABLE OUTPUT: copy src/ to docs/evidence/first-output/ and take screenshots docs/evidence/first-output-<lang>-desktop.png (1280 px) and first-output-<lang>-mobile.png (375 px) for each language (6 files).
- Commits: feat: page skeleton; feat: i18n kk/ru/en; feat: styles and responsive layout; feat: contact form validation; docs: save initial prompt and first output. Push.
- Update LICENSES.md if anything was reused. Write ai/exchange-02.md and commit it.
```

## Complete response

The first version of the site is in `src/`, checked locally, saved as the first usable output, committed and pushed.

**What works now (verified with Playwright in Chromium against the local server)**
- `index.html` has all 8 `data-section` blocks. `index.html` and `404.html` both have the always-visible buttons `lang-kk` / `lang-ru` / `lang-en` (labelled Қазақша / Русский / English) and no hamburger menu.
- Switching language updates `<html lang>`, the `<title>`, the meta description, every text, the monogram `alt`, the `aria-label`s and `aria-pressed`. Language order: `?lang=` → localStorage → browser language → `en`. A `?lang=` in the URL is updated when you switch.
- `smoke_check.py`: for kk/ru/en at 1280 px and 375 px, 6 of 6 OK. Each run had the correct `lang`, no horizontal overflow, 0 console errors, 0 failed requests, 0 images without alt, and only the active button pressed.
- Contact form: empty submit gives 3 field errors plus a summary in the current language, and focus moves to the first invalid field. Switching to RU re-translates the visible errors. Invalid e-mail → "Адрес e-mail указан неверно…". A valid form → "the public contact e-mail has not been published yet". No mailto opens, because no e-mail has been provided.
- i18n: 61 keys, the same set in kk/ru/en; every key used in the HTML exists.
- `.htaccess`: HTTP→HTTPS redirect (also handles X-Forwarded-Proto), `ErrorDocument 404 /404.html`, nosniff, Referrer-Policy, X-Frame-Options, Permissions-Policy, HSTS, and a CSP with `script-src 'self'` and `style-src 'self'` (no inline scripts or styles anywhere). It has **not** been tested on InfinityFree yet.

**What you will notice**
1. Sections without your facts are intentionally sparse. Subjects and Activities show only their heading, Education shows only the KBTU card, and Projects shows only NeuroDent. The source carries `TODO(STUDENT)` comments there, and nothing visible is invented or used as a placeholder.
2. Your name is in Latin script in all three languages, because I don't know your preferred Cyrillic spelling.
3. "ВТиПО" is shown as-is in all three languages until you give the official programme names.
4. `favicon.svg` contains the standard SVG `xmlns` attribute, whose value is the W3C namespace URI starting with `http:`. That is the XML namespace identifier: it is required for an SVG file to render, and it is never fetched. It is the only insecure-URL match in `src/`. AGENTS.md now documents it as the one allowed exception, and the release grep filters it out. If you'd rather have zero matches, I can switch to a PNG favicon and an inline SVG mark.
5. Playwright was installed in a throwaway venv in the session scratchpad, not in the repo. The check script is `docs/evidence/scripts/smoke_check.py`.

**Translations to review (I am not fully sure of these)**
- kk `бағдарламалық жасақтама инженері` for "software engineer" (alternative: `бағдарламалық қамтамасыз ету инженері`).
- kk `студент-әзірлеуші` (page title) and `жалғыз әзірлеуші` for "sole developer".
- kk `Белсенділік` as the nav label for Activities, and the heading `Қызығушылықтар, жетістіктер және белсенділік`.
- kk suffixes after Latin abbreviations: `CRM-ге`, `CI/CD-ны`, `SaaS-жүйесінің`, `ҚБТУ-дың`, `ҚБТУ-дағы`.
- kk `Бакалавриаттың 3-курс студенті`, `Хат дайындау` (form button), `Электрондық поштаңыз`, `Жоғарыға оралу`.
- kk `Оқып шыққан пәндер` for "Completed subjects".
- ru `инженер-программист` for "software engineer"; `Активность` (nav) for Activities; `Дисциплины` vs `Предметы`; `Подготовить письмо` (button).
- All languages: "backend", "full-stack", "ML", "SaaS", "CI/CD" are left in Latin script on purpose.
- en/kk: `Programme: ВТиПО` / `Білім беру бағдарламасы: ВТиПО` mixes in the Russian abbreviation until the official names arrive.

**Actions taken**
1. Checked tooling: Python Playwright was missing. Created a venv in the session scratchpad and ran `pip install playwright` and `python -m playwright install chromium`: success.
2. Wrote `src/index.html` (8 sections, skip link, sticky header with the monogram `<img>` and language buttons, wrapping nav, contact form, privacy, footer; English default text; `TODO(STUDENT)` comments where facts are missing), `src/404.html` (absolute asset paths, same header/nav, home link), `src/favicon.svg`, `src/robots.txt`, `src/.htaccess`; removed `src/.gitkeep`. A grep showed 1 insecure-URL match: the SVG namespace (kept, see note 4). Commit ea6b2e0 "feat: page skeleton with sections, 404 page, favicon and .htaccess".
3. Wrote `src/assets/js/i18n.js` (kk/ru/en string table and engine: resolve, apply, setLanguage; textContent/setAttribute only; localStorage in try/catch) and the first part of `src/assets/js/main.js` (button wiring). A Node check gave parity kk=en true, ru=en true, 61 keys, no missing keys in index.html or 404.html. Commit feb3d6f "feat: i18n kk/ru/en strings and language switching".
4. Wrote `src/assets/css/styles.css`. Started `python3 -m http.server -d src 8000` (bound to 127.0.0.1) and wrote `docs/evidence/scripts/smoke_check.py`. First run: 6/6 OK. Preview screenshots showed the intro still fading in, so I added an 800 ms wait to the script. The mobile sticky header (2 rows) was taller than the scroll offset, so I set `--header-h` to 6.5rem on mobile and 3.75rem from 48rem. Re-run: all checks passed. Commit 2b466f7 "feat: styles and responsive layout".
5. Added contact-form validation and the mailto builder to `main.js` (`CONTACT_EMAIL` empty with a `TODO(STUDENT)`). A Playwright form test produced the results listed above with 0 page errors. Commit bd80f83 "feat: contact form validation with trilingual messages and mailto".
6. Wrote `docs/evidence/initial-prompt.md` (prompt verbatim), copied `src/` to `docs/evidence/first-output/`, and ran smoke_check.py with screenshots: 6 PNGs `first-output-{kk,ru,en}-{desktop,mobile}.png` (all checks passed). Viewed the kk mobile screenshot: Kazakh letters render correctly and there is no overflow. Commit 6b050b9 "docs: save initial prompt and first output" (it also contains smoke_check.py).
7. Aligned the docs with the code: components diagram (i18n.js holds the engine and writes localStorage; robots.txt added) in both `components.mmd` and `03_design.md`, which are still identical; the design file tree; the AGENTS.md src list, release grep and smoke-check command; LICENSES.md rows for favicon/monogram and the check script (Playwright, Apache-2.0, not shipped). Commit 28c4f77. Pushed.
8. Reworded the LICENSES.md intro ("shipped in `src/`"). Commit 235b92d "docs: clarify LICENSES scope for check tools". Pushed; `main` is in sync with `origin/main`.
9. Wrote this record, `ai/exchange-02.md`, committed it as "docs(ai): record exchange 02 (implementation)" and pushed.

**TODO(STUDENT)**

In `src/` (7 markers; v1.0 must not be tagged while they remain):
1. `src/index.html:73`: official programme name in kk / ru / en (replaces "ВТиПО", key `edu.kbtu.programme`).
2. `src/index.html:76`: previous high school (name, city, graduation year).
3. `src/index.html:82`: 5–8 completed subjects, one accurate line each.
4. `src/index.html:87`: hobbies / interests, achievements (or "none"), extracurricular activities.
5. `src/index.html:104`: other public projects with HTTPS links, or "none".
6. `src/index.html:110`: details for future plans.
7. `src/assets/js/main.js:10`: the public e-mail for the contact form. If you won't publish one, give GitHub/LinkedIn links and I'll replace the form with links.

Still open from exchange 01:

8. Group for submission.json.
9. Public contacts (02_content_privacy.md).
10. Photo: "none" or your own file (02_content_privacy.md, LICENSES.md).
11. Confirm the skills list and languages (English B2), and that the NeuroDent text may stay as written.
12. Preferred Cyrillic spelling of your name, if you want it on the kk/ru pages.
13. Review the translation list above.
14. InfinityFree account + subdomain + SSL; give me the https:// URL (README.md, submission.json, 04_Demo.txt).
15. Confirm 2FA on GitHub and InfinityFree.
16. vibe_project_url decision.
17. Checkpoints (08_checkpoints.md, 15 markers) and "Changes after supervision checkpoints" in 01_requirements.md, only if they took place.
18. Permission record if another person is ever named (none planned).
19. Manual test with at least one other person (exchange 03).

Next step: send the missing facts (items 1–7 at least) with prompt 03 or as a quick fill-in. I'll add them in kk/ru/en, re-run the checks and update the screenshots.

## Output used

- All of `src/` as generated: index.html, 404.html, assets/css/styles.css, assets/js/i18n.js, assets/js/main.js, .htaccess, favicon.svg, robots.txt.
- `docs/evidence/initial-prompt.md`, `docs/evidence/first-output/`, the 6 `first-output-*.png` screenshots, `docs/evidence/scripts/smoke_check.py`.
- Documentation alignment in docs/03_design.md, docs/diagrams/components.mmd, AGENTS.md, LICENSES.md.

## Problems found

- Required personal facts (programme name, high school, subjects, activities, other projects, plan details, contact e-mail) are still missing, so three sections are sparse and the form cannot open a mail client yet.
- The first screenshots caught the intro fade-in animation mid-way (text looked faded).
- On mobile the sticky header (two rows) was taller than `scroll-margin-top`, so section headings would hide under it after a nav jump.
- The SVG namespace in favicon.svg matches an insecure-URL grep, although it is not a network request.
- The design documents said main.js owned language switching and localStorage, while the implementation put the engine in i18n.js; robots.txt was missing from the AGENTS.md src list.
- LICENSES.md said "no third-party libraries" while the check script uses Playwright.

## Changes made

- Added an 800 ms wait before evaluation and screenshots in smoke_check.py.
- Set `--header-h: 6.5rem` on narrow screens and `3.75rem` from 48rem.
- Documented the xmlns exception and filtered it in the AGENTS.md release grep.
- Updated components.mmd, 03_design.md, AGENTS.md and LICENSES.md to match the code.

## Verification sources

- `docs/evidence/scripts/smoke_check.py` against the local server → `RESULT: all checks passed` (6 language × viewport combinations; lang, overflow, console errors, failed requests, alt, aria-pressed, sections).
- Playwright form test (inline script, output above): translated errors kk → ru, focus on `cf-name`, 0 `aria-invalid` after a valid fill, 0 page errors, `?lang=kk` replaced by `?lang=ru` after switching and reload kept `ru`.
- Node key-parity check of i18n.js → `parity kk=en true ru=en true keys 61`, no missing keys in index.html or 404.html.
- `grep -rnE "http:/{2}" src docs/evidence/first-output | grep -v xmlns` → no matches.
- `grep -rn "TODO(STUDENT)" src` → 7 markers (listed above).
- Screenshots: docs/evidence/first-output-{kk,ru,en}-{desktop,mobile}.png.
- Commits: ea6b2e0, feb3d6f, 2b466f7, bd80f83, 6b050b9, 28c4f77, 235b92d, and the commit that adds this file; `git status -sb` → `## main...origin/main`.
