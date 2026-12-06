# Initial prompt (T4: first version of the website)

- Date: 2026-12-06
- Tool: Claude Code (Anthropic)
- Model: Claude Opus 5.5 (claude-opus-5-5)
- Context available to the agent: the repository after exchange 01 (docs/01_requirements.md, docs/requirements.csv, docs/02_content_privacy.md, docs/03_design.md, AGENTS.md, README.md) and the planning prompt with the personal data block (ai/exchange-01.md).
- First usable output: [first-output/](first-output/) (copy of `src/` at commit bd80f83) and the screenshots `first-output-<lang>-<desktop|mobile>.png` in this folder.

The prompt, verbatim:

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
