#!/usr/bin/env python3
"""Independent replay used by the W12 review.

This is deliberately a review-side oracle, not an authoritative checker.  It
uses the packet's chain construction only to obtain the proposed generators;
the subgroup rank/index is recomputed by GAP/FGA through Sage.  The wedge and
the representative U_(3,10) membership checks are coded here independently.
"""

from __future__ import annotations

import ast
import itertools
import json
import math
import re
import subprocess
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parents[1]
CHAIN = HERE.parent / "R1-clean-chain"
DATA = HERE / "data"


def load_data(tag: str) -> dict:
    text = (DATA / f"{tag}_words.py").read_text()
    return ast.literal_eval(text.split("=", 1)[1].strip())


def ray_contains(z: complex, a: complex, b: complex, tol: float = 1e-8) -> bool:
    d = a - b
    if abs(d) == 0:
        return False
    q = (z - a) / d
    return abs(q.imag) < tol and q.real > 0


def point_segment_distance(p: complex, a: complex, b: complex) -> float:
    d = b - a
    if abs(d) == 0:
        return abs(p - a)
    t = ((p - a).conjugate() * d).real / (abs(d) ** 2)
    t = max(0.0, min(1.0, t))
    return abs(p - (a + t * d))


def check_wedge() -> None:
    d = json.loads((DATA / "N411s2_crit.json").read_text())
    cv = [complex(a, b) for a, b, _ in d["crit"]]
    x0 = 2000.0 + 5.0j
    spacing = min(abs(a - b) for a, b in itertools.permutations(cv, 2))
    margin = min(
        point_segment_distance(cv[a], x0, cv[b])
        for a, b in itertools.permutations(range(len(cv)), 2)
    )
    assert margin > 0
    assert not any(ray_contains(x0, cv[a], cv[b]) for a, b in itertools.permutations(range(len(cv)), 2))

    # The horizontal ray x=2000+t+5i is a path to infinity.  A wall ray can
    # obstruct it only when its intersection with Im(z)=5 has Re(z)>=2000.
    intersections = []
    for a, b in itertools.permutations(range(len(cv)), 2):
        direction = cv[a] - cv[b]
        if abs(direction.imag) < 1e-12:
            continue
        lam = (5.0 - cv[a].imag) / direction.imag
        if lam > 0:
            z = cv[a] + lam * direction
            if z.real >= 2000.0 - 1e-9:
                intersections.append((z.real, a, b))
    assert not intersections, intersections

    # Check the packet's claimed wedge inequalities, using the lower complex
    # cusp as the defining upper ray from the rightmost real node.
    apex = cv[6]
    lower_cusp = cv[11]
    slope = (apex - lower_cusp).imag / (apex - lower_cusp).real
    assert x0.real > apex.real and 0 < x0.imag < slope * (x0.real - apex.real)
    print(
        "WEDGE PASS: margin={:.12g}, spacing={:.12g}, ratio={:.12g}, "
        "no horizontal wall intersection beyond x=2000, slope={:.12g}".format(
            margin, spacing, margin / spacing, slope
        )
    )


def check_u310() -> None:
    import sympy as sp

    t, u, X = sp.symbols("t u X")
    p = t**3 - t**2 + t
    q = (
        540 * t**10
        - 40 * t**9
        + 360 * t**8
        + 540 * t**7
        + 180 * t**6
        + 864 * t**5
        - 945 * t**4
        + 1980 * t**3
        - 1350 * t**2
        + 1080 * t
    )
    n, s = sp.degree(p, t), sp.degree(q, t)
    N = (n - 1) * (s - 3) // 2
    pp, qp = sp.diff(p, t), sp.diff(q, t)
    assert math.gcd(n, s) == 1 and sp.rem(qp, pp, t) == 0
    assert sp.discriminant(pp, t) != 0
    ppp, qpp = sp.diff(pp, t), sp.diff(qp, t)
    assert sp.resultant(pp, ppp * sp.diff(qpp, t) - qpp * sp.diff(ppp, t), t) != 0
    A = sp.cancel((p - p.subs(t, u)) / (t - u))
    B = sp.cancel((q - q.subs(t, u)) / (t - u))
    R = sp.Poly(sp.resultant(A, B, u), t)
    quotient, remainder = sp.div(R, sp.Poly(pp, t) ** 2)
    assert remainder.is_zero and quotient.degree() == 2 * N
    assert sp.discriminant(quotient.as_expr(), t) != 0
    assert sp.degree(sp.gcd(quotient.as_expr(), pp), t) == 0
    cv = sp.resultant(pp, p - X, t)
    nv = sp.resultant(quotient.as_expr(), p - X, t)
    assert sp.discriminant(cv, X) != 0
    assert sp.resultant(cv, nv, X) != 0
    assert sp.degree(sp.sqf_part(nv), X) == N
    print("U(3,10) PASS: gcd/no-fold/U1/U2/U3/U4")


def fga_replay() -> None:
    # chain.py supplies the proposed chain generators; FGA is a separate
    # Stallings implementation and is the behavioral oracle for index.
    code = r'''
import sys
ROOT = %r
sys.path.insert(0, ROOT)
sys.path.insert(0, ROOT + "/../R1-clean-chain")
import chain
from sa_chain import load
from sage.interfaces.gap import gap
assert gap.eval('LoadPackage("fga");') == 'true'
def gapword(w):
    return '*'.join(f'f.{abs(a)}' + ('' if a > 0 else '^-1') for a in w) if w else 'One(f)'
for tag in %r:
    d = load(tag)
    n = d['n']
    bad = chain.bad_pieces(d)
    for j0 in (1, n):
        cfg = chain.chain_config(n, bad, j0)
        gens = ','.join(gapword(w) for w in cfg['gens'])
        gap.eval(f'f:=FreeGroup({n});; H:=Subgroup(f,[{gens}]);;')
        print(tag, j0, 'chain=', cfg['index'], 'fga_rank=', gap.eval('RankOfFreeGroup(H);'),
              'fga_index=', gap.eval('Index(f,H);'))
'''
    tags = ["N37_dirtyA", "N49_dirtyA", "N411s2_wedgefar", "N310s5_lean_in"]
    source = code % (str(HERE), tags)
    result = subprocess.run(
        ["sage", "-c", "import sys; exec(sys.stdin.read())"],
        input=source,
        text=True,
        capture_output=True,
        check=True,
    )
    print(result.stdout, end="")
    expected = {
        "N37_dirtyA": "infinity",
        "N49_dirtyA": "infinity",
        "N411s2_wedgefar": "infinity",
        "N310s5_lean_in": "1",
    }
    for tag, verdict in expected.items():
        lines = [line for line in result.stdout.splitlines() if line.startswith(tag + " ")]
        assert len(lines) == 2, (tag, lines)
        assert all(f"fga_index= {verdict}" in line for line in lines), (tag, lines)


def main() -> None:
    check_wedge()
    check_u310()
    fga_replay()
    print("W12 independent oracle: PASS")


if __name__ == "__main__":
    main()
