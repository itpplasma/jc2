#!/usr/bin/env python3
"""Score a generation and write the packet for the next one. Not a JC2 proof."""
import json, sys
from collections import Counter
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import sympy as s, harness as h

def scored(path):
    out = []
    for i, c in enumerate(json.loads(Path(path).read_text())):
        try:
            v = h.from_repeated_root(c["p"], c["quartic"], c["b"], c["c"], c["d0"])
            r = h.score(v)
        except Exception:
            continue
        if r["ok"]:
            A = h.A.subs({p: s.Rational(v[str(p)]) for p in h.PARAMS})
            e = max(m for _, m in s.factor_list(s.Poly(A, h.u))[1])
            out.append((r["L"], e, c))
    out.sort(key=lambda t: t[0])
    return out

def main(gen_files, out_packet, gen_no):
    allr = []
    for f in gen_files:
        allr += scored(f)
    allr.sort(key=lambda t: t[0])
    best = allr[:6]
    dist = Counter(L for L, _, _ in allr)
    lines = [f"# Mutation packet: q=3 submersion search, generation {gen_no}", "",
        "## Objective", "Propose sources with NO affine critical points.",
        "Score L = number of affine critical points (exact, by Groebner basis).",
        "L = 24 is the reference sample. L = 0 is the goal. LOWER IS BETTER.", "",
        "## Construction (fixed)",
        "A0(u) = (u - p)^2 * (u^4 + q3 u^3 + q2 u^2 + q1 u + q0)",
        "B(u) = b0 + b1 u + b2 u^2 ;  D(u) = d0 - b2 u", "",
        "## Hard constraints",
        '- exact rationals as strings ("0", "-3", "5/2")',
        "- lam = b1 + d0 must be NONZERO",
        "- |numerator|, |denominator| <= 30", "",
        "## Your output",
        "JSON list of exactly 30 objects:",
        '{"p":"..","quartic":["q3","q2","q1","q0"],"b":["b0","b1","b2"],',
        ' "c":["c0","c1","c2"],"d0":".."}', "",
        f"## Results so far ({len(allr)} candidates scored)",
        f"L distribution: {dict(sorted(dist.items()))}", "",
        "Best so far (L, e = largest root multiplicity of the degree-six face):"]
    for L, e, c in best:
        lines.append(f'- L={L} e={e}  p={c["p"]} quartic={c["quartic"]} '
                     f'b={c["b"]} c={c["c"]} d0={c["d0"]}')
    lines += ["", "## Strategy",
        "Mean L falls as e rises. Push e higher AND explore whether b/c support",
        "patterns lower L independently of e. Recombine the best entries above:",
        "take the quartic of one and the b/c of another. Do not emit near-copies",
        "of the list above; at least half your candidates must differ",
        "structurally, not just by coefficient jitter."]
    Path(out_packet).write_text("\n".join(lines) + "\n")
    print(f"scored {len(allr)}  best L={allr[0][0]}  dist={dict(sorted(dist.items()))}")

if __name__ == "__main__":
    main(sys.argv[1:-2], sys.argv[-2], sys.argv[-1])
