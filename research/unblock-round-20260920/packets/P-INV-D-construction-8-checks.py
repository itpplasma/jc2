#!/usr/bin/env python3
"""INV-D-construction-8 controls:
(A) d_P, d_Q are commuting p-nilpotent derivations of B when J in k^* (instances);
(B) independent cross-check of det M by a second implementation (sympy Matrix det);
(C) exponent formula det M = J^(p^2(p-1)/2) on random non-Keller pairs;
(D) explicit d_ij with x = sum d_ij^p P^i Q^j for a char-p Keller NON-automorphism.
"""
import random
from sympy import symbols, Poly, expand, diff, GF, Matrix, simplify
from sympy.polys.rings import ring
from sympy.polys.domains import GF as GFdom
import importlib.util, sys, os
spec = importlib.util.spec_from_file_location(
    "det8", os.path.join(os.path.dirname(os.path.abspath(__file__)),
                         "P-INV-D-construction-8-det.py"))
det8 = importlib.util.module_from_spec(spec); spec.loader.exec_module(det8)

x, y = symbols('x y')


def red(f, p):
    return Poly(f, x, y, modulus=p).as_expr() if expand(f) != 0 else 0


def dP_dQ(P, Q, p):
    """Return the two derivations as (a,b) coefficient pairs a*d/dx + b*d/dy, mod p.
    Requires J in F_p^*."""
    J = expand(diff(P, x) * diff(Q, y) - diff(P, y) * diff(Q, x))
    Jp = Poly(J, x, y, modulus=p)
    assert Jp.is_ground, f"J not constant: {J}"
    c = int(Jp.TC()) % p
    assert c != 0
    cinv = pow(c, p - 2, p) if p > 2 else 1
    dPx, dPy = cinv * diff(Q, y), -cinv * diff(Q, x)
    dQx, dQy = -cinv * diff(P, y), cinv * diff(P, x)
    return (dPx, dPy), (dQx, dQy)


def apply_der(D, f, p):
    a, b = D
    return red(a * diff(f, x) + b * diff(f, y), p)


def checkA(name, P, Q, p):
    D, E = dP_dQ(P, Q, p)
    ok = {"D(P)=1": red(apply_der(D, P, p) - 1, p) == 0,
          "D(Q)=0": red(apply_der(D, Q, p), p) == 0,
          "E(P)=0": red(apply_der(E, P, p), p) == 0,
          "E(Q)=1": red(apply_der(E, Q, p) - 1, p) == 0}
    for f in (x, y):
        u = apply_der(D, apply_der(E, f, p), p)
        v = apply_der(E, apply_der(D, f, p), p)
        ok[f"[D,E]({f})=0"] = red(u - v, p) == 0
        g = f
        for _ in range(p):
            g = apply_der(D, g, p)
        ok[f"D^p({f})=0"] = red(g, p) == 0
        g = f
        for _ in range(p):
            g = apply_der(E, g, p)
        ok[f"E^p({f})=0"] = red(g, p) == 0
    print(f"(A) [{name}] p={p}: " + ("ALL TRUE" if all(ok.values()) else str(ok)))


