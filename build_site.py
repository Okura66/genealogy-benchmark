# /// script
# requires-python = ">=3.10"
# dependencies = ["markdown"]
# ///
"""Build the static site published by .github/workflows/pages.yml.

Turns the generated artifacts in cards/ into a small browsable site:

    _site/index.html                  the interactive report, with a site header
    _site/models/comparison.html      the cross-model paired comparison
    _site/models/<model>.html         one page per model card
    _site/cards/study_report.html     kept so existing links keep resolving
    _site/cards/study_data.json       the per-run blob, linkable

Nothing here recomputes a metric. Every number on the site comes from the
Markdown that `model_card.py` generated from runs/, so the site cannot disagree
with the repository — if a figure is wrong here it is wrong in cards/ too.

    uv run build_site.py            # writes ./_site
    uv run build_site.py --out dir  # somewhere else
"""
from __future__ import annotations

import argparse
import re
import shutil
from pathlib import Path

import markdown

ROOT = Path(__file__).parent
CARDS = ROOT / "cards"
REPO_URL = "https://github.com/Okura66/genealogy-benchmark"

# Models in the order the README discusses them (strongest first, then the
# older generation). Anything not listed still gets a page, appended
# alphabetically, so a contributor's new model needs no change here.
PREFERRED_ORDER = [
    "gemini-3.1-pro-preview",
    "gemini-3.6-flash",
    "gemini-3.5-flash",
    "gemini-3.5-flash-lite",
    "gemini-2.5-pro",
    "gemini-2.5-flash",
]

# Long tables that are reference material rather than reading material: kept on
# the page (this is the raw evidence) but folded away so the page opens usable.
COLLAPSE_SECTIONS = {"Runs"}

# Design tokens copied verbatim from cards/study_report.html so the card pages
# and the report read as one system. Light is the base; dark comes from the OS
# media query unless the viewer toggled light, plus the explicit data-theme
# stamps which outrank the media rule in both directions.
TOKENS = """
  :root {
    color-scheme: light;
    --surface-1: #fcfcfb; --page: #f9f9f7;
    --ink-1: #0b0b0b; --ink-2: #52514e; --ink-3: #898781;
    --grid: #e1e0d9; --axis: #c3c2b7; --ring: rgba(11,11,11,0.10);
    --g3: #2a78d6; --g25: #eb6834;
    --shadow: 0 4px 16px rgba(0,0,0,0.18);
  }
  @media (prefers-color-scheme: dark) {
    :root:where(:not([data-theme="light"])) {
      color-scheme: dark;
      --surface-1: #1a1a19; --page: #0d0d0d;
      --ink-1: #ffffff; --ink-2: #c3c2b7; --ink-3: #898781;
      --grid: #2c2c2a; --axis: #383835; --ring: rgba(255,255,255,0.10);
      --g3: #3987e5; --g25: #d95926;
      --shadow: 0 6px 20px rgba(0,0,0,0.55);
    }
  }
  :root[data-theme="dark"] {
    color-scheme: dark;
    --surface-1: #1a1a19; --page: #0d0d0d;
    --ink-1: #ffffff; --ink-2: #c3c2b7; --ink-3: #898781;
    --grid: #2c2c2a; --axis: #383835; --ring: rgba(255,255,255,0.10);
    --g3: #3987e5; --g25: #d95926;
    --shadow: 0 6px 20px rgba(0,0,0,0.55);
  }
  :root[data-theme="light"] {
    color-scheme: light;
    --surface-1: #fcfcfb; --page: #f9f9f7;
    --ink-1: #0b0b0b; --ink-2: #52514e; --ink-3: #898781;
    --grid: #e1e0d9; --axis: #c3c2b7; --ring: rgba(11,11,11,0.10);
    --g3: #2a78d6; --g25: #eb6834;
  }
"""

