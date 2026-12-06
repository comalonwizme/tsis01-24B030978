---
id: 5
date: 2026-12-06
tool: Claude Code
model: Claude Opus 5.5 (claude-opus-5-5)
stage: refactoring
---
## Prompt summary

Refactoring stage: review src/ like someone else's generated code; remove unused CSS/JS, dead and duplicate i18n keys; write and run check_i18n.py; move magic values into CSS custom properties; remove placeholders and claims not supported by the student's facts; complete LICENSES.md; keep behaviour unchanged and check_site.py green; refactor commits; record the exchange.

## Exact prompt

```text
Stage: refactoring. Review src/ the way you would review someone else's generated code: remove unused CSS and JS, dead i18n keys and duplicates; make sure every key has kk, ru and en (write docs/evidence/scripts/check_i18n.py and run it); move magic values into CSS custom properties; remove placeholders, invented claims and anything not supported by the personal data block; make sure no external dependency is missing from LICENSES.md. Do not change behaviour. After refactoring, re-run check_site.py; it must stay green. Commits: refactor: …. Write ai/exchange-05.md and commit it.
```

## Complete response

Refactoring is done. I reviewed `src/` as if someone else's AI had generated it, made 5 refactor commits, and re-ran everything after each one. Behaviour is unchanged: Chromium 20/21 and Firefox 20/21, the same as before; the only FAIL is still C17 (previous high school).

**New tool:** `docs/evidence/scripts/check_i18n.py`. Missing, empty or undefined keys are errors; unused keys and kk/ru values identical to en are warnings. Result: OK, 89 keys in each language, every key used. One expected warning: ru `form.mail.emailLabel` = "E-mail".

**What I changed**
| Commit | Finding | Change |
| --- | --- | --- |
| 4a2966e | i18n.js mixed `'…'` and `"…"` (99 values from exchange 08); `footer.copy` identical in all 3 languages; a `languagechange` event nobody listened to; unused exports `supported`, `current`; unused class `brand-name` | One quote style; footer text is static HTML; dead code and unused exports removed |
| 13030d1 | Repeated literals in CSS (font sizes ×7, pill radius ×3, tap heights, portrait, form width, borders, focus width) and a no-op `min-height: 0` | 18 new custom properties; the no-op rule removed. Single-use values and media-query breakpoints stay literal (breakpoints can't use custom properties) |
| e97a185 | Form limits 2/80/120/10/2000 hard-coded in the validators | `LIMITS` object + `inRange()`; checked against the `maxlength` attributes (80/120/2000) |
| b2a809e | Content not supported by your facts: "(Q-learning, SARSA)" in the RL subject; the heading "Interests, achievements and activities" promised achievements that are not on the page | Removed the RL detail; section and nav renamed to "Interests" (kk «Қызығушылықтар», ru «Интересы»), with a TODO to rename it back when you give achievements/activities |
| 5af533e | LICENSES.md missed axe-core (used in tests) and ImageMagick (used on the photo) | Added both (MPL-2.0; ImageMagick License); neither is shipped in `src/` |

**What I checked and left as is**
- Unused CSS: every class selector in the CSS is used in HTML. No dead rules except the no-op above.
- Placeholders: none ("Lorem", "Your Name" and similar are absent).
- Remaining claims, all traceable: NeuroDent (planning data), skills and subject names (your message), project texts (your public READMEs), plans (written at your request).
- The header and nav are duplicated in `index.html` and `404.html`. I kept this on purpose: there is no build step, and the design (DD-01/DD-02) accepts it.
- The subject descriptions are still my wording; please review them.

**Actions taken**
1. Wrote and ran `check_i18n.py` (OK, 3 warnings at first). Commit 1441979.
2. Scanned CSS classes vs HTML/JS and literal sizes in CSS; listed the unused JS API.
3. Normalised i18n.js and removed the duplicate key and dead code; quick smoke check passed. Commit 4a2966e.
4. CSS tokens. My first replacement script stopped on a no-op entry before writing anything; I removed the entry and re-ran it. Smoke check passed. Commit 13030d1.
5. Named the form limits; `node --check` OK. Commit e97a185.
6. Full `check_site.py` in Chromium and Firefox: 20/21 each.
7. Content cleanup; `check_i18n.py` OK; Chromium and Firefox re-run 20/21. Commit b2a809e.
8. LICENSES.md (5af533e); run history in `04_testing.md` and evidence in `docs/evidence/tests/run-4-refactoring/` (98cca1d). Pushed.
9. Wrote this record, `ai/exchange-05.md`, committed it as "docs(ai): record exchange 05 (refactoring)" and pushed.

**TODO(STUDENT)**
1. Previous high school (the last FAIL).
2. Achievements and extracurricular activities, or "none" (then the section gets its full name back).
3. Review the subject descriptions and translations.
4. Exact InfinityFree domain + SSL, and `~/.netrc` for the upload.
5. Manual test with another person; checkpoints; 2FA; vibe_project_url.

Next step: prompt 06 (review).

## Output used

- `src/assets/js/i18n.js`, `src/assets/js/main.js`, `src/assets/css/styles.css`, `src/index.html`, `src/404.html` (refactored).
- `docs/evidence/scripts/check_i18n.py` (new); `docs/evidence/tests/run-4-refactoring/` (check_site results for Chromium and Firefox, check-i18n.txt).
- `LICENSES.md`, `docs/04_testing.md`.

## Problems found

- Inconsistent quoting and a duplicate key in i18n.js; dead event dispatch and unused exports; one unused HTML class.
- Repeated literal values in CSS; one no-op rule.
- Magic numbers in form validation duplicated from HTML maxlength.
- Two pieces of content not supported by the student's facts (RL algorithm names; a heading promising achievements).
- Two tools missing from LICENSES.md (axe-core, ImageMagick).
- My first CSS replacement script contained a no-op entry and stopped (nothing written); fixed and re-run.

## Changes made

See the table in the response: commits 4a2966e, 13030d1, e97a185, b2a809e, 5af533e, plus test evidence 98cca1d and the checker 1441979.

## Verification sources

- `python3 docs/evidence/scripts/check_i18n.py` → `keys: kk=89 ru=89 en=89; used in HTML/JS: 89` … `RESULT: OK / 1 warning(s)` (saved in run-4-refactoring/check-i18n.txt).
- `docs/evidence/tests/run-4-refactoring/summary-chromium.txt` and `summary-firefox.txt`: 20/21 PASS each, only C17 failing (same as run 3).
- `smoke_check.py` after each refactor commit: `RESULT: all checks passed`.
- `node --check src/assets/js/main.js` → OK; maxlength values 80/120/2000 equal LIMITS.
- Commits listed above, and the commit that adds this file.
