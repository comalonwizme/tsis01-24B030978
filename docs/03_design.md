# Design

Requirements referenced below are defined in [requirements.csv](requirements.csv). Diagram sources are in [diagrams/](diagrams/) and are the editable originals; the blocks below are copies of them.

## Sitemap and wireframes

One main page with eight in-page sections, plus a 404 page. Source: [diagrams/sitemap.mmd](diagrams/sitemap.mmd).

```mermaid
flowchart TD
  root["/ (index.html)<br/>language buttons: KK · RU · EN"]
  root --> intro["#intro<br/>data-section=intro"]
  root --> edu["#education<br/>data-section=education"]
  root --> subj["#subjects<br/>data-section=subjects"]
  root --> act["#activities<br/>data-section=activities"]
  root --> proj["#projects<br/>data-section=projects"]
  root --> plans["#plans<br/>data-section=plans"]
  root --> contact["#contact<br/>data-section=contact"]
  root --> privacy["#privacy<br/>data-section=privacy"]
  proj -. "external HTTPS links<br/>(public projects only)" .-> ext["GitHub / LinkedIn"]
  contact -. "mailto:" .-> mail["Visitor's mail client"]
  missing["Any unknown URL"] --> e404["404.html<br/>language buttons + link home"]
  e404 --> root
```

Low-fidelity wireframes (PlantUML Salt):

- Desktop (≥ 960 px): [diagrams/wireframe-desktop.puml](diagrams/wireframe-desktop.puml). Header row with the name on the left and the three language buttons on the right, a section navigation row under it, then a single reading column; education and subjects, and activities and projects, sit side by side in two columns.
- Mobile (375 px): [diagrams/wireframe-mobile.puml](diagrams/wireframe-mobile.puml). Name, then the three language buttons on their own row, then the section links wrapping onto two lines; every section stacks in one column. There is no hamburger menu, so the language buttons are always visible.

## UML diagrams

### Sequence diagram: visitor switches the language

Source: [diagrams/sequence.mmd](diagrams/sequence.mmd). Covers FR-01, FR-02, AC-01 to AC-04.

```mermaid
sequenceDiagram
  actor V as Visitor
  participant B as Browser (index.html)
  participant I as i18n.js
  participant S as localStorage
  participant D as DOM

  V->>B: open page (optional ?lang=)
  B->>I: DOMContentLoaded → init()
  I->>I: read ?lang= parameter
  alt no valid ?lang=
    I->>S: getItem("lang") (try/catch)
    S-->>I: "ru" | null | error
    alt nothing stored
      I->>B: navigator.language
      B-->>I: e.g. "kk-KZ" → "kk", otherwise "en"
    end
  end
  I->>D: apply(lang): html lang, title, meta description,<br/>data-i18n text, data-i18n-attr (alt, aria-label, placeholder),<br/>aria-pressed on buttons
  V->>B: click button data-testid="lang-kk"
  B->>I: setLanguage("kk")
  I->>D: apply("kk")
  I->>S: setItem("lang", "kk") (try/catch, ignored if blocked)
  D-->>V: page shown in Kazakh, scroll position kept
```

### Component diagram

Source: [diagrams/components.mmd](diagrams/components.mmd). Drawn as a Mermaid flowchart.

```mermaid
flowchart LR
  subgraph Repo["GitHub repository (public, source of truth)"]
    direction TB
    subgraph SRC["src/ (uploaded 1:1 to htdocs)"]
      index["index.html<br/>all data-sections"]
      e404["404.html"]
      css["assets/css/styles.css<br/>custom properties, mobile first"]
      i18n["assets/js/i18n.js<br/>{kk, ru, en} strings + language engine"]
      main["assets/js/main.js<br/>button wiring, form validation"]
      ht[".htaccess<br/>HTTPS redirect, 404, headers"]
      robots["robots.txt"]
    end
    docs["docs/, ai/, submission/<br/>evidence package"]
  end
  subgraph Host["InfinityFree (free subdomain, HTTPS)"]
    apache["Apache web server"]
  end
  visitor(["Visitor's browser"])

  index --> css
  index --> i18n
  index --> main
  e404 --> css
  e404 --> i18n
  e404 --> main
  main -->|"I18n.setLanguage(), I18n.t()"| i18n
  i18n -->|language only| ls[("localStorage")]
  SRC -->|manual upload: File Manager / FTPS| apache
  ht -->|configures| apache
  visitor -->|HTTPS GET| apache
  main -->|mailto:| mailc["Visitor's mail client"]
```

## Architecture and page structure

A static website: semantic HTML5, one CSS file and two small vanilla JavaScript files. There is no build step, no framework and no npm dependency in `src/`; the folder is uploaded to InfinityFree's `htdocs` exactly as it is in the repository.

```text
src/
├── index.html            main page, all eight data-sections
├── 404.html              trilingual error page (same header and language buttons)
├── .htaccess             HTTPS redirect, ErrorDocument 404, security headers, CSP
├── favicon.svg           own SVG (also the header monogram image)
├── robots.txt            allows all crawlers
└── assets/
    ├── css/styles.css    design tokens (custom properties), mobile-first layout
    └── js/
        ├── i18n.js       string table { kk, ru, en } + engine: resolve, apply, setLanguage (window.I18n)
        └── main.js       applies the resolved language, wires the buttons, validates the contact form
```

Page structure of `index.html` (landmarks in brackets):

