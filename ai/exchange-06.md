---
id: 6
date: 2026-12-06
tool: Claude Code
model: Claude Opus 5.5 (claude-opus-5-5)
stage: review
---
## Prompt summary

Agentic review (T7): start an independent subagent with requirements.csv, AGENTS.md, the repository tree and src/; get numbered suggestions on four axes; verify every important finding; decide accepted / corrected / rejected honestly; implement accepted and corrected items in separate commits that reference the R-ID; re-test; fill 05_ai_review.md; record the exchange; then give upload instructions and a list of manual tasks.

## Exact prompt

```text
Stage: agentic review (T7). Launch a separate subagent (Agent tool) that has not seen the development process. Give it this context: docs/requirements.csv, AGENTS.md, the repository tree and src/. Ask it to review the code on four axes (requirements coverage, security, accessibility, maintainability) and return numbered suggestions with file and line. Then verify every important finding yourself (reproduce it with a command or a test) and propose a decision for each: accepted, corrected (accepted with a different implementation) or rejected, with a reason. I need at least 3 accepted, 1 corrected and 1 rejected, but only if that honestly follows from the real findings. If there is nothing to reject, do not invent anything; tell me.
Implement the accepted and corrected items (separate commits that reference the R-ID) and re-run the tests. Fill docs/05_ai_review.md: "Context given to the agent" (exactly what was passed), the subagent's full response (verbatim), and the R-01… table with Evidence (short commit SHA, file, test_id). Mark that the student confirms the final decisions: TODO(STUDENT) confirm. Write ai/exchange-06.md (Complete response includes both the subagent's response and yours), commit and push.
Then stop and give me short instructions for uploading to InfinityFree (File Manager → htdocs, delete the default placeholder file, upload the CONTENTS of src/ including .htaccess) and a list of everything I must do by hand before the next prompt.
```

## Complete response

### Part 1: subagent response (verbatim)

The prompt given to the subagent is recorded verbatim in [docs/05_ai_review.md](../docs/05_ai_review.md), section "Context given to the agent".

````markdown
# Code review: `src/` (personal site, kk/ru/en)

**Inputs read:** `docs/requirements.csv`, `AGENTS.md`, and every file under `src/` except the image bytes. I modified no files.

**Checks I ran (read-only):**
- `i18n.js` has the same 88 keys in kk, ru and en.
- Every `data-i18n` and `data-i18n-attr` key used in the HTML and JS exists, and no key is unused.
- The English text in the HTML matches the `en` strings exactly, so the two have not drifted apart.
- The colour pairs I calculated pass AA: muted text on the background is 6.6:1, white on the accent colour is 6.7:1, and the focus ring on the background is 5.0:1.

## Suggestions