# Header shared by every page, including the report. Injected rather than
# hand-copied so it can never drift between pages.
HEADER_CSS = """
  .site-hd { border-bottom: 1px solid var(--ring); margin: 0 0 22px; padding: 0 0 10px; }
  /* Two deliberate rows (identity + tools, then the page list) rather than one
     flex row that wraps wherever it happens to run out of width. */
  .site-hd .bar {
    display: flex; align-items: center; justify-content: space-between;
    gap: 14px; margin: 0 0 8px;
  }
  .site-hd .brand {
    font-size: 13.5px; font-weight: 650; color: var(--ink-1);
    text-decoration: none; letter-spacing: -0.01em; flex: none;
  }
  .site-hd nav { display: flex; gap: 4px; flex-wrap: wrap; }
  .site-hd nav a {
    font-size: 12.5px; color: var(--ink-2); text-decoration: none;
    padding: 4px 9px; border-radius: 999px; border: 1px solid transparent;
    white-space: nowrap;
  }
  .site-hd nav a:hover { color: var(--ink-1); background: var(--surface-1); border-color: var(--ring); }
  .site-hd nav a[aria-current="page"] {
    color: var(--ink-1); background: var(--surface-1); border-color: var(--ring); font-weight: 600;
  }
  .site-hd .tools { display: flex; gap: 8px; align-items: center; flex: none; }
  .site-hd .tools a, .site-hd .tools button {
    font: inherit; font-size: 12.5px; color: var(--ink-2); text-decoration: none;
    background: var(--surface-1); border: 1px solid var(--ring); border-radius: 7px;
    padding: 4px 10px; cursor: pointer; display: inline-flex; align-items: center; gap: 6px;
  }
  .site-hd .tools a:hover, .site-hd .tools button:hover { color: var(--ink-1); }
  .site-hd svg { width: 14px; height: 14px; fill: currentColor; flex: none; }
"""

PAGE_CSS = """
  * { box-sizing: border-box; }
  body {
    font-family: system-ui, -apple-system, "Segoe UI", sans-serif;
    background: var(--page); color: var(--ink-1);
    margin: 0; padding: 24px 16px 64px; -webkit-text-size-adjust: 100%;
  }
  .wrap { max-width: 980px; margin: 0 auto; }
  h1 { font-size: 22px; margin: 0 0 4px; letter-spacing: -0.02em; }
  .sub { color: var(--ink-2); font-size: 13px; margin: 0 0 22px; }
  h2 { font-size: 15px; margin: 0 0 10px; }
  h3 { font-size: 13.5px; margin: 18px 0 6px; }
  p, li { color: var(--ink-2); font-size: 13px; line-height: 1.6; }
  p strong, li strong { color: var(--ink-1); font-weight: 600; }
  a { color: var(--g3); }
  .meta { list-style: none; padding: 0; margin: 0 0 22px; }
  .meta li { padding: 3px 0; }
  section.card {
    background: var(--surface-1); border: 1px solid var(--ring);
    border-radius: 10px; padding: 16px; margin: 0 0 16px;
  }
  /* Wide tables scroll inside their own box; the page itself never scrolls
     sideways, which is what makes these pages usable on a phone. */
  .scroll { overflow-x: auto; margin: 10px -4px 0; padding: 0 4px 4px; }
  table { border-collapse: collapse; font-size: 12px; min-width: 100%; }
  th, td { text-align: right; padding: 5px 9px; white-space: nowrap; border-bottom: 1px solid var(--grid); }
  th:first-child, td:first-child { text-align: left; }
  thead th { color: var(--ink-2); font-weight: 600; border-bottom: 1px solid var(--axis); position: sticky; top: 0; background: var(--surface-1); }
  tbody tr:last-child td { border-bottom: none; }
  tbody tr:hover td { background: var(--page); }
  code {
    font-family: ui-monospace, "Cascadia Mono", Consolas, monospace;
    font-size: 0.92em; background: var(--page); border: 1px solid var(--ring);
    border-radius: 4px; padding: 0.5px 4px;
  }
  th code, td code { border: none; background: none; padding: 0; }
  /* A cell holding a code span is a long literal (e.g. the thinking_param JSON).
     Left nowrap it pushes edge_acc and the token counts out of view, which
     hides the numbers the table exists for — so let those cells wrap instead. */
  td:has(code) { white-space: normal; max-width: 34ch; text-align: left; }
  /* break-word, not anywhere: wrap at the spaces after each JSON comma rather
     than mid-identifier, which turned "thinking_level" into "thinking_l evel". */
  td code { overflow-wrap: break-word; }
  details > summary {
    cursor: pointer; font-size: 13px; color: var(--ink-1); font-weight: 600;
    padding: 2px 0;
  }
  details > summary:hover { color: var(--g3); }
  details .hint { color: var(--ink-3); font-weight: 400; font-size: 12px; }
  blockquote { margin: 10px 0; padding: 8px 12px; border-left: 2px solid var(--axis); color: var(--ink-2); font-size: 12.5px; }
  .foot { margin: 34px 0 0; padding-top: 14px; border-top: 1px solid var(--ring); color: var(--ink-3); font-size: 12px; line-height: 1.6; }
  .foot a { color: var(--ink-2); }
"""

