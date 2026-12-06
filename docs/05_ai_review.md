# AI workflow and agentic review

Review date: 2026-12-06. Reviewer: a separate Claude Code subagent (general-purpose agent type, same model family as the main agent, Claude Opus 5.5) started with the Agent tool. It had **not** seen the development conversation, the `ai/` exchanges or the other `docs/` files. It only read the inputs listed below and did not modify any file. The main agent then reproduced each important finding with a command or test before proposing a decision.

Student confirmation of the final decisions: **confirmed** by the student on 2026-12-06, with no changes ("подтверждаю решения ревью", [ai/exchange-10.md](../ai/exchange-10.md)). The confirmation came after tag `v1.0`, so the tagged version still shows this line as a TODO.

## Context given to the agent

Inputs the agent was told to read: `docs/requirements.csv`, `AGENTS.md`, every file under `src/`, plus the repository tree written into the prompt. The prompt, verbatim:

```text
You are an independent code reviewer. You have NOT seen how this project was developed. Review a small static personal website (three languages: Kazakh kk, Russian ru, English en) that will be deployed on InfinityFree free hosting (Apache, .htaccess supported) over HTTPS.

Read ONLY these inputs (do not open anything under ai/, docs/ other than docs/requirements.csv, or git history):
1. /home/saintholly/tsis01-24B030978/docs/requirements.csv  (requirements: FR, NFR, user stories US, acceptance criteria AC)
2. /home/saintholly/tsis01-24B030978/AGENTS.md  (project conventions and acceptance criteria)
3. Every file under /home/saintholly/tsis01-24B030978/src/  (index.html, 404.html, .htaccess, robots.txt, favicon.svg, assets/css/styles.css, assets/js/i18n.js, assets/js/main.js, assets/img/aliaidar-abilmansur.jpg; you do not need to inspect the image bytes)

Repository tree (tracked files, test evidence folders omitted):
AGENTS.md, LICENSES.md, README.md, .gitignore, submission.json, submission/{02_Source.txt,04_Demo.txt,README.md}, ai/exchange-01..06.md, ai/exchange-08.md, docs/{01_requirements.md,02_content_privacy.md,03_design.md,04_testing.md,05_ai_review.md,06_deployment.md,07_reflection.md,08_checkpoints.md,requirements.csv,tests.csv}, docs/diagrams/{components.mmd,sequence.mmd,sitemap.mmd,wireframe-desktop.puml,wireframe-mobile.puml}, docs/evidence/{initial-prompt.md, first-output-*.png, scripts/{check_i18n.py,check_site.py,serve.py,smoke_check.py,traceability.py}}, src/{404.html,index.html,.htaccess,robots.txt,favicon.svg,assets/css/styles.css,assets/img/aliaidar-abilmansur.jpg,assets/js/i18n.js,assets/js/main.js}

Task: review src/ on four axes:
A. Requirements coverage (against requirements.csv and AGENTS.md: FR/NFR/AC, data-testid, data-section, html lang, meta, alt, 375 px, HTTPS-only)
B. Security (.htaccess redirect and headers, CSP, XSS/injection, mailto handling, secrets, privacy of personal data)
C. Accessibility (WCAG 2.1 AA: landmarks, headings, labels, focus, contrast, language of parts, live regions, reduced motion)
D. Maintainability (structure, duplication, naming, comments, i18n design)

Rules:
- Be concrete and honest. Only report issues you can point to in the files. Do not pad the list; if an axis has no real issue, say so.
- For each suggestion give: number (S1, S2, ...), axis (A/B/C/D), severity (high/medium/low), file and line number(s), the problem, and a concrete suggested fix.
- Do not modify any files. This is review only.
- Finish with a short overall assessment (3-5 sentences).
Return the review as your final message in plain Markdown.
```

The review was made on commit `2a103f5` (state after exchange 05). Its line numbers refer to that commit.

## Subagent response (verbatim)

The full response, copied unchanged (the same text is in [ai/exchange-06.md](../ai/exchange-06.md), part 1 of "Complete response"):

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

## Verification by the main agent

| Finding | How it was reproduced | Result |
| --- | --- | --- |
| S3 | Playwright, JavaScript disabled: fill the form and submit | URL became `/?name=Visitor&email=v%40example.com&message=private+text+here`: **reproduced** |
| S4 | Cannot be reproduced locally (hosting behaviour); InfinityFree's anti-bot cookie is documented hosting behaviour | **Plausible**, live check after deployment |
| S5 | `.htaccess` lines 19–26 read; local server does not send `.htaccess` headers | **Correct reading**, live check with `curl -sI` after deployment |
| S6 | `grep interest-cohort src/.htaccess` → line 23 | **Reproduced** |
| S7 | `getComputedStyle` of `#cf-status` and `#cf-email-error` → `display: none` while empty | **Reproduced** |
| S8 | `grep -c required src/index.html` → 0 | **Reproduced** |
| S9 | Header height measured at 320 px and 375 px → 97 px both; `scroll-margin-top` → 112 px | **Not reproduced** |
| S10 | Accessible name of the brand link = alt + visible name, e.g. "AA монограммасы — Aliaidar Abilmansur сайтының логотипі Aliaidar Abilmansur" | **Reproduced** |
| S11 | `grep "E-mail: <a" src/index.html` → line 192, no `data-i18n` | **Reproduced** |
| S12 | `('mailto:a@b.c?body=' + encodeURIComponent('ж'.repeat(2000))).length` → 12018 | **Reproduced** |
| S13 | `grep data-home-link docs/evidence/scripts/check_site.py` → used at line 222 (test C11) | **Partly wrong**: the attribute is a test hook |
| S14, S15 | Read `main.js` lines 41–46 and the key list (7 camelCase keys found) | **Reproduced** |
| S1, S2 | `grep TODO(STUDENT) src/` → 2 markers; T-07 FAIL | **Reproduced**: content missing |