| # | Axis | Sev. | File:line | Problem | Suggested fix |
|---|---|---|---|---|---|
| S1 | A | high | `index.html:79` | The previous high school is missing, so FR-04 and AC-07 fail. The `TODO(STUDENT)` comment also trips the release check in `AGENTS.md:22` (`grep -rn "TODO(STUDENT)" src/`). | Get the facts from the student. Add a second `article.card` with keys such as `edu.school.name`, `edu.school.meta` in all three languages, then delete the TODO comment. |
| S2 | A | medium | `index.html:121-125`, `i18n.js` `activities.title` / `nav.activities` | FR-06 asks for hobbies, achievements and extracurricular activities, or an explicit "none". The section only has interests plus a TODO comment. | Add `activities.achievements` and `activities.extra` paragraphs, using a translated "None yet" if that is the student's answer. Restore the section and nav title. |
| S3 | B | medium | `index.html:171` | The form has no `action` or `method`. If JS fails or is blocked (NFR-08), or the user submits before the deferred `main.js` runs, the browser sends `GET index.html?name=…&email=…&message=…`. That puts the visitor's data in the server access logs and the address bar, which contradicts `privacy.form` ("stores nothing"). | Give the form the `hidden` attribute and remove it in `initContactForm`, or keep the submit button `disabled` until JS enables it. Add a `<noscript>` line pointing to the direct e-mail link. |
| S4 | B | medium | `i18n.js:65, 156, 247` (`privacy.storage`) | The text says the site "uses no cookies". InfinityFree free hosting normally puts a JavaScript challenge in front of sites, and it sets a `__test` cookie (hosting behaviour, not visible in `src/`). If that is active, the AC-14 statement is false on the live site. It also means no-JS visitors never reach the content. | Check the live site with a clean browser profile and DevTools → Application → Cookies. If the cookie is there, add a translated sentence such as "The hosting provider sets one technical anti-bot cookie (`__test`); this site itself sets none." |
| S5 | B | medium | `.htaccess:19-26` | All security headers, including the CSP that NFR-05 requires, sit inside `<IfModule mod_headers.c>`. If the host lacks the module, they are silently dropped. | After deploying, check with `curl -sI https://<host>/` and record the output as evidence. Optionally add a `<meta http-equiv="Content-Security-Policy">` fallback in both HTML files (`frame-ancestors` does not work in a meta tag; the rest does). |
| S6 | B | low | `.htaccess:23` | `interest-cohort=()` refers to the retired FLoC feature. Chrome logs "Error with Permissions-Policy header: Unrecognized feature" to the console, which the smoke check may treat as a console error. | Remove `interest-cohort=()`. |
| S7 | C | medium | `styles.css:293, 295`; `index.html:175, 180, 185, 188` | The error `<p aria-live="polite">` elements and the `role="status"` line are `display:none` while empty, so they are outside the accessibility tree when text is added. Screen readers announce changes to such live regions unreliably; this mainly affects the "opening your e-mail app…" message. When errors do get announced, they are announced twice: once by the live region and again through `aria-describedby` after focus moves. | Keep `#cf-status` rendered (it already has `margin:0`, so it takes no height when empty) and hide it only with `.status:empty { visibility: hidden }` or no rule at all. Remove `aria-live` from the field errors and rely on focus + `aria-describedby` + `aria-invalid`. |
| S8 | C | low | `index.html:173-185` | All three fields are required, but nothing in the markup or the visible text says so (WCAG 3.3.2). | Add `required` to the inputs (the form is already `novalidate`, so no native popups appear). Add a translated line such as `form.allRequired` ("All fields are required") above the form. |
| S9 | C | low | `styles.css:50, 199, 315` | The sticky header height is hard-coded (`--header-h: 6.5rem` on mobile). At 320 px the three language buttons may wrap onto a third row, so section headings and focused links can end up under the header. | Replace `section { scroll-margin-top }` with `html { scroll-padding-top: … }`, which also covers focus scrolling. Check the real header height at 320 and 375 px, or wrap the language buttons less (e.g. a smaller `gap` or `padding`). |
| S10 | C | low | `index.html:20-21`, `404.html:21-22` | The brand link's accessible name is "Monogram AA, logo of Aliaidar Abilmansur's website Aliaidar Abilmansur": the alt text repeats the visible text next to it. | Shorten `brand.alt` to a short word such as "Logo" / "Логотип" / "Логотип". This keeps AGENTS' rule that every image has translated alt text. |
| S11 | A | low | `index.html:192` | The visible label "E-mail:" is not translated, so AC-01 ("all visible text in Kazakh") fails strictly speaking. "GitHub" and "Telegram" are brand names and are fine. | Wrap the label: `<span data-i18n="contact.email">E-mail</span>:`, and add the key in all three languages. |
| S12 | B | low | `main.js:107-115`, `index.html:184` (`maxlength=2000`) | A 2000-character Cyrillic message becomes a `mailto:` URL of roughly 12,000 characters. Some handlers, such as Windows/Outlook (about 2k characters), cut it off or fail silently. Line breaks are encoded as `%0A`; RFC 6068 recommends `%0D%0A`. | Lower the message limit to about 1000 characters, or warn when `href.length > 2000` and show the address to copy. Use `.replace(/\n/g, '\r\n')` before encoding. |
| S13 | D | low | `main.js:10, 102-105`; `index.html:192`; `i18n.js:60, 151, 242`; `404.html:48` | The address is duplicated in JS and HTML. The `!CONTACT_EMAIL` branch and the `form.status.unavailable` strings are now dead code. The `data-home-link` attribute is never read. | Read the address from the DOM (e.g. `data-contact-email` on the mailto link) or keep the constant and delete the dead branch and keys. Remove `data-home-link`. |
| S14 | D | low | `main.js:41-46` | `LIMITS` repeats the `maxlength` values by hand, and the comment admits they can drift. | Use `minlength` and `maxlength` attributes in the HTML and read `input.minLength` / `input.maxLength` in `check()`. |
| S15 | D | low | `i18n.js` (all three blocks) | Two conflicts with `AGENTS.md:41`. Some keys use camelCase (`intro.ctaProjects`, `notfound.metaTitle`, `form.error.emailRequired`, `form.mail.nameLabel`, …) where the rule says lower case. Some keys are added at the end of each block instead of grouped by section (`photo.alt`, `subjects.*`, `activities.interests.body`, `projects.volunteer.*` … `contact.links` come after `notfound.*`, e.g. en 256-283). | Rename to dotted lower case (`intro.cta.projects`, `notfound.meta.title`, …) and update the HTML and JS. Reorder each block in page order. Alternatively, change AGENTS to allow camelCase segments. |

