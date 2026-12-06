# Sources and licenses

No third-party code, libraries, images, icons or font files are shipped in `src/`. Tools used only for checks are listed below. This table is updated whenever an item is added.

| Item | Source | Owner | License |
| --- | --- | --- | --- |
| Website code (`src/`: HTML, CSS, JavaScript, `.htaccess`) | Written for this project with the help of Claude Code (Anthropic), reviewed by the student | Aliaidar Abilmansur | All rights reserved (no open-source license granted) |
| Website text in kk / ru / en | Student's own facts; wording drafted with Claude Code and reviewed by the student | Aliaidar Abilmansur | All rights reserved |
| Favicon and header monogram (`src/favicon.svg`) | Own work, drawn for this site (SVG paths, no font) | Aliaidar Abilmansur | All rights reserved |
| Smoke-check script (`docs/evidence/scripts/smoke_check.py`) | Written for this project with Claude Code; uses the Playwright library at run time (not shipped in `src/`) | Aliaidar Abilmansur (script); Microsoft (Playwright) | Script: all rights reserved; Playwright: Apache-2.0 |
| axe-core 4.10.2 (accessibility rules engine) | Injected from cdnjs / jsDelivr (HTTPS) by `check_site.py` during tests only; not shipped in `src/` | Deque Systems, Inc. | MPL-2.0 |
| ImageMagick | Tool used once to resize the photo and strip its metadata; not shipped | ImageMagick Studio LLC | ImageMagick License (Apache-2.0 style) |
| Fonts | System font stack (fonts already installed on the visitor's device; no font files are shipped or redistributed) | Respective OS vendors | Not redistributed; no license needed |
| Diagrams (`docs/diagrams/*.mmd`, `*.puml`) | Own work (Mermaid and PlantUML source) | Aliaidar Abilmansur | All rights reserved |
| Photo of the student (`src/assets/img/aliaidar-abilmansur.jpg`) | Student's own portrait, resized to 360×360 and metadata stripped with ImageMagick | Aliaidar Abilmansur | All rights reserved |
| Course template structure | TSIS #01 course template (KBTU Software Engineering) | Course instructor | Used as required by the course |
