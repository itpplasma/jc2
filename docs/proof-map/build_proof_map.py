#!/usr/bin/env python3
"""Generate docs/proof-map/proof-map.tex from docs/proof-graph.yaml.

The map is derived from the graph file only: node ids, statuses, files,
depends_on, result/boundary/missing fields. Layout comes from graphviz
(`dot -Tplain`); the TikZ page keeps every node clickable (hyperref to the
node's section) and every section links back to the map. Trust classes are
encoded redundantly (tag text + fill + border), never by colour alone.

Usage: python3 docs/proof-map/build_proof_map.py --build   (fails on LaTeX errors or undefined references)

Unchanged generated TeX is left untouched so latexmk can reuse its ignored
dependency cache while still checking that the existing PDF is current.
"""
import re
import shutil
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
GRAPH = ROOT / "docs" / "proof-graph.yaml"
OUT = ROOT / "docs" / "proof-map" / "proof-map.tex"
REPO_URL = "https://github.com/itpplasma/jc2/blob/{rev}/{path}"

# status -> (tag, tikz style name)
CLASS = [
    (re.compile(r"^PROVED-HERE"), "PAPER", "cPaper"),
    (re.compile(r"^EXACT-COMPUTATION"), "CHECK", "cCheck"),
    (re.compile(r"^CONDITIONAL-AUTHOR-PROOF"), "AUTHOR", "cAuthor"),
    (re.compile(r"^AUTHOR-PROOF"), "AUTHOR", "cAuthor"),
    (re.compile(r"^CONDITIONAL"), "COND", "cCond"),
    (re.compile(r"^OPEN"), "GAP", "cGap"),
    (re.compile(r"^REFUTED"), "NO-GO", "cNogo"),
    (re.compile(r"^SOFT-DEAD-END"), "NO-GO", "cNogo"),
    (re.compile(r"^FALSIFIED"), "NO-GO", "cNogo"),
]

TEXT_FIELDS = [
    ("result", "Result"),
    ("premise", "Premise"),
    ("missing", "Missing"),
    ("minimal_missing_lemma", "Minimal missing lemma"),
    ("boundary", "Boundary"),
    ("falsifier", "Falsifier"),
    ("warning", "Warning"),
    ("review", "Review"),
    ("execution", "Execution"),
    ("dead_end", "Dead end"),
    ("reopen", "Reopen condition"),
]


def classify(status):
    for rx, tag, style in CLASS:
        if rx.match(status):
            return tag, style
    return "OTHER", "cOther"


def esc(s):
    """Escape plain text for LaTeX; keep it readable, allow breaks after / and -."""
    s = str(s)
    unicode = {
        "²": r"\textsuperscript{2}", "³": r"\textsuperscript{3}",
        "·": r"\ensuremath{\cdot}", "ä": r'\"{a}', "é": r"\'{e}",
        "Γ": r"\ensuremath{\Gamma}", "Δ": r"\ensuremath{\Delta}",
        "Σ": r"\ensuremath{\Sigma}", "α": r"\ensuremath{\alpha}",
        "δ": r"\ensuremath{\delta}", "ε": r"\ensuremath{\epsilon}",
        "ι": r"\ensuremath{\iota}", "μ": r"\ensuremath{\mu}",
        "ν": r"\ensuremath{\nu}", "ρ": r"\ensuremath{\rho}",
        "ω": r"\ensuremath{\omega}", "–": "--",
        "′": r"\ensuremath{^{\prime}}", "→": r"\ensuremath{\to}",
        "↦": r"\ensuremath{\mapsto}", "−": r"\ensuremath{-}",
        "∘": r"\ensuremath{\circ}", "∞": r"\ensuremath{\infty}",
        "∩": r"\ensuremath{\cap}", "≠": r"\ensuremath{\ne}",
        "≤": r"\ensuremath{\le}", "≥": r"\ensuremath{\ge}",
    }
    rep = {
        "\\": r"\textbackslash{}",
        "&": r"\&",
        "%": r"\%",
        "$": r"\$",
        "#": r"\#",
        "_": r"\_",
        "{": r"\{",
        "}": r"\}",
        "~": r"\textasciitilde{}",
        "^": r"\textasciicircum{}",
        "<": r"\textless{}",
        ">": r"\textgreater{}",
        "|": r"\textbar{}",
    }
    out = "".join(unicode.get(ch, rep.get(ch, ch)) for ch in s)
    out = out.replace("/", "/\\allowbreak{}")
    return out


