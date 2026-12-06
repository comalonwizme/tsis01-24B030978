---
id: 4
date: 2026-12-06
tool: Claude Code
model: Claude Opus 5.5 (claude-opus-5-5)
stage: debugging
---
## Prompt summary

Debugging stage: work through every FAIL and warning of check_site.py and the accessibility results, inspect the 375 px screenshots in all languages for overflow, and for each defect find the root cause, fix it in its own commit and re-test. Keep history in tests.csv (fill the fix column, add re-test rows), add a defect table to 04_testing.md, and record the exchange.

## Exact prompt

```text
Stage: debugging. Work through every FAIL and warning from the check_site.py run (and accessibility results, if any). Also inspect the 375 px screenshots in all languages yourself: Kazakh strings are longer, so look for overflow. For each defect: root cause → fix → re-run. In tests.csv, fill the fix column of the original FAIL row and add a re-test row with PASS (do not rewrite history). In 04_testing.md, section "Defects and corrections", add a table: defect | test_id | root cause | fix | commit. If you found no real defects, say so honestly and describe exactly what you checked. One commit per fix (fix: …). Write ai/exchange-04.md and commit it.
```

## Complete response

Debugging is done. Every FAIL from the check run was traced to its root cause and fixed with its own commit or by the content you provided, then re-tested. One FAIL remains, because only you can fix it.

**Results after the fixes (local, `serve.py`)**: Chromium 20/21, Firefox 20/21 check groups. axe-core: 0 violations. Traceability: 14 of 15 ACs pass on their latest test; AC-07 still fails (previous high school).

**Defects**
| Defect | test_id | Root cause | Fix | Commit |
| --- | --- | --- | --- | --- |
| D-01a | T-07 | Previous high school not provided | Programme and faculty added; school still open | 717bf34 (partial), TODO(STUDENT) |
| D-01b | T-08 → T-24 | No subjects at implementation time | 8 subjects in kk/ru/en | 717bf34 |
| D-02 | T-12 → T-25 | `CONTACT_EMAIL` was empty | Your approved e-mail set | 717bf34 |
| D-03 | T-14 → T-26 | Python `http.server` ignores `.htaccess`, so `ErrorDocument` never applied locally | `docs/evidence/scripts/serve.py` returns `404.html` with status 404, mirroring production | 999d53b |
| D-04 | T-18, T-20 → T-27, T-28 | Check-script defect: Chromium's own "Failed to load resource … 404" message for the deliberate missing-path request was kept and reported under the next check | Ignore only that expected message for that request; any other error still fails | e8cd73d |

**What I checked with no defect found**
- 375 px in kk, ru, en: every element's bounding box and `scrollWidth` were scanned. 0 overflowing or clipped elements; the header (97 px) fits the scroll offset (104 px). I also inspected the kk screenshot myself, since Kazakh strings are the longest: long words wrap, cards and tags stay inside the viewport. Recorded as T-29 PASS.
- Accessibility: axe-core reported 0 violations in every run, so there was no accessibility defect to fix.

**History kept**: the original FAIL rows in `tests.csv` keep FAIL with the fix column filled; re-tests are new rows T-24…T-29. Totals: 29 tests, 23 PASS, 6 FAIL. `traceability.py` now shows the full history plus the current status from the latest test.

**Actions taken**
1. Ran an element-by-element overflow scan at 375 px in kk/ru/en (0 issues) and viewed the kk screenshot.
2. Wrote `docs/evidence/scripts/serve.py`. My first restart failed: `pkill -f "http.server -d src 8000"` also matched its own shell and killed it, and the new server did not start. I started `serve.py` separately. curl: `/` 200, `/404.html` 200, `/missing-page` 404 with the language buttons, CSS 200. Commit 999d53b.
3. Changed `check_site.py` to filter only the expected 404 message on the missing-path request. Commit e8cd73d.
4. Re-ran `check_site.py` in Chromium and Firefox into `docs/evidence/tests/run-3-debugging/`: 20/21 each, only C17 failing.
5. Filled the fix column for T-07, T-08, T-12, T-14, T-18, T-20; added re-test rows T-24…T-29; made the traceability status use the latest test; regenerated the table; wrote the "Defects and corrections" table and the run history in `04_testing.md`. Commits 7fb9fb8 (test) and 11cc695 (docs). Pushed.
6. Wrote this record, `ai/exchange-04.md`, committed it as "docs(ai): record exchange 04 (debugging)" and pushed.

**TODO(STUDENT)**
1. Previous high school (name, city, year): the last FAIL (AC-07).
2. Achievements and extracurricular activities, or "none".
3. Exact InfinityFree domain + SSL; `~/.netrc` for the upload.
4. Manual test with another person; checkpoints; 2FA; vibe_project_url; review of my assumptions and translations.

Next step: prompt 05 (refactoring).

## Output used

- `docs/evidence/scripts/serve.py` (new), `docs/evidence/scripts/check_site.py` (D-04 fix), `docs/evidence/scripts/traceability.py` (latest-result status).
- `docs/evidence/tests/run-3-debugging/` (results, summaries, screenshots for Chromium and Firefox).
- `docs/tests.csv` (fix column, T-24…T-29), `docs/04_testing.md` (run history, defect table, run command).

## Problems found

- D-03: the local test environment did not apply the production 404 rule.
- D-04: the check script reported an expected browser message as an error.
- D-01a: the previous high school is still missing (content, needs the student).
- During the fix, a `pkill -f` pattern matched its own shell command, so the replacement server did not start on the first attempt.
- The traceability status treated any historical FAIL as the current status; changed to the latest test so re-tests are reflected without deleting history.

## Changes made

- Added `serve.py`; the documented local run command now uses it.
- `check_site.py` ignores only the expected 404 message on the deliberate missing-path request.
- `tests.csv`: fix column filled for 6 FAIL rows, 6 re-test rows added; `04_testing.md` updated.
- No changes to `src/` were needed in this stage (no layout or accessibility defect found).

## Verification sources

- curl against `serve.py`: `/` 200, `/404.html` 200, `/missing-page` 404 with `data-testid="lang-kk"`, `/assets/css/styles.css` 200.
- `docs/evidence/tests/run-3-debugging/summary-chromium.txt` and `summary-firefox.txt`: 20/21 PASS each; C09 detail "unexpected errors=[] (expected 404 messages ignored=1)"; C10 "status=404 site 404 page with language buttons=True".
- Overflow scan output: `kk/ru/en overflowing: []`, header height 97.
- `traceability.py`: 29 tests, 23 PASS, 6 FAIL; only AC-07 currently FAIL.
- Commits: 999d53b, e8cd73d, 7fb9fb8, 11cc695, and the commit that adds this file.