## Checked and fine
- **Test hooks and page basics:** all `data-testid` buttons are present on both pages with `lang` attributes and correct `aria-pressed` handling, and all 8 `data-section` values are present. Both pages have `meta charset`, viewport, translated `<title>` and translated meta description.
- **Language resolution (FR-02):** the order is right, and the value is checked against the kk/ru/en whitelist, so `?lang=` cannot inject anything.
- **Strings are inserted safely:** only through `textContent` and `setAttribute`, never as HTML.
- **CSP:** it has no `unsafe-inline`, and there are no inline scripts, styles or `style=` attributes that would need it.
- **Links and HTTPS:** every link is HTTPS or relative. The HTTP→HTTPS redirect and HSTS (without `includeSubDomains`) suit a shared subdomain.
- **NeuroDent card:** it contains no repository link or screenshot.
- **Accessibility basics:** skip link, `:focus-visible` outline, landmarks, `prefers-reduced-motion` and dark-mode contrast are all handled.
- **Size:** HTML, CSS and JS together are about 60 KB, under the 100 KB limit in NFR-06.

## Overall assessment
The code is clean and small, and the i18n engine and security baseline are well built: no XSS paths, a strict CSP and complete key parity. The main gaps are missing content rather than bugs. The high-school facts (S1) and the activities content (S2) are still TODOs and block both the requirements and the release check. The most important technical fix is S3: without JS, the contact form leaks the visitor's input to the server. Before claiming AC-14 and NFR-05, check the deployed InfinityFree site for the `__test` cookie and for the security headers actually being sent (S4, S5). The remaining items are small accessibility and maintainability cleanups.
````

### Part 2: main agent response (verbatim)

The agentic review is done. A separate subagent that had not seen the development reviewed `src/` (inputs: `requirements.csv`, `AGENTS.md`, the repository tree, `src/`) and returned 15 suggestions (S1–S15; full text in `docs/05_ai_review.md` and above). I reproduced each important finding myself before deciding.

**Verification and decisions** (R-n = S-n)
- **Accepted (9):**
  - R-01 and R-02 (high school, achievements/activities): still open, waiting for your facts.
  - R-03: no-JS submit leaked the form data into the URL (reproduced: `/?name=…&email=…&message=…`).
  - R-06: the retired `interest-cohort` feature.
  - R-07: empty live regions were `display:none`.
  - R-08: no `required` on the fields.
  - R-10: redundant alt text in the brand link.
  - R-11: untranslated "E-mail:" label.
  - R-14: length limits now read from `minlength`/`maxlength`.
- **Corrected (4):**
  - R-04: the privacy text is now true either way: "this site sets no cookies; the free host may set one technical anti-bot cookie".
  - R-05: no meta-CSP copy; the headers will be verified with `curl -sI` after deployment.
  - R-12: CRLF line breaks yes, but the 2000-character limit stays, with the direct e-mail link as a fallback.
  - R-15: AGENTS.md now documents the real key convention instead of renaming keys right before release.
- **Rejected (2), both based on real evidence, not invented:**
  - R-09: the header at 320 px is 97 px, below the 112 px scroll offset, so the problem does not reproduce.
  - R-13: `data-home-link` is used by `check_site.py` (C11), and the "unavailable" branch is a deliberate guard.

**A defect in my own fix**: the first R-03 commit added `hidden`, but the no-JS check showed the form still visible, because `.form { display: grid }` overrode the attribute. A second commit (`[hidden] { display: none !important; }`) fixed it. Re-check: form hidden, notice and direct e-mail link visible (T-30).

**Re-tests**: Chromium 20/21 and Firefox 20/21 check groups (only C17, the missing school), 0 axe violations, `check_i18n.py` OK. `tests.csv`: 31 tests, 25 PASS, 6 FAIL (all FAILs keep their history and re-tests). Evidence: `docs/evidence/tests/run-5-review/`.

**Actions taken**
1. Built the repository tree and started the subagent with the prompt recorded in `05_ai_review.md`. It changed no files.
2. Installed python-pptx and markdown in the scratch venv for the later report build.
3. Reproduced the findings with Playwright and grep (table "Verification by the main agent" in `05_ai_review.md`).
4. Implemented R-03, R-06, R-07, R-08, R-10, R-11, R-12, R-14, R-04, R-15 in 11 commits (60a79e8, 5816dfc, cb8621f, b2443e8, d804b8b, 34a25b8, d2342a1, 79022ed, be147c7, 7af8d25, bc83032), each checked with `check_i18n.py` and `smoke_check.py`.
5. A shell helper I named `quick` collided with a command in your shell profile (a "Quicklinks" menu), which hung. I stopped it; nothing was committed in that run. I renamed the helper to `tsis_chk.sh`.
6. Full `check_site.py` runs in both browsers, plus the no-JS form check; added T-30 and T-31; regenerated traceability; wrote `05_ai_review.md`. Commit 06768f7. Pushed.
7. Built `~/Downloads/tsis01-src-upload.zip` (contents of `src/`, including `.htaccess`) as a fallback for the upload. It is not in the repository.
8. Wrote this record, `ai/exchange-06.md`, committed it as "docs(ai): record exchange 06 (review)" and pushed.

