# Deployment and launch

## Hosting platforms (all must use HTTPS)

| Platform | Use | HTTPS |
| --- | --- | --- |
| InfinityFree (free plan), subdomain `24b030978.rf.gd` | Hosts the static site (`src/` contents in `htdocs`) | Yes: the free certificate is active; plain-scheme requests get `301` to `https://24b030978.rf.gd/` |
| GitHub (`comalonwizme/tsis01-24B030978`, public) | Source code, documentation, evidence, release tag | Yes |

The student created the hosting account, the subdomain and the SSL certificate. The student also uploaded the files with the InfinityFree File Manager: the contents of `src/`, including `.htaccess`, went into `htdocs`, and the default placeholder file was deleted. The agent did not sign in to the hosting panel. Its one attempt, which opened a copy of the student's browser profile, was blocked and abandoned (see [ai/exchange-07.md](../ai/exchange-07.md)). No hosting credentials are stored in this repository.

The site was first planned at `abilmansur-tsis.freehosting.dev`. That name resolved to a parking IP and never served the site, so the final URL is the InfinityFree subdomain above.

## Public URL

https://24b030978.rf.gd/

## Release tag

`v1.0` on the commit that holds this file's final version. Get the full SHA with `git rev-parse v1.0`.

## Launch date

2026-12-06 (the hosted site was first checked by the agent at 23:16 UTC+5).

## Screenshots

Taken from the hosted site by `check_site.py` (Chromium and Firefox) in [evidence/tests/run-7-deployed/](evidence/tests/run-7-deployed/):
- `*-index-kk-desktop.png`: the Kazakh version on desktop;
- `*-index-{kk,ru,en}-375.png`: kk, ru and en at 375 px;
- `*-form-errors-en.png`: contact form errors;
- `*-404-page.png` and `*-missing-path.png`: the 404 page.

## Checks on hosted site

| Check | Result | Evidence |
| --- | --- | --- |
| `check_site.py https://24b030978.rf.gd` in Chromium and Firefox (21 check groups: languages, persistence, sections, alt, 375 px, form, 404, console, insecure URLs, axe-core) | 19/21 groups in both browsers. C10 failed because a fresh browser first gets the host's anti-bot page (status 200). C20 failed because the hosted site cannot be reached without JavaScript. Everything else passed, with 0 axe violations (T-34, T-36, T-37) | `evidence/tests/run-7-deployed/summary-*.txt` |
| Plain-scheme request to `/` | `301` → `https://24b030978.rf.gd/` | `evidence/tests/run-7-deployed/live-headers.txt` |
| Missing path `/no-such-page` | Status `404`, the site's trilingual 404 page | same file |
| Security headers | CSP, HSTS, `X-Content-Type-Options`, `X-Frame-Options`, `Referrer-Policy` and `Permissions-Policy` are sent on static files and on the 404 response. The home page HTML response (`/?i=1`, served after the host's anti-bot check) **did not include them** | same file |
| Cookies | One cookie, `__test`, set by the hosting provider's anti-bot check; the site itself sets none (matches the R-04 privacy wording) | same file |

## Hosting limitations

- **Anti-bot JavaScript check (InfinityFree).** Before the first page view, the host runs a JavaScript check that sets the `__test` cookie and adds `?i=1` to the URL. Visitors with JavaScript disabled, and tools like `curl`, do not reach the site. `curl` got an empty TLS reply. So requirement NFR-08 (the content is readable without JS) holds only locally, not on this host.
- **Missing headers on the home page HTML.** The security headers from `.htaccess` were not seen on the home page response. They are sent for other files and for the 404 page. The page has no inline scripts or styles and loads only same-origin files, so the missing CSP on this one response does not open a path that the code needs. Review item R-05 (a meta-tag CSP fallback) remains the planned fix.
- **Free-plan limits:** daily hit limits, no SLA, and occasional suspensions are possible. Free subdomains cannot be removed from the HSTS preload list, so `includeSubDomains` and `preload` are not used.
