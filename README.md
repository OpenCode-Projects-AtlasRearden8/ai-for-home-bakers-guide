# Sourdough & Artisan Bread Beginner Manual

A warm, plain-English guide for beginner artisan bread bakers — including home sourdough starters, baker's percentages, multi-day bake schedules, crumb troubleshooting, printable worksheets, feeding calendars, and formula scaling. All content is local-first; no internet required during baking.

**Founder:** Dylan Asdale, registered nurse turned AI author and founder of **ASDALE DYNAMICS, LLC** (Indiana, formed Oct 2026).  
**Hub site:** dylanasdale.github.io  
**Book:** *The Massive AI Manual*

---

## Quick Start

```bash
# Build the static HTML site from markdown docs
python3 build_site.py

# Scale any formula offline (no internet needed)
python3 scripts/scale_formula.py --flour 800

# Run the unit tests
pytest scripts/test_scale_formula.py -v
```

All commands work on Linux/macOS without installing extra packages beyond Python 3 and `markdown` (both available here).

---

## What this project contains

- **Getting Started** — how to start and feed your starter.
- **Baker's Percentages** — formulas, scaling up/down, common mistakes.
- **Multi-Day Schedule** — planning 24–48 hour fermentations into a weekday calendar.
- **Troubleshooting** — crumb, crust, flavor issues + flowchart.
- **Printable Worksheets** — formula worksheet, feeding calendar, log template, troubleshooting flowchart.
- **Formula Calculator** — run `scripts/scale_formula.py`.

---

## Usage

### 1. Read the Markdown docs
Open `docs/*.md` or browse the static site at [dylanasdale.github.io](https://dylanasdale.github.io/index.html) → Home / Getting Started etc.

### 2. Print worksheets
Right-click any table or page in the site and choose **Print**. For PDF export, use browser print → Save as PDF. The site has print styles for every page.

### 3. Scale a formula
```bash
python3 scripts/scale_formula.py --flour 1000   # total flour = 1000 g
```
Outputs ingredient weights ready to mix.

### 4. Log each bake
Use the **BAKE LOG** template in `docs/worksheets.md` or the printable sheet on the site. Record starter activity, dough weight, bulk time, cold retard, oven temp, internal temp, and results (crumb, crust, flavor scores).

### 5. Troubleshoot quickly
Follow the **Troubleshooting Flowchart** (`troubleshooting-flowchart.html`) or the table in `getting-started.md`. Circle the first match and follow the path.

---

## Copy-Paste Commands (ready to paste)

```bash
# Initialize the repo (git only, no remote/push)
git init
git add .
git commit -m "Initial build: idea.md, docs, site, scripts"

# Build the static site
python3 build_site.py

# Verify tests pass
pytest scripts/test_scale_formula.py -q

# Run the calculator
python3 scripts/scale_formula.py --flour 800
```

---

## Credits

This manual is published by **Asdale Dynamics, LLC**. All ideas are mine; the tools and guides referenced are open source or public domain. No personal data or secrets included.

**Asdale Dynamics, LLC** — beginner-friendly AI education, books, and practical tools you can publish or sell.