# Persist the reader's choice and stamp it before paint to avoid a flash. The
# report's own script already watches data-theme and redraws its heatmap, so the
# same toggle drives both page types.
THEME_JS = """
(function () {
  try {
    var s = localStorage.getItem("gb-theme");
    if (s) document.documentElement.setAttribute("data-theme", s);
  } catch (e) {}
  window.gbToggleTheme = function () {
    var el = document.documentElement;
    var dark = el.getAttribute("data-theme")
      ? el.getAttribute("data-theme") === "dark"
      : matchMedia("(prefers-color-scheme: dark)").matches;
    var next = dark ? "light" : "dark";
    el.setAttribute("data-theme", next);
    try { localStorage.setItem("gb-theme", next); } catch (e) {}
  };
})();
"""

GH_ICON = ('<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M8 0C3.58 0 0 3.58 0 8c0 '
           '3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 '
           '0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01'
           '1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 '
           '0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82a7.42 7.42 0 0 1 '
           '2-.27c.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 '
           '2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 '
           '1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A7.995 7.995 0 0 0 16 8c0-4.42-3.58-8-8-8Z"/></svg>')


def nav_items(models: list[str]) -> list[tuple[str, str, str]]:
    """(key, href-from-site-root, label) for every page in the header."""
    items = [("index", "index.html", "Overview"),
             ("comparison", "models/comparison.html", "Compare all")]
    items += [(m, f"models/{m}.html", short_name(m)) for m in models]
    return items


def short_name(model: str) -> str:
    """gemini-3.5-flash-lite -> 3.5-flash-lite (the label the report uses)."""
    return re.sub(r"^gemini-", "", model)


def header_html(models: list[str], current: str, depth: int) -> str:
    """Site header. `depth` is how many directories deep the page sits, so the
    links stay relative and the site works under a project subpath."""
    up = "../" * depth
    links = "".join(
        f'<a href="{up}{href}"{" aria-current=\"page\"" if key == current else ""}>{label}</a>'
        for key, href, label in nav_items(models)
    )
    return (
        '<div class="site-hd">'
        '<div class="bar">'
        f'<a class="brand" href="{up}index.html">Genealogy Benchmark</a>'
        '<span class="tools">'
        f'<a href="{REPO_URL}" rel="noopener">{GH_ICON}Repository</a>'
        '<button type="button" onclick="gbToggleTheme()" '
        'aria-label="Switch between light and dark">Theme</button>'
        '</span></div>'
        f'<nav aria-label="Pages">{links}</nav>'
        '</div>'
    )


def footer_html(depth: int) -> str:
    up = "../" * depth
    return (
        '<p class="foot">'
        f'Generated from the raw run files by <code>model_card.py</code> and '
        f'<code>build_site.py</code>. Every figure is recomputable: see the '
        f'<a href="{REPO_URL}">repository</a>, the '
        f'<a href="{REPO_URL}/blob/main/CONTRIBUTING.md">contribution guide</a>, '
        f'or the <a href="{up}cards/study_data.json">per-run data</a>. '
        f'Licensed <a href="{REPO_URL}/blob/main/LICENSE">MIT</a>.'
        '</p>'
    )


def md_to_html(text: str) -> str:
    return markdown.markdown(text, extensions=["tables", "sane_lists"])


def wrap_tables(html: str) -> str:
    """Give every table its own horizontal scroll container."""
    return re.sub(r"<table>(.*?)</table>",
                  lambda m: f'<div class="scroll"><table>{m.group(1)}</table></div>',
                  html, flags=re.S)


def link_model_headers(html: str, models: list[str]) -> str:
    """On the comparison page, make each model column header open that model's
    card — the comparison tells you which model to look at, so it should be one
    click to go and look."""
    for m in sorted(models, key=len, reverse=True):  # longest first: 3.5-flash-lite before 3.5-flash
        html = re.sub(rf"(<th[^>]*>){re.escape(m)}(</th>)",
                      rf'\1<a href="{m}.html">{m}</a>\2', html)
    return html