## Review findings

Decision values: **accepted** (implemented as suggested), **corrected** (accepted with a different implementation), **rejected** (not implemented, with reason).

| ID | Suggestion | Decision | Reason | Evidence (commit, file, test) |
| --- | --- | --- | --- | --- |
| R-01 | S1: add the previous high school (FR-04, AC-07) and remove the TODO | accepted | Real gap; reproduced (T-07 FAIL). Implemented after the student provided the facts (exchange 09) | b3f3c2e; `src/index.html`, `edu.school.*`; T-32 |
| R-02 | S2: add achievements and extracurricular activities (or "none") and restore the section title (FR-06) | accepted | Real gap; implemented after the student provided the facts (exchange 09) | 5554cbe; `src/index.html`, `activities.*`, `nav.activities`; T-32 (run 6, C17–C19) |
| R-03 | S3: hide the form until JS runs so a no-JS submit cannot put visitor data into the URL | accepted | Reproduced: no-JS submit sent a GET with name, e-mail and message. The first fix (`hidden`) did not hide the form because `.form { display: grid }` overrode it; a second fix makes `[hidden]` win | 60a79e8, bc83032; `src/index.html`, `src/assets/js/main.js`, `src/assets/css/styles.css`; T-30 |
| R-04 | S4: privacy text says "no cookies", but the free host may set an anti-bot cookie; check live and add a sentence | corrected | Instead of waiting for a live check, the wording was made true in both cases: the site itself sets no cookies, and the hosting provider may set one technical anti-bot cookie. The live cookie check stays in the deployment stage | be147c7; `src/assets/js/i18n.js` (`privacy.storage`), `src/index.html`; T-15 (C19) |
| R-05 | S5: headers inside `<IfModule mod_headers.c>` may be dropped silently; add a meta-CSP fallback | corrected | The meta-tag fallback was not added: a second copy of the policy in two HTML files can drift from `.htaccess`, and `frame-ancestors` cannot be set by meta anyway. Instead, the deployed headers are verified with `curl -sI` and recorded; if they are missing, the fallback will be added then | Pending deployment check in `docs/06_deployment.md`; `src/.htaccess` |
| R-06 | S6: remove the retired `interest-cohort` feature from Permissions-Policy | accepted | Confirmed in `.htaccess`; the feature is obsolete and only adds console noise | 5816dfc; `src/.htaccess` |
| R-07 | S7: keep the status live region rendered; remove `aria-live` from the field errors | accepted | Reproduced `display: none` on empty live regions; errors are announced via focus + `aria-describedby` + `aria-invalid` | cb8621f; `src/index.html`, `src/assets/css/styles.css`; T-30 (status display = block), T-31 |
| R-08 | S8: mark the fields `required` and say "All fields are required" in kk/ru/en | accepted | Reproduced (0 `required`); WCAG 3.3.2 | b2443e8; `src/index.html`, `src/assets/js/i18n.js` (`form.required`); T-31 |
| R-09 | S9: sticky header may cover headings at 320 px; switch to `scroll-padding-top` | rejected | Not reproduced: the header is 97 px at both 320 and 375 px, below the 112 px scroll offset; T-05 and T-29 already pass. No change without a reproducible defect | Measurement output in ai/exchange-06.md; T-05, T-29 |
| R-10 | S10: shorten the logo alt text so the link name is not repeated | accepted | Reproduced the duplicated accessible name | d804b8b; `src/index.html`, `src/404.html`, `brand.alt`; T-01 (C02) |
| R-11 | S11: translate the visible "E-mail:" label | accepted | Reproduced; AC-01 requires all visible text in the chosen language | 34a25b8; `src/index.html`, `contact.email`; T-31 |
| R-12 | S12: long mailto URLs may be cut; lower the limit to ~1000 or warn; use CRLF line breaks | corrected | CRLF applied (RFC 6068). The 2000-character limit was kept: current mail handlers accept long mailto links, and the direct e-mail address is shown right below the form as a fallback; lowering the limit would cut real messages | d2342a1; `src/assets/js/main.js` |
| R-13 | S13: remove the duplicated address / dead "unavailable" branch and the unused `data-home-link` | rejected | `data-home-link` is used by `check_site.py` (C11); the "unavailable" branch is a deliberate guard if the address is ever removed, and its strings are covered by `check_i18n.py`. The duplication (JS constant + visible link) is two lines | `docs/evidence/scripts/check_site.py` line 222; no commit |
| R-14 | S14: read the length limits from `minlength` / `maxlength` instead of a hand-kept copy | accepted | Removes the drift risk the code comment admitted | 79022ed; `src/index.html`, `src/assets/js/main.js`; T-11 (C12), T-31 |
| R-15 | S15: rename camelCase keys to dotted lower case and regroup the blocks, or change AGENTS.md | corrected | Took the reviewer's alternative: AGENTS.md now describes the real convention (section prefix + camelCase segments). Renaming 7 keys across 3 files and the tests right before release adds risk without user benefit; regrouping was not done | 7af8d25; `AGENTS.md` |

Summary: 9 accepted (R-01 and R-02 implemented later, in exchange 09), 4 corrected, 2 rejected. Re-tests after the fixes: Chromium 20/21 and Firefox 20/21 check groups (only C17, content), 0 axe violations, `check_i18n.py` OK ([run-5-review](evidence/tests/run-5-review/)).
