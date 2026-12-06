# Requirements baseline

Project: personal website of Aliaidar Abilmansur (student ID 24B030978), KBTU, in Kazakh, Russian and English.
Machine-readable requirements, user stories and acceptance criteria are in [requirements.csv](requirements.csv); this file explains them.

## Target audience

| Audience | What they need from the site |
| --- | --- |
| Recruiters and hiring engineers (backend / full-stack / ML roles) | A quick picture of skills, the NeuroDent project and how to get in touch |
| KBTU teachers and the course supervisor | Education, completed subjects, and evidence that the site meets the TSIS #01 rules |
| Fellow students and the local tech community | Projects, interests and professional links |
| Kazakh-, Russian- and English-speaking visitors | The same complete content in their own language |

## User goals

1. Read the whole site in Kazakh, Russian or English and switch language from any main page in one click.
2. Learn who the student is: education (KBTU, programme, previous high school), completed subjects, activities and plans.
3. See evidence of skills (NeuroDent and public projects) without any confidential client or code data.
4. Contact the student through a professional channel without seeing a phone number or home address.
5. Use the site comfortably on a phone (375 px) and on a desktop, with a keyboard or a screen reader.
6. Understand what personal data the site collects (only the language preference, kept in the visitor's browser).

## Scope

In scope:

- One main page, `index.html`, holding all content blocks (`data-section`: intro, education, subjects, activities, projects, plans, contact, privacy), plus a trilingual `404.html`.
- Client-side language switching (kk / ru / en) driven by `src/assets/js/i18n.js`, with the choice remembered in `localStorage`.
- A backend-free contact form: validation messages in three languages, then a `mailto:` link to the public e-mail. If no public e-mail is provided, professional links replace the form.
- Responsive, accessible layout (mobile first, WCAG 2.1 AA contrast, keyboard navigation, reduced-motion support).
- Deployment to InfinityFree on a free subdomain over HTTPS, with `.htaccess` for the HTTPS redirect, the 404 page and security headers.
- The engineering evidence package: requirements, design, tests, AI exchanges, review, deployment and reflection.

## Constraints

| Constraint | Consequence |
| --- | --- |
| InfinityFree free tier: static files and PHP only, no usable outgoing mail | No server-side contact form; the form builds a `mailto:` link |
| No purchases: no paid hosting, domain or AI subscription | Free InfinityFree subdomain, Claude Code on the student's existing plan |
| Deadline 2026-12-06 23:59 (UTC+5), about one hour of working time left at planning | Small static scope, no framework, no build step; two short iterations |
| No backend and no database | Nothing about visitors is stored on a server; no authentication (`has_auth: false`) |
| Public GitHub repository | No secrets, credentials, phone number, address, grades or documents in files or history |
| HTTPS only | Every URL and asset uses `https://`; `.htaccess` redirects HTTP to HTTPS |
| Automated browser checks | Fixed markers: `data-testid="lang-kk|lang-ru|lang-en"`, `data-section` names, `<html lang>` updates |
| Individual, original work | Own design and wording; reference sites are inspiration only |

## Risks

| ID | Risk | Likelihood | Impact | Mitigation |
| --- | --- | --- | --- | --- |
| RK-01 | Personal facts (group, programme name, high school, subjects, contacts) are not supplied before the deadline | High | High | Every missing fact is a `TODO(STUDENT)` marker; nothing is invented; the release is blocked until markers in `src/` are resolved |
| RK-02 | AI-generated text contains invented achievements or inaccurate claims | Medium | High | Content comes only from the student's fact list; the student reviews every string; "none" is written where nothing exists |
| RK-03 | Kazakh or Russian translation is wrong or unnatural | Medium | Medium | The student, a native speaker, reviews all kk/ru strings before release |
| RK-04 | Confidential NeuroDent details (code, clients, screenshots) leak | Low | High | Project card describes only role and technology stack; no links, code or images of the product |
| RK-05 | Secrets or hosting credentials get committed | Low | High | `.gitignore` for `.env` and logs; FTP credentials never stored in the repo; a secret scan before tagging v1.0 |
| RK-06 | New InfinityFree subdomain or its free SSL certificate is not ready in time | Medium | High | Create the account and subdomain first; request SSL immediately; test locally while waiting |
| RK-07 | `.htaccess` directives cause a server error on InfinityFree | Medium | Medium | Keep directives minimal and standard; test right after upload; remove a failing directive and record the fix |
| RK-08 | Horizontal scrolling or broken layout on small screens | Low | Medium | Mobile-first CSS, wrapping language buttons, test at 375 px |
| RK-09 | Manual testing with another person cannot be organised in time | Medium | Medium | Recorded honestly as "Not performed" if it does not happen; no invented sessions |

## Exclusions

- No authentication, admin panel or private area.
- No server-side code, database, analytics, cookies or third-party trackers.
- No blog, CMS, comments or file downloads (no CV/PDF with personal data).
- No NeuroDent source code, repository links, client data or product screenshots.
- No phone number, home address, date of birth, grades or ID documents.
- No paid domain, paid hosting or paid web fonts.
- No languages other than Kazakh, Russian and English.

## Backlog and iterations

Iteration 1 (core): structure, content and language switching, runnable locally.
Iteration 2 (quality and launch): contact form, 404 page, security headers, accessibility polish, tests, deployment.

| ID | Item | Requirements | Priority | Iteration |
| --- | --- | --- | --- | --- |
| BL-01 | Page skeleton with all `data-section` blocks, landmarks and section navigation | FR-03, FR-11, NFR-07 | high | 1 |
| BL-02 | i18n engine: kk/ru/en strings, language buttons, `<html lang>`, title and meta description | FR-01, US-01 | high | 1 |
| BL-03 | Language preference: `?lang=` → `localStorage` → `navigator.language` → `en` | FR-02, US-02 | high | 1 |
| BL-04 | Education and subjects content from the student's facts | FR-04, FR-05, US-04 | high | 1 |
| BL-05 | Projects section (NeuroDent without confidential data, safe public links) | FR-07, US-05 | high | 1 |
| BL-06 | Activities, plans and privacy statement content | FR-06, FR-08, FR-10, US-08 | medium | 1 |
| BL-07 | Mobile-first responsive CSS, no horizontal scroll at 375 px | NFR-01, US-03 | high | 1 |
| BL-08 | Privacy by design: only the language preference in `localStorage`, no third-party requests | NFR-04, NFR-06 | high | 1 |
| BL-09 | Contact form with trilingual validation and `mailto:` (or links-only fallback) | FR-09, US-06 | high | 2 |
| BL-10 | Trilingual 404 page with language buttons | FR-12, US-07 | medium | 2 |
| BL-11 | Accessibility pass: skip link, focus styles, contrast, `aria-pressed`, reduced motion | NFR-03, NFR-02, US-09 | high | 2 |
| BL-12 | `.htaccess`: HTTPS redirect, `ErrorDocument 404`, security headers and CSP | NFR-05 | high | 2 |
| BL-13 | Automated checks (links, insecure-URL scan, i18n key parity) and test table | NFR-07, NFR-08 | medium | 2 |
| BL-14 | Deployment to InfinityFree over HTTPS, hosted checks, tag v1.0 | NFR-05, NFR-08 | high | 2 |

## Changes after supervision checkpoints

TODO(STUDENT): record what changed after each teacher supervision checkpoint that actually took place (see [08_checkpoints.md](08_checkpoints.md)). If a checkpoint did not take place, write "Did not take place".