def render_card(md_text: str, models: list[str], current: str, title: str,
                depth: int) -> str:
    """Render one cards/*.md as a full page.

    The Markdown is split on its own `## ` headings so each section becomes a
    card, and the long reference tables can be folded. Nothing is rewritten:
    the text and numbers are exactly what model_card.py emitted.
    """
    parts = re.split(r"^## ", md_text, flags=re.M)
    head = parts[0]

    # The head is "# Title" plus a bullet list of provenance metadata.
    h1 = re.search(r"^#\s+(.*)$", head, flags=re.M)
    heading = h1.group(1).strip() if h1 else title
    body = re.sub(r"^#\s+.*$", "", head, count=1, flags=re.M).strip()
    head_html = f"<h1>{heading}</h1>"
    if body:
        head_html += f'<ul class="meta">{md_to_html(body)[len("<ul>"):-len("</ul>")]}</ul>' \
            if md_to_html(body).startswith("<ul>") else md_to_html(body)

    sections = []
    for part in parts[1:]:
        name, _, rest = part.partition("\n")
        name = name.strip()
        inner = wrap_tables(md_to_html(rest.strip()))
        if current == "comparison":
            inner = link_model_headers(inner, models)
        rows = rest.count("\n|") - 1  # header + separator already counted
        if name in COLLAPSE_SECTIONS:
            hint = f" <span class=\"hint\">({max(rows, 0)} rows)</span>" if rows > 0 else ""
            sections.append(
                f'<section class="card"><details><summary>{name}{hint}</summary>'
                f'{inner}</details></section>')
        else:
            sections.append(
                f'<section class="card"><h2>{name}</h2>{inner}</section>')

    return shell(
        title=f"{heading} — Genealogy Benchmark",
        content=head_html + "".join(sections) + footer_html(depth),
        models=models, current=current, depth=depth,
    )


def shell(title: str, content: str, models: list[str], current: str,
          depth: int) -> str:
    return (
        "<!doctype html>\n"
        '<html lang="en"><head>\n'
        '<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        f"<title>{title}</title>\n"
        f"<style>{TOKENS}{PAGE_CSS}{HEADER_CSS}</style>\n"
        f"<script>{THEME_JS}</script>\n"
        "</head><body>\n"
        f'<div class="wrap">{header_html(models, current, depth)}{content}</div>\n'
        "</body></html>\n"
    )


def inject_into_report(report: str, models: list[str]) -> str:
    """Add the shared header (and the theme script it needs) to the report.

    The report is hand-maintained and self-contained; it is not rewritten, only
    wrapped — so a future edit to it cannot be clobbered by this script.
    """
    if "</style>" not in report:
        raise SystemExit("study_report.html has no </style>: cannot inject the header")
    report = report.replace("</style>", HEADER_CSS + "</style>", 1)

    anchor = '<div class="viz-root">'
    if anchor not in report:
        raise SystemExit(f"study_report.html has no {anchor}: cannot place the header")
    header = (f"<script>{THEME_JS}</script>\n"
              f'<div class="wrap">{header_html(models, "index", 0)}</div>\n')
    return report.replace(anchor, header + anchor, 1)


def main() -> None:
    ap = argparse.ArgumentParser(description="Build the GitHub Pages site")
    ap.add_argument("--out", default="_site", help="output directory (default: _site)")
    args = ap.parse_args()
    out = ROOT / args.out
    if out.exists():
        shutil.rmtree(out)
    (out / "models").mkdir(parents=True)
    (out / "cards").mkdir(parents=True)

    found = sorted(p.stem for p in CARDS.glob("*.md") if p.stem != "comparison")
    models = [m for m in PREFERRED_ORDER if m in found]
    models += [m for m in found if m not in PREFERRED_ORDER]
    if not models:
        raise SystemExit("no model cards found in cards/ — run 'uv run model_card.py' first")

    # 1. the report, with the header injected, as the landing page
    report = (CARDS / "study_report.html").read_text(encoding="utf-8")
    (out / "index.html").write_text(inject_into_report(report, models), encoding="utf-8")
    # kept at its original path so links to cards/study_report.html still resolve
    (out / "cards" / "study_report.html").write_text(report, encoding="utf-8")

    # 2. the comparison and one page per model
    pages = [("comparison", CARDS / "comparison.md")]
    pages += [(m, CARDS / f"{m}.md") for m in models]
    for key, path in pages:
        html = render_card(path.read_text(encoding="utf-8"), models, key,
                           title=key, depth=1)
        (out / "models" / f"{key}.html").write_text(html, encoding="utf-8")

    # 3. the per-run blob, so every figure on the site stays traceable
    shutil.copy2(CARDS / "study_data.json", out / "cards" / "study_data.json")
    (out / ".nojekyll").touch()

    total = sum(p.stat().st_size for p in out.rglob("*") if p.is_file())
    print(f"{out}  {len(pages) + 1} pages, {total / 1024:.0f} KB")
    for p in sorted(out.rglob("*.html")):
        print(f"  {p.relative_to(out).as_posix():36} {p.stat().st_size / 1024:6.1f} KB")


if __name__ == "__main__":
    main()