def det_independent(P, Q, p):
    """Second implementation: build the matrix over F_p with X,Y as symbols and
    use sympy's Matrix.det (Bareiss in sympy), then reduce mod p."""
    X, Y = symbols('X Y')
    Pp = Poly(P, x, y, modulus=p); Qp = Poly(Q, x, y, modulus=p)
    n = p * p
    rows = [(i, j) for i in range(p) for j in range(p)]
    cols = {(a, b): k for k, (a, b) in enumerate([(a, b) for a in range(p) for b in range(p)])}
    M = [[0] * n for _ in range(n)]
    for r, (i, j) in enumerate(rows):
        f = (Pp ** i) * (Qp ** j)
        for (e, g), c in f.terms():
            cc = int(c) % p
            if cc:
                a, b = e % p, g % p
                M[r][cols[(a, b)]] += cc * X ** ((e - a) // p) * Y ** ((g - b) // p)
    d = Matrix(M).det()
    return Poly(expand(d), X, Y, modulus=p).as_expr()


def checkBC(name, P, Q, p):
    R, X, Y = ring("X,Y", GFdom(p))
    d1 = det8.bareiss_det(det8.build_matrix(P, Q, p, R, X, Y), R)
    Xs, Ys = symbols('X Y')
    d1e = Poly(sum(int(c) * Xs ** m[0] * Ys ** m[1] for m, c in zip(d1.monoms(), d1.coeffs()))
               if d1 != R.zero else 0, Xs, Ys, modulus=p).as_expr()
    d2 = det_independent(P, Q, p)
    J = expand(diff(P, x) * diff(Q, y) - diff(P, y) * diff(Q, x))
    m = p * p * (p - 1) // 2
    t = det8.frob_power(J, m, p, R, X, Y)
    te = Poly(sum(int(c) * Xs ** mm[0] * Ys ** mm[1] for mm, c in zip(t.monoms(), t.coeffs()))
              if t is not None and t != R.zero else 0, Xs, Ys, modulus=p).as_expr()
    agree = Poly(expand(d1e - d2), Xs, Ys, modulus=p).as_expr() == 0
    formula = Poly(expand(d1e - te), Xs, Ys, modulus=p).as_expr() == 0
    print(f"(B/C) [{name}] p={p}  impl1==impl2: {agree}   det==J^{m}: {formula}   det={d1e}")


def checkD(P, Q, p, target=None):
    """Solve target = sum_{i,j<p} c_ij P^i Q^j with c_ij in B^p = F_p[x^p,y^p],
    then d_ij = c_ij^(1/p).  Linear algebra over F_p in bounded degree."""
    if target is None:
        target = x
    from sympy import Matrix as Mx
    Pp = Poly(P, x, y, modulus=p); Qp = Poly(Q, x, y, modulus=p)
    dmax = max(Poly(P, x, y).total_degree(), Poly(Q, x, y).total_degree())
    N = p * dmax + 6          # degree bound for the c_ij's arguments
    basis = [(a, b) for a in range(0, N + 1) for b in range(0, N + 1)]
    cols, colidx = [], []
    for i in range(p):
        for j in range(p):
            f = (Pp ** i) * (Qp ** j)
            for (a, b) in basis:
                cols.append((i, j, a, b, f))
    # build linear system over F_p: unknown coefficient u_{ij,a,b} for
    # (x^p)^a (y^p)^b P^i Q^j
    terms = {}
    for k, (i, j, a, b, f) in enumerate(cols):
        for (e, g), c in f.terms():
            key = (e + p * a, g + p * b)
            terms.setdefault(key, {})[k] = (terms.setdefault(key, {}).get(k, 0) + int(c)) % p
    tgt = Poly(target, x, y, modulus=p)
    rhs_keys = set(terms.keys()) | set(tgt.monoms())
    rhs_keys = sorted(rhs_keys)
    A = Mx(len(rhs_keys), len(cols), lambda r, c: terms.get(rhs_keys[r], {}).get(c, 0))
    bvec = Mx(len(rhs_keys), 1, lambda r, c: dict(zip(tgt.monoms(), [int(z) % p for z in tgt.coeffs()])).get(rhs_keys[r], 0))
    from sympy.matrices.normalforms import smith_normal_form  # unused, kept explicit
    Ag = A.applyfunc(lambda z: z % p)
    sol = gf_solve(Ag, bvec, p)
    if sol is None:
        print(f"(D) no solution found within degree bound N={N}")
        return
    out = {}
    for k, (i, j, a, b, f) in enumerate(cols):
        v = sol[k] % p
        if v:
            out.setdefault((i, j), []).append((v, a, b))
    print(f"(D) p={p}  P={P}  Q={Q}   target={target}")
    for (i, j), lst in sorted(out.items()):
        cij = " + ".join(f"{v}*x**{p*a}*y**{p*b}" for v, a, b in lst)
        dij = " + ".join(f"{pow(v, pow(p, 0), p)}*x**{a}*y**{b}" for v, a, b in lst)
        print(f"    c_{i}{j} = {cij}      d_{i}{j} = ({dij})   [c=d^p]")
    # verify
    chk = Poly(0, x, y, modulus=p)
    for (i, j), lst in out.items():
        cpoly = Poly(sum(v * x ** (p * a) * y ** (p * b) for v, a, b in lst), x, y, modulus=p)
        chk = chk + cpoly * (Pp ** i) * (Qp ** j)
    print(f"    verification sum == target : {(chk - tgt).is_zero}")


def gf_solve(A, b, p):
    """Gaussian elimination over F_p; returns one solution or None."""
    m, n = A.shape
    M = [[int(A[r, c]) % p for c in range(n)] + [int(b[r, 0]) % p] for r in range(m)]
    piv = []
    r = 0
    for c in range(n):
        pr = None
        for rr in range(r, m):
            if M[rr][c] % p:
                pr = rr; break
        if pr is None:
            continue
        M[r], M[pr] = M[pr], M[r]
        inv = pow(M[r][c], p - 2, p)
        M[r] = [(v * inv) % p for v in M[r]]
        for rr in range(m):
            if rr != r and M[rr][c] % p:
                f = M[rr][c]
                M[rr] = [(M[rr][k] - f * M[r][k]) % p for k in range(n + 1)]
        piv.append(c); r += 1
        if r == m:
            break
    for rr in range(r, m):
        if all(v % p == 0 for v in M[rr][:n]) and M[rr][n] % p:
            return None
    sol = [0] * n
    for i, c in enumerate(piv):
        sol[c] = M[i][n] % p
    return sol


if __name__ == "__main__":
    print("== (A) derivation facts ==")
    checkA("identity", x, y, 3)
    checkA("shear (x,y+x^4)", x, y + x**4, 3)
    checkA("char-p Keller non-aut (x+x^3,y)", x + x**3, y, 3)
    checkA("triangular (x+y^2, y)", x + y**2, y, 5)
    print("\n== (B/C) independent det cross-check and exponent formula ==")
    random.seed(11)
    cases = [("(x^2+y, y^2)", x**2 + y, y**2), ("(x+y^2, x*y)", x + y**2, x * y),
             ("(x^2+x*y, y^3)", x**2 + x * y, y**3), ("(x*y+x, y+x^2)", x * y + x, y + x**2)]
    for nm, P, Q in cases:
        for p in (2, 3):
            checkBC(nm, P, Q, p)
    for nm, P, Q in cases[:2]:
        checkBC(nm, P, Q, 5)
    print("\n== (D) explicit d_ij: char-p Keller NON-automorphism ==")
    checkD(x + x**3, y, 3, target=x)