**Upload to InfinityFree (File Manager)**
1. In the InfinityFree client area, open your hosting account and copy the **exact** domain from the "Domains" list. The address you sent (`abilmansur-tsis.freehosting.dev`) points to a parking IP. Under **SSL certificates**, request a free certificate for that domain and wait until it shows as active.
2. Open **File Manager** → folder **`htdocs`**.
3. Delete the default placeholder file there (usually `index2.html`).
4. Upload the **contents** of `~/tsis01-24B030978/src/`, not the `src` folder itself: `index.html`, `404.html`, `.htaccess`, `robots.txt`, `favicon.svg` and the whole `assets` folder (with `css`, `js`, `img`). `.htaccess` is a hidden file; in the Linux file picker press **Ctrl+H** to see it. Alternatively, upload `~/Downloads/tsis01-src-upload.zip` and use **Extract** in the File Manager if it offers it, then delete the zip.
5. Check that `htdocs/index.html` and `htdocs/assets/css/styles.css` exist (not `htdocs/src/...`). Open `https://YOUR-DOMAIN/` and `https://YOUR-DOMAIN/abc` (it should show the trilingual 404 page).

**Do by hand before the next prompt** (it is 22:55; the deadline is 23:59, so send prompt 07 by about 23:15)
1. Correct domain + active SSL, and upload as above. Send me the exact https:// URL.
2. Previous high school (name, city, year) and achievements/extracurricular activities, or "none". Otherwise R-01/R-02 and AC-07 stay open.
3. TODO(STUDENT): confirm or change the review decisions in `docs/05_ai_review.md`; a one-word "confirm" is enough.
4. Manual test with one other person (checklist in `docs/04_testing.md`): first name or initials, device, what they noticed. Otherwise it is recorded as "Not performed".
5. Checkpoints with the teacher: what happened, or "Did not take place".
6. 2FA on GitHub and InfinityFree: yes or no.
7. vibe_project_url: Claude Code has no project page; I suggest the repository URL. Tell me if you agree.
8. Quick review of the subject descriptions and the kk/ru wording.

## Output used

- Review suggestions S1–S15 (all evaluated; 13 implemented or planned, 2 rejected).
- `src/index.html`, `src/404.html`, `src/.htaccess`, `src/assets/css/styles.css`, `src/assets/js/i18n.js`, `src/assets/js/main.js`, `AGENTS.md`.
- `docs/05_ai_review.md`, `docs/tests.csv` (T-30, T-31), `docs/04_testing.md`, `docs/evidence/tests/run-5-review/`.

## Problems found

- Real defects confirmed: no-JS form data leak (S3), live regions not rendered (S7), missing `required` (S8), redundant alt (S10), untranslated label (S11), retired header feature (S6), long mailto / LF line breaks (S12), duplicated limits (S14), key-naming conflict with AGENTS (S15).
- Not reproduced: S9 (header overlap at 320 px). Partly incorrect: S13 (`data-home-link` is a test hook).
- My first R-03 fix was ineffective (CSS overrode `hidden`); caught by my own no-JS verification and fixed.
- A shell helper name collided with a command in the user's shell profile and hung; stopped, renamed.
- The domain given by the student is not yet serving the site.

## Changes made

Commits 60a79e8, 5816dfc, cb8621f, b2443e8, d804b8b, 34a25b8, d2342a1, 79022ed, be147c7, 7af8d25, bc83032 (fixes and refactor with R-IDs) and 06768f7 (review documentation and test evidence).

## Verification sources

- Reproduction outputs: no-JS submit URL with query data; `display: none` on empty live regions; header 97 px at 320/375 px vs scroll offset 112 px; mailto length 12018; grep results for `interest-cohort`, `required`, `E-mail: <a`, `data-home-link`.
- `docs/evidence/tests/run-5-review/summary-chromium.txt` and `summary-firefox.txt` (20/21 each), `no-js-form.txt` (form visible = False with JS disabled), `check-i18n.txt` (OK).
- `traceability.py`: 31 tests, 25 PASS, 6 FAIL.
- Commits listed above, and the commit that adds this file.