1. Skip link → `#main`.
2. `<header>` [banner]: name, `<nav aria-label>` [navigation] with section links, language group with buttons `data-testid="lang-kk|lang-ru|lang-en"`.
3. `<main id="main">` [main], one `<section data-section="…" id="…" aria-labelledby="…">` per block: intro, education, subjects, activities, projects, plans, contact, privacy.
4. `<footer>` [contentinfo]: name, year, link to the privacy section.

The HTML contains the English text as its default content, so a visitor without JavaScript still gets a complete, readable English page (NFR-08). JavaScript replaces text by key when another language is chosen.

## Navigation

- A horizontal list of in-page anchor links (`#education`, `#subjects`, …) in the header. On narrow screens the list wraps onto several lines instead of collapsing into a hamburger menu, so the language buttons and links are always visible (FR-11, AC-05, AC-06). Because no menu button exists, `data-testid="menu"` is not used.
- Smooth scrolling is enabled with CSS only when the visitor has not asked for reduced motion (`prefers-reduced-motion`).
- `404.html` uses the same header; its section links point to `/#section` and it has a clear "Back to home" link (FR-12).
- Keyboard: skip link first in tab order, visible `:focus-visible` outline on every interactive element (AC-15).

## Language switching

- Strings live in `src/assets/js/i18n.js` as one object `{ kk: {…}, ru: {…}, en: {…} }` with identical keys in each language (e.g. `nav.projects`, `edu.title`, `form.error.email`, `meta.title`).
- Elements declare what they need:
  - `data-i18n="key"` replaces the element's text content;
  - `data-i18n-attr="alt:key;aria-label:key2"` sets attributes (alt, aria-label, placeholder, content of meta description).
  - Strings are inserted with `textContent` / `setAttribute`, never `innerHTML`, so translations cannot inject markup.
- Language resolution order (FR-02): `?lang=` query parameter → `localStorage["lang"]` (read inside `try/catch`, because storage can be blocked) → `navigator.language` (first two letters, if kk/ru/en) → default `en`.
- `apply(lang)` sets `<html lang>`, `document.title`, the meta description, every `data-i18n` and `data-i18n-attr` target, and `aria-pressed="true"` only on the active button. Scroll position is not changed (NFR-02).
- A missing key falls back to the English string, so a gap never shows a raw key; an automated parity check (iteration 2) makes sure all three languages have the same keys.

## Storage

- `localStorage` holds exactly one value: `lang` = `"kk" | "ru" | "en"`. Nothing else is stored in the browser.
- No cookies, no server-side storage, no database, no analytics.
- The contact form keeps its data only in the page until the visitor's own mail client opens; nothing is sent to or stored on the server.
- Source files are backed up by the public GitHub repository (and the local clone); the hosted copy is a deploy target, not the source of truth.

## Design decisions and trade-offs

| ID | Decision | Alternatives | Why this choice | Trade-off accepted |
| --- | --- | --- | --- | --- |
| DD-01 | Static HTML/CSS/JS site | PHP pages or a CMS (WordPress) on InfinityFree | Nothing to patch or log in to, no attack surface from server code, fast on free hosting, trivially versioned in git, `src/` = `htdocs` | No server logic: no real form submission, no admin editing; content changes need a commit and a re-upload |
| DD-02 | One page, client-side i18n from `i18n.js` | Three static copies of the page (`/kk/`, `/ru/`, `/en/`) | One HTML structure to maintain; switching is instant and keeps the scroll position; strings for all languages sit side by side, so gaps are easy to spot | Non-English versions need JavaScript; search engines index mainly the English default text; no separate URL per language except `?lang=` |
| DD-03 | `mailto:` contact form with client-side validation | Server-side form (PHP `mail()` or a third-party form service) | InfinityFree has no usable outgoing mail; third-party form services would send visitor data to another company; `mailto:` stores nothing | Needs a mail client on the visitor's device; client-side validation is a convenience, not a security control; no delivery confirmation |
| DD-04 | System font stack | Web fonts (Google Fonts or self-hosted) | No licensing questions, no extra requests or third-party privacy leak, instant text rendering, Cyrillic and Kazakh letters supported by all common system fonts | Appearance varies slightly between operating systems; less typographic personality |
| DD-05 | No authentication (`has_auth: false`) | Login area for private content | There is no private content to protect; the course gives no credit for a cosmetic login | None for this scope |
| DD-06 | Always-visible language buttons and wrapping nav, no hamburger | Collapsible mobile menu | Meets the "switch language from every page" rule with zero hidden UI; simpler JS; easier for automated checks | Header is taller on small phones |

## Reused components

No third-party code, libraries, frameworks, images or fonts are reused.

| Component | Reused where | Source | License |
| --- | --- | --- | --- |
| Header with name, section navigation and language buttons | `index.html`, `404.html` | Own work | See [LICENSES.md](../LICENSES.md) |
| `i18n.js` string table and `main.js` switching logic | Both pages | Own work | See LICENSES.md |
| `styles.css` design tokens (colours, spacing, type scale as custom properties) | Both pages, every section | Own work | See LICENSES.md |
| Card pattern (title, one-line description, optional link) | Subjects, projects, activities | Own work | See LICENSES.md |
| Inline SVG icons | Links and contact | Own work | See LICENSES.md |
| System font stack | All text | Fonts installed on the visitor's device, not redistributed | n/a |

Design inspiration: karpathy.ai (chronological, restrained layout) and mihaileric.com (concise professional identity). Nothing is copied from them: layout, wording, colours and code are original.
