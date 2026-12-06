"""Build submission/01_Report.pdf, 03_AI_Evidence.pdf and 05_presentation.pptx from the repository.

Usage (from the repository root, with python-markdown, python-pptx and Playwright installed):
    python docs/evidence/scripts/build_submission.py
"""
import glob, html, json, pathlib, re
import markdown
from playwright.sync_api import sync_playwright
from pptx import Presentation
from pptx.util import Inches, Pt

ROOT = pathlib.Path(__file__).resolve().parents[3]
CSS = """body{font-family:'DejaVu Sans',sans-serif;font-size:10pt;line-height:1.4;color:#111}
h1{font-size:18pt;border-bottom:2px solid #333;margin-top:28pt;page-break-before:always}h1.first{page-break-before:avoid}
h2{font-size:13pt;margin-top:16pt}h3{font-size:11pt}table{border-collapse:collapse;width:100%;font-size:8pt;margin:6pt 0}
td,th{border:1px solid #999;padding:3pt;vertical-align:top;word-break:break-word}th{background:#eee}
pre{white-space:pre-wrap;word-break:break-word;background:#f4f4f4;padding:6pt;font-size:7.5pt}code{font-size:8.5pt}
.cover{text-align:center;margin-top:120pt}.cover h1{border:0;page-break-before:avoid}"""


def md_to_html(text):
    text = re.sub(r"^---\n(.*?)\n---\n", lambda m: "```text\n" + m.group(1) + "\n```\n", text, count=1, flags=re.S)
    return markdown.markdown(text, extensions=["tables", "fenced_code"])


def pdf(parts, title, out):
    sub = json.loads((ROOT / "submission.json").read_text(encoding="utf-8"))
    cover = (f"<div class='cover'><h1 class='first'>{html.escape(title)}</h1><p>TSIS #01: personal website (kk / ru / en)</p>"
             f"<p>{sub['full_name']} · {sub['student_id']} · group {sub['group']}</p>"
             f"<p>Site: {sub['site_url']}<br>Repository: {sub['repo_url']} (tag {sub['release_tag']})</p></div>")
    body = cover
    for path in parts:
        body += md_to_html((ROOT / path).read_text(encoding="utf-8")).replace("<h1>", f"<h1 id='{path}'>", 1)
        body += f"<p style='font-size:7pt;color:#666'>Source: {path}</p>"
    doc = f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{body}</body></html>"
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(); pg.set_content(doc)
        pg.pdf(path=str(ROOT / out), format="A4", margin={"top": "15mm", "bottom": "15mm", "left": "14mm", "right": "14mm"},
               display_header_footer=True, header_template="<span></span>",
               footer_template="<div style='font-size:7pt;width:100%;text-align:center'><span class='pageNumber'></span>/<span class='totalPages'></span></div>")
        b.close()


def pptx():
    sub = json.loads((ROOT / "submission.json").read_text(encoding="utf-8"))
    tests = (ROOT / "docs/tests.csv").read_text(encoding="utf-8").splitlines()[1:]
    passed = sum(1 for t in tests if ",PASS," in t); failed = sum(1 for t in tests if ",FAIL," in t)
    slides = [
        ("TSIS #01: personal website", [f"{sub['full_name']} · {sub['student_id']} · {sub['group']}", f"Live: {sub['site_url']}",
                                        f"Repository: {sub['repo_url']} (tag v1.0)", "Built with Claude Code (staged, logged AI exchanges)"]),
        ("Goal and scope", ["Personal site in Kazakh, Russian and English", "Sections: intro, education, subjects, interests and achievements, projects, plans, contact, privacy",
                            "Static HTML / CSS / vanilla JS, no build step, no backend, no tracking", "FR-01..12, NFR-01..08, US-01..09, AC-01..15 (docs/requirements.csv)"]),
        ("Design and i18n", ["One i18n table (kk / ru / en) + small engine; text via textContent only",
                             "Language order: ?lang= → saved choice → browser languages → en", "html lang, title, meta and alt switch with the language",
                             "Mobile-first CSS with custom properties; no horizontal scroll at 375 px"]),
        ("Security and privacy", [".htaccess: HTTPS redirect, strict CSP, HSTS, nosniff, frame DENY", "Contact form builds a mailto: link; site stores and sends nothing",
                                  "No phone, address, grades or documents; NeuroDent shown without code or data", "Secret scan of the full git history before release"]),
        ("Testing", [f"check_site.py in Chromium and Firefox: 21 check groups incl. axe-core", f"tests.csv: {len(tests)} tests, {passed} PASS, {failed} FAIL (every FAIL has a passing re-test)",
                     "Defects found and fixed: mobile header overlap, .htaccess-aware local server, 404 console noise, missing content",
                     "Manual test by another person: reported OK by the student (details not recorded)"]),
        ("Agentic review", ["Independent subagent reviewed src/ on 4 axes: 15 findings", "9 accepted, 4 corrected, 2 rejected (not reproduced)",
                            "Key fix: no-JS form leaked visitor data into the URL", "Every decision verified by command or test (docs/05_ai_review.md)"]),
        ("Deployment", [f"InfinityFree free hosting, {sub['site_url']}", "HTTP → HTTPS 301, trilingual 404 page, security headers on assets and 404",
                        "Limitation: host anti-bot JS check (needs JavaScript, sets __test cookie)", "Limitation: headers not seen on the home page HTML response"]),
        ("Reflection", ["Plan first: requirements and ACs made prompts precise", "Never invent facts: TODO(STUDENT) until real data arrived",
                        "Verify the reviewer and the fixer: a first fix failed and was caught by a test", "Next: meta CSP fallback, recorded manual test, earlier hosting setup"]),
    ]
    prs = Presentation(); prs.slide_width = Inches(13.333); prs.slide_height = Inches(7.5)
    shot = sorted(glob.glob(str(ROOT / "docs/evidence/tests/run-7-deployed/chromium-index-kk-375.png"))) or \
        sorted(glob.glob(str(ROOT / "docs/evidence/tests/run-6-content/chromium-index-kk-375.png")))
    for i, (title, bullets) in enumerate(slides):
        s = prs.slides.add_slide(prs.slide_layouts[1])
        s.shapes.title.text = title
        body = s.placeholders[1]; body.left, body.top, body.width, body.height = Inches(0.7), Inches(1.6), Inches(8.6 if i in (0, 2) and shot else 11.9), Inches(5.3)
        tf = body.text_frame; tf.clear()
        for j, line in enumerate(bullets):
            para = tf.paragraphs[0] if j == 0 else tf.add_paragraph(); para.text = line; para.font.size = Pt(22)
        if i in (0, 2) and shot:
            s.shapes.add_picture(shot[0], Inches(9.6), Inches(1.4), height=Inches(5.8))
    prs.save(str(ROOT / "submission/05_presentation.pptx"))


if __name__ == "__main__":
    report = ["README.md", "docs/01_requirements.md", "docs/02_content_privacy.md", "docs/03_design.md", "docs/04_testing.md",
              "docs/05_ai_review.md", "docs/06_deployment.md", "docs/07_reflection.md", "docs/08_checkpoints.md"]
    pdf(report, "Report", "submission/01_Report.pdf")
    pdf(["docs/evidence/initial-prompt.md"] + sorted(str(p.relative_to(ROOT)) for p in (ROOT / "ai").glob("exchange-*.md")),
        "AI evidence: all exchanges, verbatim", "submission/03_AI_Evidence.pdf")
    pptx()
    print("built submission/01_Report.pdf, submission/03_AI_Evidence.pdf, submission/05_presentation.pptx")
