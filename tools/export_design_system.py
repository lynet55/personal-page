#!/usr/bin/env python3
"""Export the report design system: brand book, tokens, live module previews and the kit.

    python tools/export_design_system.py --out /tmp/ds

Writes <out>/project/... in the layout of a Design System artifact:
  README.md, tokens.json, Control.md, ML.md       copied from design-system/
  components/<Module>/README.md + preview.html    one per basic module; previews run the real library
  components/Cover/preview.html                   copied from design-system/cover.html
  kit/                                            report.css, charts.js, template.html

Previews are built from posts/_design-system (the gallery post): each figure there becomes the preview
of one module, with its data inlined, so a preview is exactly what a report renders.
"""
import argparse
import html
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DS = ROOT / "design-system"
FONTS = ("https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,500;"
         "1,6..72,400&family=Source+Sans+3:ital,wght@0,400;0,500;0,600;1,400&display=swap")
MATHJAX = "https://cdn.jsdelivr.net/npm/mathjax@3.2.2/es5/tex-svg.js"

# figure id in the gallery post -> (module name, group, card height, subtitle)
MODULES = {
    "line": ("LineChart", "Charts", 560, "type: line · series from CSV, one highlighted"),
    "bars": ("BarChart", "Charts", 420, "type: bar · sorted horizontal bars, one highlighted"),
    "panels": ("GroupedBars", "Charts", 480, "type: vbar · small multiples, hatched series, shared legend"),
    "stack": ("SignalStack", "Diagrams", 420, "type: stack · blocks, named signals and shapes on every wire"),
    "pinhole": ("Scene3D", "Diagrams", 640, "type: scene · frames, cameras, rays; drag to rotate"),
    "tri": ("InteractiveGeometry", "Interactive", 700, "type: plane · formulas + sliders + live readouts"),
    "loop": ("BlockDiagram", "Diagrams", 470, "type: stack · control loop, junctions, feedback"),
    "flow": ("FlowDiagram", "Diagrams", 360, "type: stack · left-to-right pipeline"),
    "step": ("StepResponse", "Interactive", 620, "type: plane · step response, settling band, live metrics"),
    "vae": ("Autoencoder", "Diagrams", 520, "type: stack · tensors with shapes, highlighted bottleneck"),
    "latent": ("LatentSpace", "Interactive", 700, "type: plane · classes by mark, interpolation slider"),
}


def head(group, height, subtitle, extra_style=""):
    return (f'<!-- @dsCard group="{group}" height={height} subtitle="{html.escape(subtitle)}" -->\n'
            f'<link href="{FONTS}" rel="stylesheet">\n'
            '<link rel="stylesheet" href="../../kit/report.css">\n'
            '<style>html,body{background:var(--page)} body{padding:20px 24px} body::before,body::after{display:none}'
            ' .fig{margin:0} figcaption{margin-top:10px}' + extra_style + '</style>\n')


def tail():
    return ('<script src="../../kit/charts.js"></script>\n'
            f'<script src="{MATHJAX}" async></script>\n')


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", required=True, help="folder to write <out>/project/ into")
    a = ap.parse_args()
    out = Path(a.out) / "project"
    comp = out / "components"
    tmp = Path(tempfile.mkdtemp())
    subprocess.run([sys.executable, str(ROOT / "build.py"), str(ROOT / "posts" / "_design-system"), "--out", str(tmp)],
                   check=True, stdout=subprocess.DEVNULL)
    page = (tmp / "_design-system" / "index.html").read_text(encoding="utf-8")
    specs = json.loads(re.search(r'<script type="application/json" id="qr-specs">(.*?)</script>', page, re.S).group(1))
    defs = re.search(r'(<svg width="0" height="0".*?</svg>)', page, re.S).group(1)

    for fid, (name, group, height, sub) in MODULES.items():
        m = re.search(r'(<figure class="fig[^"]*" id="fig-%s">.*?</figure>)' % fid, page, re.S)
        if not m:
            sys.exit(f"figure {fid} missing from the gallery post")
        fig = m.group(1)
        d = comp / name
        d.mkdir(parents=True, exist_ok=True)
        spec_json = json.dumps({f"fig-{fid}": specs[f"fig-{fid}"]}, ensure_ascii=False).replace("</", "<\\/")
        (d / "preview.html").write_text(
            head(group, height, sub) + defs + "\n" + fig + "\n"
            + f'<script type="application/json" id="qr-specs">{spec_json}</script>\n' + tail(), encoding="utf-8")
        guide = DS / "modules" / f"{name}.md"
        shutil.copy(guide, d / "README.md")

    # text modules and the page shell, cut from the same built page
    table = re.search(r"(<table>.*?</table>)", page, re.S).group(1)
    eq = re.search(r'(<p>\s*\\\[.*?\\\]\s*</p>|<div class="math[^"]*">.*?</div>|<p>\$\$.*?\$\$</p>)', page, re.S)
    eq_html = eq.group(1) if eq else r"<p>\[\mathbf{M}\dot{\boldsymbol{\nu}} + \mathbf{C}(\boldsymbol{\nu})\boldsymbol{\nu} = \boldsymbol{\tau}\]</p>"
    stats = re.search(r'(<div class="stats">.*?\n</div>)', page, re.S).group(1)
    sol = re.search(r'(<p><strong>Problem\.</strong>.*?</details>)', page, re.S).group(1)
    for name, group, height, sub, body in [
        ("DataTable", "Text", 260, "Markdown pipe table → report table", f"<article>{table}</article>"),
        ("Equation", "Text", 160, "Display maths, LaTeX via MathJax", f"<article>{eq_html}</article>"),
        ("StatCallout", "Text", 200, "Up to three headline numbers", f"<article>{stats}</article>"),
        ("Solution", "Text", 200, "Worked answer folded under its problem", f"<article>{sol}</article>"),
    ]:
        d = comp / name
        d.mkdir(parents=True, exist_ok=True)
        (d / "preview.html").write_text(head(group, height, sub, " article{max-width:720px}") + body + "\n"
                                        + '<script type="application/json" id="qr-specs">{}</script>\n' + tail(),
                                        encoding="utf-8")
        shutil.copy(DS / "modules" / f"{name}.md", d / "README.md")

    d = comp / "ReportPage"
    d.mkdir(parents=True, exist_ok=True)
    shell = (DS / "modules" / "ReportPage.html").read_text(encoding="utf-8")
    (d / "preview.html").write_text(shell.replace("{{FONTS}}", FONTS).replace("{{MATHJAX}}", MATHJAX), encoding="utf-8")
    shutil.copy(DS / "modules" / "ReportPage.md", d / "README.md")

    (comp / "Cover").mkdir(parents=True, exist_ok=True)
    shutil.copy(DS / "cover.html", comp / "Cover" / "preview.html")
    for f in ("README.md", "tokens.json", "Control.md", "ML.md"):
        if (DS / f).exists():
            shutil.copy(DS / f, out / f)
    kit = out / "kit"
    kit.mkdir(parents=True, exist_ok=True)
    for f in ("theme/report.css", "theme/charts.js", "theme/template.html"):  # .py cannot be served by the artifact
        shutil.copy(ROOT / f, kit / Path(f).name)
    print("wrote", out)
    for p in sorted(out.rglob("*")):
        if p.is_file():
            print(f"  {p.relative_to(out)}  {p.stat().st_size / 1e3:.1f} kB")


if __name__ == "__main__":
    main()
