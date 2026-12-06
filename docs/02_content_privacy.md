# Content, privacy and ethics

All facts on the site come from one source: the personal data list the student wrote in the planning prompt (see [ai/exchange-01.md](../ai/exchange-01.md)). Nothing else about the student is used. Missing facts are marked `TODO(STUDENT)` and are filled in by the student, not generated.

## Content inventory (kk, ru, en)

Status values: **planned**: the i18n key will exist in all three languages; **blocked**: waiting for a fact from the student (`TODO(STUDENT)`).
All text strings live in `src/assets/js/i18n.js` under the same key in `kk`, `ru` and `en`.

| Item | kk | ru | en | Source | Owner |
| --- | --- | --- | --- | --- | --- |
| Page title and meta description (index, 404) | planned | planned | planned | Written for the site, reviewed by the student | Aliaidar Abilmansur |
| Navigation labels, language buttons, skip link | planned | planned | planned | Written for the site | Aliaidar Abilmansur |
| Intro: name, "3rd-year software engineering student at KBTU", short summary | planned | planned | planned | Student fact list | Aliaidar Abilmansur |
| Education: KBTU, Almaty, 2024–2028 | planned | planned | planned | Student fact list | Aliaidar Abilmansur |
| Education: official programme name (ВТиПО) | blocked | blocked | blocked | TODO(STUDENT): official name in kk/ru/en | Aliaidar Abilmansur |
| Education: previous high school (name, city, year) | blocked | blocked | blocked | TODO(STUDENT) | Aliaidar Abilmansur |
| Completed subjects (5–8, one line each) | blocked | blocked | blocked | TODO(STUDENT) | Aliaidar Abilmansur |
| Technical skills: C++, Go, Python, TypeScript, Docker, automated tests, CI/CD | planned | planned | planned | Student fact list | Aliaidar Abilmansur |
| Project: NeuroDent (sole developer; modules from registration to CRM; Docker, tests, CI/CD) | planned | planned | planned | Student fact list; no code, links, client data or screenshots | Aliaidar Abilmansur (text); the product itself is a commercial secret and is not shown |
| Other public projects with links | blocked | blocked | blocked | TODO(STUDENT) or "none" | Aliaidar Abilmansur |
| Achievements | blocked | blocked | blocked | TODO(STUDENT); "none" if none | Aliaidar Abilmansur |
| Extracurricular activities | blocked | blocked | blocked | TODO(STUDENT) | Aliaidar Abilmansur |
| Hobbies and interests | blocked | blocked | blocked | TODO(STUDENT) | Aliaidar Abilmansur |
| Languages spoken: Kazakh, Russian, English (B2) | planned | planned | planned | Student fact list (to be confirmed) | Aliaidar Abilmansur |
| Future plans: software engineer role (backend / full-stack / ML) | planned | planned | planned | Student fact list; details TODO(STUDENT) | Aliaidar Abilmansur |
| Contact form labels, placeholders, button, validation messages | planned | planned | planned | Written for the site | Aliaidar Abilmansur |
| Public contacts (e-mail, GitHub, LinkedIn, Telegram) | blocked | blocked | blocked | TODO(STUDENT): only contacts the student agrees to publish | Aliaidar Abilmansur |
| Privacy statement | planned | planned | planned | Written for the site from this document | Aliaidar Abilmansur |
| 404 page text | planned | planned | planned | Written for the site | Aliaidar Abilmansur |
| Icons (language, links, contact) | n/a | n/a | n/a | Own inline SVG drawn for this site | Aliaidar Abilmansur |
| Favicon | n/a | n/a | n/a | Own SVG (initials) | Aliaidar Abilmansur |
| Photo of the student | blocked | blocked | blocked | TODO(STUDENT): "none" or own photo; alt text in kk/ru/en if used | Aliaidar Abilmansur |
| Fonts | n/a | n/a | n/a | System font stack of the visitor's device; no font files shipped | Device vendors (not redistributed) |

## Public / private / omitted

- **Public**: shown on the website.
- **Private**: known to the course (submission form, teacher) but not shown on the website or in the repository.
- **Omitted**: not collected, not published anywhere in this project.

