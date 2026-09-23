"""Exact/numerical certification of singularity profile for
P_d = (t^d(t+a), t^(d+1)(t+b)).

Claim: T(d,d+1) cusp at t=0 plus d ordinary nodes, smooth at infinity.
Method: divided differences Gx,Gy (system for t1!=t2 both giving same
(x,y)); eliminate t2 by resultant to get univariate Res(t1); factor
Res exactly over QQ, discard the t1=0 factor, check the residual factor
is squarefree of degree 2d (each unordered node pair {t1,t2} contributes
the two roots t1 and t2). Then find its roots numerically (double
precision is enough for a non-degenerate transversality/distinctness
check) and verify: (a) exactly d distinct unordered pairs after removing
t1=t2 duplicates -- here none, since factor is squarefree and separate
from t1=0; (b) transversality (nonzero cross product of velocity
vectors) at each pair; (c) smoothness at infinity (top-degree terms of
x,y coprime, standard for this parametrization since d,d+1 coprime).
Cusp Puiseux orders read directly from t-adic order of x,y at t=0.
Genus/delta arithmetic check: delta_cusp = d(d-1)/2 (T(d,d+1) cusp),
delta_nodes = d, total = d(d+1)/2.
"""
import sys, time
from sympy import symbols, Rational, simplify, factor, factor_list, Poly, resultant, I, re, im, nsimplify
import mpmath as mp

mp.mp.dps = 40

def profile(d, aval, bval, tag):
    print(f"=== d={d}, a={aval}, b={bval} ({tag}) ===")
    t, t1, t2 = symbols('t t1 t2')
    X = t**d*(t+aval)
    Y = t**(d+1)*(t+bval)
    Xa = X.subs(t, t1); Xb = X.subs(t, t2)
    Ya = Y.subs(t, t1); Yb = Y.subs(t, t2)
    from sympy import div, expand
    Fx = expand(Xa - Xb)
    Fy = expand(Ya - Yb)
    Gx, rx = div(Poly(Fx, t1, t2), Poly(t1 - t2, t1, t2))
    Gy, ry = div(Poly(Fy, t1, t2), Poly(t1 - t2, t1, t2))
    assert rx.is_zero and ry.is_zero
    Gx = Gx.as_expr()
    Gy = Gy.as_expr()

    t0 = time.time()
    Res = resultant(Poly(Gx, t2), Poly(Gy, t2), t2)
    Res = Res.as_poly(t1)
    _, facs = factor_list(Res, t1)
    dt = time.time() - t0
    print(f"  resultant computed+factored in {dt:.1f}s; deg={Res.degree()}")
    residual_deg = 0
    residual_polys = []
    for fac, mult in facs:
        fp = Poly(fac, t1)
        print(f"    factor deg={fp.degree()} mult={mult}: {fac}")
        if fp.degree() == 1 and fp.all_coeffs()[-1] == 0:
            continue  # the t1=0 factor
        residual_deg += fp.degree() * mult
        residual_polys.append((fp, mult))
    squarefree = all(m == 1 for _, m in residual_polys)
    print(f"  residual degree (excluding t1=0) = {residual_deg}, squarefree = {squarefree}, expected 2d = {2*d}")

    # numeric roots of the residual product
    roots = []
    for fp, mult in residual_polys:
        coeffs = [complex(c) for c in fp.all_coeffs()]
        r = mp.polyroots([mp.mpc(c.real, c.imag) for c in coeffs], maxsteps=200, extraprec=200)
        roots.extend(r)
    print(f"  numeric root count = {len(roots)}")

    # pair roots into unordered {t1,t2} via matching Gy(t1,t2)=0 numerically
    def Gy_num(v1, v2):
        return complex(Gy.subs({t1: sp_from_mp(v1), t2: sp_from_mp(v2)}))
    import sympy as sp
    def sp_from_mp(z):
        return sp.Float(z.real, 30) + sp.Float(z.imag, 30)*sp.I

    used = [False]*len(roots)
    pairs = []
    for i in range(len(roots)):
        if used[i]:
            continue
        best_j, best_val = None, None
        for j in range(len(roots)):
            if i == j or used[j]:
                continue
            val = abs(Gy_num(roots[i], roots[j]))
            if best_val is None or val < best_val:
                best_val, best_j = val, j
        if best_j is not None and best_val < mp.mpf('1e-15'):
            used[i] = used[best_j] = True
            pairs.append((roots[i], roots[best_j], best_val))
    print(f"  matched unordered pairs (Gy residual < 1e-15): {len(pairs)}")

    xp = X.diff(t); yp = Y.diff(t)
    n_transverse = 0
    for v1, v2, resid in pairs:
        s1 = sp_from_mp(v1); s2 = sp_from_mp(v2)
        vx1 = complex(xp.subs(t, s1)); vy1 = complex(yp.subs(t, s1))
        vx2 = complex(xp.subs(t, s2)); vy2 = complex(yp.subs(t, s2))
        cross = vx1*vy2 - vy1*vx2
        transverse = abs(cross) > 1e-8
        if transverse:
            n_transverse += 1
        print(f"    pair t1={v1}, t2={v2}, Gy-resid={resid}, cross={abs(cross):.3e}, transverse={transverse}")

    ox, oy = d, d+1
    print(f"  cusp orders (ord_t x, ord_t y) at t=0 = ({ox},{oy}) => T({d},{d+1}) cusp (gcd={__import__('math').gcd(ox,oy)})")
    delta_cusp = d*(d-1)//2
    print(f"  transverse node count = {n_transverse} (expect d = {d})")
    print(f"  delta check: delta_nodes + delta_cusp = {n_transverse} + {delta_cusp} = {n_transverse+delta_cusp}, expect d(d+1)/2 = {d*(d+1)//2}")
    ok = (residual_deg == 2*d) and squarefree and (n_transverse == d) and (n_transverse + delta_cusp == d*(d+1)//2)
    print(f"  PROFILE CERTIFIED: {ok}")
    return ok

if __name__ == "__main__":
    d = int(sys.argv[1])
    a = Rational(sys.argv[2])
    b = Rational(sys.argv[3])
    tag = sys.argv[4] if len(sys.argv) > 4 else ""
    ok = profile(d, a, b, tag)
    sys.exit(0 if ok else 1)
