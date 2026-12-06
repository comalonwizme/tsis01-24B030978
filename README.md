# TSIS #01 personal website

A personal website in Kazakh, Russian and English, built through a documented AI-assisted (vibe-coding) workflow, with the full engineering evidence package for TSIS #01 (Software Engineering, KBTU).

## Student

| Field | Value |
| --- | --- |
| Name | Aliaidar Abilmansur |
| Student ID | 24B030978 |
| University | Kazakh-British Technical University (KBTU), Almaty |
| Programme | Computer Systems and Software (ВТиПО), Information Technologies; 3rd-year bachelor's student (2024–2028) |
| Vibe-coding platform | Claude Code (Anthropic), model Claude Opus 5.5 (`claude-opus-5-5`) |

## Links

| What | URL |
| --- | --- |
| Repository | https://github.com/comalonwizme/tsis01-24B030978 |
| Live site (HTTPS) | TODO(STUDENT): confirm the subdomain; `abilmansur-tsis.freehosting.dev` did not answer over HTTPS on 2026-12-06 |
| Release | tag `v1.0` (created at launch) |

## Scope

- One main page (`src/index.html`) with the sections intro, education, subjects, activities, projects, plans, contact and privacy, plus a trilingual `src/404.html`.
- Language switching kk / ru / en on every page; the choice is remembered in `localStorage`.
- Backend-free contact form (`mailto:`) with validation messages in three languages.
- Responsive (mobile first), accessible (WCAG 2.1 AA target), HTTPS only, no tracking, no authentication.
- Out of scope: server code, database, CMS, login, analytics, paid hosting or domains. Details: [docs/01_requirements.md](docs/01_requirements.md).

## How to run

No build step and no dependencies. From the repository root:

```bash
python3 -m http.server -d src 8000
```

Then open `localhost:8000` in a browser (local development server only; the deployed site is HTTPS). Add `?lang=kk`, `?lang=ru` or `?lang=en` to force a language.

Deploy: upload the contents of `src/` (including `.htaccess`) to the InfinityFree `htdocs` folder; see [docs/06_deployment.md](docs/06_deployment.md).

## Repository map

| Path | Contents |
| --- | --- |
| `src/` | Website files exactly as uploaded to `htdocs` |
| `docs/01_requirements.md`, `docs/requirements.csv` | Audience, scope, risks, backlog; FR / NFR / US / AC with IDs |
| `docs/02_content_privacy.md` | Content inventory, public / private / omitted, ethics and security risks |
| `docs/03_design.md`, `docs/diagrams/` | Architecture, decisions; Mermaid and PlantUML sources (sitemap, sequence, components, wireframes) |
| `docs/04_testing.md`, `docs/tests.csv` | Test plan, traceability AC → test → result |
| `docs/05_ai_review.md` | Agentic code review and decisions |
| `docs/06_deployment.md` | Hosting, URL, release, hosted checks |
| `docs/07_reflection.md` | Reflection (400–600 words) |
| `docs/08_checkpoints.md` | Teacher supervision checkpoints |
| `docs/evidence/` | Screenshots, initial prompt, first output; helper scripts in `docs/evidence/scripts/` |
| `ai/exchange-NN.md` | Verbatim AI exchanges (planning, implementation, testing, debugging, refactoring, review, deployment) |
| `submission/` | 01_Report.pdf, 02_Source.txt, 03_AI_Evidence.pdf, 04_Demo.txt, 05_presentation.pptx |
| `submission.json` | Machine-readable submission metadata |
| `AGENTS.md` | Instructions for AI coding agents working in this repository |
| `LICENSES.md` | Source, owner and license of every item used |


> This repository is public. Never commit passwords, tokens, test logins or private data.
> Every hosting platform and public URL used in this project must work over HTTPS.

> In submission.json, `group` must be exactly one of: `Tue, 13 - 16`, `Tue, 16 - 19`, `Thu, 14 - 17`.