| Personal detail | Classification | Reason |
| --- | --- | --- |
| Full name (Aliaidar Abilmansur) | Public | Needed for a personal site |
| Student ID (24B030978) | Public in the repository name and `submission.json`; not shown on the website | Required by the course for the repository; not useful to visitors |
| Course group | Private (submission form and `submission.json` only) | Required by the course; not useful to visitors |
| University, faculty / programme, year of study | Public | Core content |
| Previous high school (name, city, graduation year) | Public | Required content |
| Completed subjects (names and descriptions) | Public | Required content |
| Grades, GPA, transcripts | Omitted | Course rule; private academic data |
| Skills and languages | Public | Core content |
| NeuroDent: role and technology stack | Public | Evidence of skills |
| NeuroDent: source code, repository, architecture details, client names or data, product screenshots | Omitted | Commercial secret and third-party data |
| Professional e-mail, GitHub, LinkedIn, Telegram username | Public only if the student lists it (TODO(STUDENT)) | Contact method |
| Personal e-mail used for git commits | Omitted (commits use the GitHub no-reply address) | Avoids publishing an address the student did not approve |
| Phone number | Omitted | Course rule |
| Home address | Omitted | Course rule |
| Date of birth, age | Omitted | Not needed; identity-theft risk |
| ID documents, certificates scans | Omitted | Course rule |
| Photo of the student | TODO(STUDENT): public only if the student provides their own photo | Optional |
| Family, teammates, clients (any other person) | Omitted | No other people are named on the site |
| Hosting and GitHub credentials | Omitted (never stored in the repository) | Security |

## Permissions

No other person is named, quoted or pictured on the website, so no third-party permission is needed.
NeuroDent is described only at the level of the student's own role and the technologies used; no client, employer or partner is named.
If a photo or name of another person is ever added: TODO(STUDENT): obtain and record that person's written permission here before publishing.

## Risk assessment: oversharing, copyright, false claims, bias, account security

| Risk | What could go wrong | Mitigation |
| --- | --- | --- |
| Oversharing | Phone, address, grades, documents or private photos end up on the site or in git history | Classification table above; review of `src/` and the full diff before each commit; a scan for phone-number and e-mail patterns before tagging v1.0 |
| Oversharing (confidential work) | NeuroDent code, client names, screenshots or internal architecture leak | Project card limited to role and stack; no links or images of the product |
| Copyright | Copied text, images, icons, fonts or layout from other sites | Own wording; own inline SVG icons; system fonts only; reference sites (karpathy.ai, mihaileric.com) used for inspiration only; every reused item listed in [LICENSES.md](../LICENSES.md) |
| False claims | The AI assistant invents achievements, grades, certificates, test results, checkpoints or AI exchanges | Only the student's fact list is used; gaps are `TODO(STUDENT)`; "none", "Not performed" or "Did not take place" is written where something did not happen; the student reviews every string |
| Bias in generated text | Exaggerated self-promotion, gendered or culturally biased phrasing, uneven quality between languages (e.g. English polished, Kazakh weaker) | Plain, factual tone; same structure and meaning in all three languages; the student reviews kk and ru as a native speaker |
| Account security | GitHub or InfinityFree account takeover, leaked FTP password | 2FA on GitHub and InfinityFree (TODO(STUDENT): confirm it is enabled); FTP credentials only in the hosting panel or a local password manager, never in the repository; `.gitignore` covers `.env` and logs |
| Secrets in the public repository | Tokens or credentials committed and kept in history | No secrets are needed by the site; secret scan of the full history before v1.0 |
| Visitor privacy | The site tracks visitors | No cookies, analytics or third-party requests; `localStorage` holds only the language code |

## Contact method

A backend-free contact form: the visitor enters name, e-mail and message; the page validates the input in the current language and then opens the visitor's own mail client with a pre-filled `mailto:` message to the student's public e-mail. The site sends and stores nothing. This exposes only the one e-mail address the student chooses to publish.

If the student does not provide a public e-mail, the form is replaced by professional links (GitHub, LinkedIn, Telegram username: whichever the student approves).

TODO(STUDENT): list the public contacts you agree to publish.
