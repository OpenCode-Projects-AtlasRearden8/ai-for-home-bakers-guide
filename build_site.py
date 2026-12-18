"""Build script: converts docs/*.md to static HTML site/ pages.

Uses the Python `markdown` library (stdlib available). Adds navigation,
print styles, and generates printable worksheets/calendar/flowchart pages.

Run: python3 build_site.py
"""

import os
import pathlib
import markdown

BASE_DIR = pathlib.Path(__file__).resolve().parent
DOCS_DIR = BASE_DIR / "docs"
SITE_DIR = BASE_DIR / "site"
CSS_PATH = "style.css"

# Simple page template
HTML_TEMPLATE = """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>{title}</title>
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <link rel="stylesheet" href="{css}">
  <style>
    body{{font-family:system-ui,Arial,sans-serif;max-width:800px;margin:auto;padding:1rem;line-height:1.6;color:#111}}
    h1,h2,h3{{color:#333}}
    a{{color:#0066cc;text-decoration:none}}
    a:hover{{text-decoration:underline}}
    @media print{{body{{
      font-size:12pt;margin:0.5in;padding:0;color:black;
    }}}}
  </style>
</head>
<body>
{content}
</body>
</html>
"""

NAV_LINKS = """<nav style="margin:1rem 0;padding:0.5rem;background:#f8f8f8;border-radius:4px">
  <a href="index.html">Home</a>
  <a href="getting-started.html">Getting Started</a>
  <a href="bakers-percentages.html">Baker's Percentages</a>
  <a href="multi-day-scheduling.html">Multi-Day Schedule</a>
  <a href="troubleshooting.html">Troubleshooting</a>
  <a href="worksheets.html">Worksheets</a>
</nav>"""

def convert_md_to_html(md_path: pathlib.Path) -> str:
    text = md_path.read_text(encoding="utf-8")
    html_body = markdown.markdown(text, extensions=["extra", "codehilite"])
    return html_body

def write_page(filename: str, title: str, content: str) -> None:
    page = HTML_TEMPLATE.format(title=title, css=CSS_PATH, content=content)
    (SITE_DIR / filename).write_text(page, encoding="utf-8")

def main():
    SITE_DIR.mkdir(parents=True, exist_ok=True)
    # copy css inline; we'll write a minimal stylesheet later
    # Write index.html
    intro = """
  <h1>Sourdough & Artisan Bread Beginner Manual</h1>
  <p>Warm, precise plain English for juggling starter maintenance, baker's percentages, bake schedules, and formula tweaks.</p>
  <p>Use the navigation above to browse docs, or jump to the printable worksheets and calculators.</p>
"""
    write_page("index.html", "Home", intro + NAV_LINKS)

    # Convert each markdown doc to HTML
    md_files = sorted(DOCS_DIR.glob("*.md"))
    for md in md_files:
        html_body = convert_md_to_html(md)
        title = md.stem.replace("-", " ").title()
        out_name = md.name.replace(".md", ".html")
        # Add nav at top of each doc page
        full = NAV_LINKS + html_body
        write_page(out_name, title, full)

    # Printable worksheet page
    ws_md = DOCS_DIR / "worksheets.md"
    ws_body = convert_md_to_html(ws_md)
    ws_page = NAV_LINKS + """
  <h1>Printable Worksheets & Logs</h1>
  {body}
  <p style="margin-top:2rem; font-size:0.9em; color:#555">
    Right-click any table and choose "Print". For best results, use PDF export.
  </p>"""
    write_page("worksheets.html", "Printable Worksheets", ws_page)

    # Printable calendar page (extract the calendar section from worksheets.md)
    cal_start = ws_body.find("Feeding calendar")
    cal_end = ws_body.find("Troubleshooting flowchart")
    if cal_start != -1 and cal_end != -1:
        calendar_html = ws_body[cal_start:cal_end]
    else:
        calendar_html = "<p>Calendar not found.</p>"
    write_page("feeding-calendar.html", "Feeding Calendar", NAV_LINKS + f"<h1>Feeding Calendar</h1>{calendar_html}")

    # Printable flowchart page
    flowchart_start = ws_body.find("Troubleshooting flowchart")
    if flowchart_start != -1:
        flowchart_html = ws_body[flowchart_start:]
    else:
        flowchart_html = "<p>Flowchart not found.</p>"
    write_page("troubleshooting-flowchart.html", "Troubleshooting Flowchart", NAV_LINKS + f"<h1>Troubleshooting Flowchart</h1>{flowchart_html}")

    # Formula calculator page (embed the scale script demo)
    calc_html = """
  <h1>Formula Calculator</h1>
  <p>Use the included <code>scripts/scale_formula.py</code> to scale any formula offline.</p>
  <pre><code>python3 scripts/scale_formula.py --flour 800</code></pre>
  <p>See the script source for full details.</p>"""
    write_page("calculator.html", "Formula Calculator", NAV_LINKS + calc_html)

    # Add a simple CSS file inline inside each page already; also write a shared file
    css_content = """body {font-family: system-ui, sans-serif; margin: 2rem; line-height: 1.6; color: #111;}
h1, h2, h3 {color: #333;} a {color: #0066cc; text-decoration: none;}
a:hover {text-decoration: underline;}
@media print { body {font-size: 12pt; margin: 0.5in; padding: 0; color: black;}"""
    (SITE_DIR / "style.css").write_text(css_content, encoding="utf-8")

    print("Site built successfully under site/")


if __name__ == "__main__":
    main()