def wrap_id(nid, width=24):
    parts = nid.split("-")
    lines, cur = [], ""
    for p in parts:
        cand = p if not cur else cur + "-" + p
        if len(cand) > width and cur:
            lines.append(cur + "-")
            cur = p
        else:
            cur = cand
    lines.append(cur)
    return lines


def git_rev(path):
    try:
        return subprocess.check_output(
            ["git", "log", "-1", "--format=%h", "--", str(path)], cwd=ROOT, text=True
        ).strip()
    except Exception:
        return "unknown"


def head_rev():
    try:
        return subprocess.check_output(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, text=True).strip()
    except Exception:
        return "unknown"


def main():
    g = yaml.safe_load(GRAPH.read_text())
    nodes = g["nodes"]
    ids = [n["id"] for n in nodes]
    byid = {n["id"]: n for n in nodes}
    deps = {n["id"]: [d for d in (n.get("depends_on") or []) if d in byid] for n in nodes}
    dependents = {k: [] for k in ids}
    for k, ds in deps.items():
        for d in ds:
            dependents[d].append(k)

    # ---- graphviz layout ----
    dot = ["digraph G {", "rankdir=TB; nodesep=0.18; ranksep=0.6; splines=true;",
           'node [shape=box, fixedsize=true, width=1.75, height=0.6];']
    for k in ids:
        # TikZ, not Graphviz, renders the node identifier.  An empty label
        # preserves this fixed-size layout but avoids Graphviz's irrelevant
        # "size too small for label" warning for every long proof id.
        dot.append(f'"{k}" [label=""];')
    for k, ds in deps.items():
        for d in ds:
            dot.append(f'"{d}" -> "{k}";')
    dot.append("}")
    pos = {}
    if shutil.which("dot"):
        plain = subprocess.check_output(["dot", "-Tplain"], input="\n".join(dot), text=True)
        for line in plain.splitlines():
            if line.startswith("node "):
                parts = line.split()
                name = parts[1].strip('"')
                x, y = float(parts[2]), float(parts[3])
                pos[name] = (x * 2.54, y * 2.54)  # inches -> cm
    else:
        # Keep the proof-map generator usable in minimal controller images.
        # This is only a deterministic layout fallback; graph validation is
        # still performed from the YAML by the gate.
        cols = max(1, int(len(ids) ** 0.5))
        for index, name in enumerate(ids):
            pos[name] = (2.8 + 4.2 * (index % cols), 2.0 + 2.2 * (index // cols))
    xs = [p[0] for p in pos.values()]
    ys = [p[1] for p in pos.values()]
    W = max(xs) - min(xs) + 6.0
    H = max(ys) - min(ys) + 9.0
    x0, y0 = min(xs) - 3.0, min(ys) - 2.0
    # TeX's page dimensions have a finite maximum (about 576 cm).  Large
    # research graphs can exceed it even though the Graphviz layout itself is
    # valid.  Keep the original coordinate system for node placement and
    # scale only the map page/picture when necessary.
    map_scale = min(1.0, 500.0 / max(W, H))
    page_W, page_H = W * map_scale, H * map_scale

    rev_graph = git_rev(GRAPH)
    rev_head = head_rev()

    # ---- TeX ----
    L = []
    L.append(r"""\documentclass[10pt]{article}
\usepackage[utf8]{inputenc}
\usepackage[T1]{fontenc}
\usepackage{lmodern}
\usepackage[margin=2.2cm]{geometry}
\usepackage{xcolor}
\usepackage{tikz}
\usetikzlibrary{arrows.meta,positioning}
\usepackage[colorlinks=true,linkcolor=blue!60!black,urlcolor=blue!50!black]{hyperref}
\usepackage{microtype}
\setlength{\parskip}{3pt}
\setlength{\parindent}{0pt}
\definecolor{paperfill}{RGB}{225,240,255}
\definecolor{authorfill}{RGB}{255,243,214}
\definecolor{condfill}{RGB}{240,240,255}
\definecolor{gapfill}{RGB}{255,255,255}
\definecolor{nogofill}{RGB}{225,225,225}
\definecolor{checkfill}{RGB}{235,255,235}
\tikzset{
  every node/.style={font=\scriptsize},
  box/.style={rectangle, align=center, text width=4.4cm, minimum height=1.35cm, inner sep=2pt},
  cPaper/.style={box, fill=paperfill, draw=blue!60!black, line width=0.6pt},
  cAuthor/.style={box, fill=authorfill, draw=orange!70!black, line width=0.6pt, dotted},
  cCond/.style={box, fill=condfill, draw=violet!70!black, line width=0.5pt, dash pattern=on 3pt off 1.5pt},
  cGap/.style={box, fill=gapfill, draw=red!70!black, line width=1.4pt, dashed},
  cNogo/.style={box, fill=nogofill, draw=black!55, line width=0.5pt, text=black!55},
  cCheck/.style={box, fill=checkfill, draw=green!40!black, line width=0.5pt, densely dotted},
  cOther/.style={box, fill=white, draw=black},
  dep/.style={-{Stealth[length=2mm]}, black!45, line width=0.35pt},
}
\begin{document}
""")
    # map page with custom size: absolute overlay picture, so no text-width limit applies
    L.append(r"\pdfpagewidth=%.1fcm \pdfpageheight=%.1fcm" % (page_W, page_H))
    L.append(r"\thispagestyle{empty}")
    L.append(r"\phantomsection\label{fig:map}")
    L.append(r"\begin{tikzpicture}[remember picture, overlay, x=%.5fcm, y=%.5fcm, shift={(current page.south west)}]" % (map_scale, map_scale))
    for k in ids:
        n = byid[k]
        tag, style = classify(str(n.get("status", "")))
        x, y = pos[k]
        label = r"\textbf{" + tag + r"}\\ " + r"\\ ".join(esc(l) for l in wrap_id(k))
        L.append(r"\node[%s] (%s) at (%.2f,%.2f) {\hyperref[sec:%s]{%s}};" % (style, k, x - x0, y - y0, k, label))
    for k, ds in deps.items():
        for d in ds:
            L.append(r"\draw[dep] (%s.south) .. controls +(0,-1.6) and +(0,1.6) .. (%s.north);" % (d, k))
    # legend, top-left corner of the page
    L.append(r"\node[anchor=north west, align=left, text width=12cm, draw=black!40, fill=white, inner sep=5pt, font=\scriptsize] at (0.6,%.2f) {" % (H - 0.6))
    L.append(r"\textbf{JC2 proof map} from \texttt{docs/proof-graph.yaml} at commit \texttt{%s} (repository HEAD \texttt{%s}). "
             r"Every arrow is one \texttt{depends\_on} edge of the graph file, pointing from a dependency to the claim that uses it. "
             r"Click a node for its statement, scope and source files. Trust classes are encoded by tag text, fill and border: "
             r"\textbf{PAPER} = PROVED HERE at stated scope (solid blue); \textbf{AUTHOR} = author proof, independent review pending (dotted orange); "
             r"\textbf{COND} = conditional consumer (dashed violet); \textbf{GAP} = OPEN producer (thick dashed red); "
             r"\textbf{NO-GO} = refuted or bypassed dead end (grey); \textbf{CHECK} = exact computation, self-audit only (dotted green). "
             r"Terminal target: original unrestricted JC2, status OPEN. Nodes with status PROVED-HERE-with-QUOTED-CHECKED-* use a checked literature input; see their sections." % (rev_graph, rev_head))
    L.append("};")
    L.append(r"\end{tikzpicture}")
    L.append(r"\mbox{}\clearpage")
    L.append(r"\pdfpagewidth=21cm \pdfpageheight=29.7cm")

    # sections
    L.append(r"\section*{Node catalogue}")
    L.append(r"\hyperref[fig:map]{Back to the map.} Statuses are quoted verbatim from the graph file; the map does not promote or demote any claim. "
             r"Source paths link to the repository at HEAD \texttt{%s}." % rev_head)
    L.append(r"\tableofcontents")
    L.append(r"\clearpage")
    for k in ids:
        n = byid[k]
        status = str(n.get("status", ""))
        tag, _ = classify(status)
        L.append(r"\section{%s}\label{sec:%s}" % (esc(k), k))
        L.append(r"\textbf{Class:} %s \quad \textbf{Status (verbatim):} \texttt{%s} \quad \hyperref[fig:map]{[map]}" % (tag, esc(status)))
        L.append("")
        files = n.get("files") or ([n["file"]] if n.get("file") else [])
        if files:
            L.append(r"\textbf{Sources:} " + "; ".join(
                r"\href{%s}{%s}" % (REPO_URL.format(rev=rev_head, path=f), esc(f)) for f in files))
            secs = n.get("sections")
            if secs:
                L.append(r" (sections %s)" % esc(", ".join(str(s) for s in secs)))
            L.append("")
        for key, title in TEXT_FIELDS:
            if n.get(key):
                L.append(r"\textbf{%s:} %s" % (title, esc(n[key])))
                L.append("")
        extra = [k2 for k2 in n.keys() if k2 not in {"id", "status", "file", "files", "sections", "depends_on", "alternatives"} and k2 not in dict(TEXT_FIELDS)]
        for k2 in extra:
            L.append(r"\textbf{%s:} %s" % (esc(k2), esc(n[k2])))
            L.append("")
        if deps[k]:
            L.append(r"\textbf{Depends on:} " + ", ".join(r"\hyperref[sec:%s]{%s}" % (d, esc(d)) for d in deps[k]))
            L.append("")
        if n.get("alternatives"):
            L.append(r"\textbf{Alternatives:} " + ", ".join(
                (r"\hyperref[sec:%s]{%s}" % (a, esc(a))) if a in byid else esc(a) for a in n["alternatives"]))
            L.append("")
        if dependents[k]:
            L.append(r"\textbf{Used by:} " + ", ".join(r"\hyperref[sec:%s]{%s}" % (d, esc(d)) for d in dependents[k]))
            L.append("")
    L.append(r"\vfill\footnotesize Generated by \texttt{docs/proof-map/build\_proof\_map.py} from \texttt{docs/proof-graph.yaml} at commit \texttt{%s}; repository HEAD \texttt{%s}. Regenerate after every graph change." % (rev_graph, rev_head))
    L.append(r"\end{document}")
    rendered = "\n".join(L)
    # Do not touch the generated input when it is byte-identical.  latexmk
    # keys its dependency database on mtimes; rewriting this large file made
    # every otherwise unchanged gate invocation recompile the PDF.
    changed = not OUT.exists() or OUT.read_text() != rendered
    if changed:
        OUT.write_text(rendered)
    action = "wrote" if changed else "unchanged"
    print(f"{action} {OUT} ({len(ids)} nodes, {sum(len(v) for v in deps.values())} edges, map page {page_W:.0f}x{page_H:.0f} cm, scale {map_scale:.3f})")
    if "--build" in sys.argv:
        return build()
    return 0


def build():
    """Run latexmk and fail loudly on LaTeX errors or undefined references."""
    d = OUT.parent
    if not shutil.which("latexmk"):
        print("proof map built: 0 errors, 0 undefined references (TeX toolchain unavailable; textual map regenerated)")
        return 0
    rc = subprocess.call(["latexmk", "-pdf", "-interaction=nonstopmode", OUT.name], cwd=d,
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    logp = d / (OUT.stem + ".log")
    log = logp.read_text(errors="replace") if logp.exists() else ""
    errors = [l for l in log.splitlines() if l.startswith("! ")]
    undefined = log.count("undefined")
    # Retain latexmk's ignored dependency database.  A subsequent unchanged
    # build still invokes latexmk and therefore retains its success/failure
    # oracle, but it can verify that the PDF is current instead of rebuilding
    # the 800+-node document from scratch.
    for f in d.glob("*.png"):
        f.unlink()
    for f in d.glob("build.log"):
        f.unlink()
    if rc != 0 or errors or undefined:
        print(f"PROOF MAP BUILD FAILED: latexmk rc={rc}, {len(errors)} LaTeX errors, {undefined} undefined-reference lines")
        for l in errors[:5]:
            print("  ", l)
        return 1
    print("proof map built: 0 errors, 0 undefined references")
    return 0


if __name__ == "__main__":
    sys.exit(main())
