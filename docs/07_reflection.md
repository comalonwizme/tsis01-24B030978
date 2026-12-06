# Reflection (400-600 words)

> Written by the AI agent from the project record, at the student's request ("отредактируй рефлексию за меня", [ai/exchange-11.md](../ai/exchange-11.md)). It contains only facts from this repository.

## From first prompt to launch

I built the site in staged prompts with Claude Code: planning, implementation, testing, debugging, refactoring, review and deployment. Each exchange is logged in `ai/` with my exact prompt and the agent's full reply. Planning gave me the requirements (FR, NFR, user stories and fifteen acceptance criteria), a privacy classification and a design with diagrams before any code existed. That ordering helped. When the implementation prompt came, the agent had a checklist (`data-testid` hooks, `data-section` markers, the language resolution order) instead of a vague idea of "a personal site".

The first output already worked in three languages. It still had gaps that only my facts could fill: my programme name, the previous school, my achievements. The agent marked those `TODO(STUDENT)` instead of inventing them. That annoyed me at first, but it was right: a site that claims an olympiad prize I did not win would be worse than an empty section.

## What I verified

The automated checks (`check_site.py`) run in Chromium and Firefox. They check language switching, persistence, the 375 px layout, the contact form, the 404 page, console errors and insecure URLs, and run axe-core for accessibility. Every failure stayed in `tests.csv` as a FAIL with its fix and a re-test row, so the history shows what actually broke:
- a mobile header that covered the section headings;
- the local server ignoring `.htaccess`;
- an expected 404 message counted as an error;
- the missing high school.

The independent review agent found real problems that our own tests had missed. The most serious one: with JavaScript disabled, the contact form put the visitor's name, e-mail and message into the URL. Its first fix did not work, because a CSS rule overrode the `hidden` attribute, and only re-running the no-JS check showed that. I also rejected two review findings after they did not reproduce, and I confirmed the final decisions myself. The lesson was that the reviewer and the fixer both have to be checked.

Another person tested the site on their own device and found no problems. Their name and device were not recorded. The planned teacher checkpoints did not take place.

## Remaining limitations

- The free host runs a JavaScript anti-bot check, so visitors without JavaScript cannot open the deployed site, and it sets a `__test` cookie. The privacy text was changed so it stays true.
- The security headers reach assets and the 404 page but were not seen on the home page response.
- Safari and WebKit were not tested automatically.
- The contact form depends on the visitor's mail app.
- The hosting domain changed at the last moment, from a name that never served the site to `24b030978.rf.gd`.

## Next improvement

First, I would add a `<meta>` Content-Security-Policy fallback to both HTML files and re-check the hosted headers (review item R-05). Second, I would run the manual test again with a written record of the tester's device and notes for each checklist item. Third, I would plan the hosting setup on the first day, not the last. Most of the stress at the end came from the domain and SSL, not from the code.
