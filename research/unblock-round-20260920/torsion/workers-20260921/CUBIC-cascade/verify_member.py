"""Verify the uniform theorem's steps on an explicit member (f, g, N, constants):
  (1) J(A,B) in C[u]\\{0} for B = cascade(N) with the given constants (or a given B);
  (2) W = max(3 deg f, 2 deg g); weights wt(u)=6, wt(Z)=W; top faces A0, B0;
  (3) J(A0,B0) = c u^m, c != 0;  (4) Res_Z(A0,B0) = rho u^(N W/2), rho != 0;
  (5) Res_Z(A-X,B-Y): leading u-coefficient is rho (a nonzero constant), degree N W/2.
Also runs mutation controls when asked (wrong integration constant -> J not in C[u])."""
import sys
from sympy import symbols, Poly, expand, resultant, factor, S, Rational, degree, diff
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from cascade import cascade, F, G, Z

u, X, Y = symbols('u X Y')


def build_B(N, f, g, cvals):
    b, R, consts, J = cascade(N, verbose=False)
    subs = {consts[k]: cvals.get(k, 0) for k in consts}
    B = Z**N + sum(b[k].subs(subs).subs({F: f, G: g}) * Z**k for k in range(N))
    Rval = expand((R.subs(subs)).subs({F: f, G: g}))
    return expand(B), Rval


def top_face(P, W):
    """weight-graded top part of P in C[Z,u], wt Z = W, wt u = 6."""
    PP = Poly(P, Z, u)
    wmax = max(W * i + 6 * j for (i, j), c in PP.terms())
    return sum(c * Z**i * u**j for (i, j), c in PP.terms() if W * i + 6 * j == wmax), wmax


def verify(name, N, f, g, cvals=None, B=None, expect_fail=False):
    f = expand(f); g = expand(g)
    A = Z**3 + f * Z + g
    if B is None:
        B, Rval = build_B(N, f, g, cvals or {})
        Rconst = Poly(Rval, u).degree() <= 0
    else:
        B = expand(B); Rconst = None
    J = expand(diff(A, Z) * diff(B, u) - diff(A, u) * diff(B, Z))
    Jin = (Poly(J, Z).degree() <= 0) and J != 0
    degf = Poly(f, u).degree() if f != 0 else -1
    degg = Poly(g, u).degree() if g != 0 else -1
    W = max(3 * degf, 2 * degg)
    A0, wA = top_face(A, W); B0, wB = top_face(B, W)
    J0 = expand(diff(A0, Z) * diff(B0, u) - diff(A0, u) * diff(B0, Z))
    J0mono = (J0 != 0) and (Poly(J0, Z, u).length() == 1) and Poly(J0, Z).degree() == 0
    R0 = expand(resultant(A0, B0, Z))
    R0mono = (R0 != 0) and Poly(R0, u).length() == 1 and Poly(R0, u).degree() == N * W // 2
    Rfull = Poly(expand(resultant(A - X, B - Y, Z)), u)
    lc = Rfull.LC()
    ok5 = (Rfull.degree() == N * W // 2) and (lc.free_symbols == set()) and lc != 0
    ok = Jin and J0mono and R0mono and ok5 and (Rconst in (True, None))
    print(f"[{name}] N={N} deg f={degf} deg g={degg} W={W} | R_N const={Rconst} J in C[u]\\0={Jin} "
          f"J(A0,B0)={factor(J0)} mono={J0mono} | Res(A0,B0)={factor(R0)} mono={R0mono} | "
          f"Res(A-X,B-Y): deg_u={Rfull.degree()} (NW/2={N*W//2}) lc={lc} | THEOREM STEPS OK={ok}")
    if expect_fail:
        print(f"   (expected failure control) J = {factor(J)}")
    return ok
