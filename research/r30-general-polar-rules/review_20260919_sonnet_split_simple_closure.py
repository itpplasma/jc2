"""Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field.

Independent verification of R30_Q3_SPLIT_SIMPLE_CLOSURE's decisive step:
gcd_Q[T](U,V,W) = T^32, hence any legal (A,T) common zero of G67,G68,G78,G69
forces T=0, contradicting T!=0. This node does not use msolve at all -- its
emptiness argument is a plain resultant/gcd elimination, so the check here
is different in kind from the msolve cross-checks used for the other two
[4,2] nodes.

Method, deliberately NOT sympy's `gcd` a second time: extract the checker's
own reconstructed U,V,W (already fingerprinted: deg/valuation (546,32),
(578,37), (571,40)), then confirm gcd(U,V,W)=T^32 EXACTLY by (a) exact
polynomial division showing T^32 divides each of U,V,W with zero remainder,
and (b) evaluating the three quotients U/T^32, V/T^32, W/T^32 at T=0 and
checking they do not all vanish there (which would mean T also divides
every quotient, contradicting maximality of the power 32). This is a
direct division-and-evaluation argument, not another gcd-algorithm call,
and is independently cross-checked with Singular's own `gcd` as a second
CAS engine.

Run: python3 review_20260919_sonnet_split_simple_closure.py
"""
import contextlib
import io
import runpy
import subprocess
import tempfile
from pathlib import Path

import sympy as sp

HERE = Path(__file__).resolve().parent
CHECKER = HERE / "check_four_two_split_simple_closure.py"

T = sp.symbols('T')


def load_checker_namespace():
    cap = io.StringIO()
    with contextlib.redirect_stdout(cap):
        ns = runpy.run_path(str(CHECKER))
    return ns, cap.getvalue()


def divides_exactly(poly, power):
    q, r = sp.div(poly.as_expr(), T**power, T)
    return sp.expand(r) == 0, sp.Poly(q, T, domain=sp.QQ)


def singular_gcd_equals_Tpow(u, v, w, power):
    """Ask Singular itself (not text parsing, since this Singular build
    prints T^32 as the bare token 'T32') whether gcd(U,V,W), normalized
    monic, equals T^power exactly."""
    script = f"""ring r=0,(T),dp;
poly U={str(sp.expand(u)).replace('**', '^')};
poly V={str(sp.expand(v)).replace('**', '^')};
poly W={str(sp.expand(w)).replace('**', '^')};
poly g=gcd(gcd(U,V),W);
poly gm=g/leadcoef(g);
poly target=T^{power};
poly gdiff=gm-target;
gdiff==0;
quit;
"""
    with tempfile.NamedTemporaryFile('w', suffix='.sing', delete=False) as fh:
        fh.write(script)
        path = fh.name
    try:
        out = subprocess.run(["Singular", "-q", path], capture_output=True,
                              text=True, timeout=120)
    finally:
        Path(path).unlink(missing_ok=True)
    tail = [ln.strip() for ln in out.stdout.strip().splitlines() if ln.strip()]
    return (tail[-1] if tail else None), out.stdout, out.stderr


if __name__ == '__main__':
    ns, log = load_checker_namespace()
    assert 'PASS R30 [4,2] split-simple closure' in log
    U, V, W = ns['U'], ns['V'], ns['W']
    print("Checker replay (via import):", "PASS" if 'PASS' in log else "?")
    print("Fingerprints: deg(U),ord(U)=", (U.degree(), min(m[0] for m in U.monoms())))
    print("              deg(V),ord(V)=", (V.degree(), min(m[0] for m in V.monoms())))
    print("              deg(W),ord(W)=", (W.degree(), min(m[0] for m in W.monoms())))

    okU, qU = divides_exactly(U, 32)
    okV, qV = divides_exactly(V, 32)
    okW, qW = divides_exactly(W, 32)
    print("\nT^32 divides U exactly (zero remainder):", okU)
    print("T^32 divides V exactly (zero remainder):", okV)
    print("T^32 divides W exactly (zero remainder):", okW)

    qU0, qV0, qW0 = qU.eval(T, 0), qV.eval(T, 0), qW.eval(T, 0)
    print("\nquotients at T=0 (must NOT be all zero, else gcd > T^32):")
    print("  U/T^32 (0) is zero:", qU0 == 0, " (nonzero, value omitted: "
          f"{len(str(qU0))} digits)" if qU0 != 0 else "")
    print("  V/T^32 (0) =", qV0)
    print("  W/T^32 (0) =", qW0)
    not_all_zero = not (qU0 == 0 and qV0 == 0 and qW0 == 0)
    print("  not all zero:", not_all_zero)

    verdict, sout, serr = singular_gcd_equals_Tpow(
        U.as_expr(), V.as_expr(), W.as_expr(), 32)
    singular_matches = (verdict == '1')
    print("\nSingular (independent CAS engine): monic(gcd(U,V,W)) == T^32 ?",
          verdict, "->", singular_matches)
    if not singular_matches:
        print(sout[-1500:], serr[-500:])

    overall = okU and okV and okW and not_all_zero and singular_matches
    print("\nOVERALL:", "PASS" if overall else "FAIL")
