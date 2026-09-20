"""V-S10 independent check A: recompute R by Groebner elimination (not sympy
resultant), and test T1(ii) deg_x R(b;.) = |F^{-1}(b)| by a sweep over b,
recording whether J vanishes somewhere on the fibre."""
import sympy as sp
x, y, U, V = sp.symbols('x y U V')

def sigma_apply(P, Q, M):
    a,b,c,d = M
    s = {x: a*x+b*y, y: c*x+d*y}
    return sp.expand(P.subs(s, simultaneous=True)), sp.expand(Q.subs(s, simultaneous=True))

def R_via_groebner(P, Q):
    """Generator of (P-U,Q-V) cap C(U,V)[x], scaled to C[U,V][x]."""
    G = sp.groebner([sp.expand(P-U), sp.expand(Q-V)], y, x, order='lex',
                    domain=sp.QQ.frac_field(U, V))
    elim = [g for g in G.exprs if not g.has(y)]
    assert len(elim) >= 1, G.exprs
    g = sp.Poly(sp.together(elim[-1]), x)
    # clear denominators in U,V
    num = sp.Poly(sp.numer(sp.together(sp.expand(g.as_expr()))), x)
    cont, prim = sp.Poly(num, x, U, V).primitive()
    return sp.Poly(prim.as_expr(), x)

def R_via_resultant(P, Q):
    return sp.Poly(sp.expand(sp.resultant(sp.Poly(P-U, y), sp.Poly(Q-V, y), y)), x)

CASES = [
    ("F_2 (x,xy^2+y)", x, x*y**2+y),
    ("F_3 (x,xy^3+y)", x, x*y**3+y),
    ("(x,y^2)",        x, y**2),
    ("(x,y^3+xy)",     x, y**3+x*y),
    ("(x,x^2y^3+2xy^2+y)", x, x**2*y**3+2*x*y**2+y),
    ("shear (x,y+x^3)", x, y+x**3),
]
SIGS = [((1,2,3,7), "sigma_packet"), ((1,1,0,1), "sigma_alt=(x+y,y)")]

print("== A1: R from Groebner elimination vs sympy resultant (up to C(U,V)^* scalar) ==")
for nm, P, Q in CASES:
    for M, sn in SIGS:
        Ps, Qs = sigma_apply(P, Q, M)
        Rr = R_via_resultant(Ps, Qs)
        try:
            Rg = R_via_groebner(Ps, Qs)
        except Exception as e:
            print(f"  {nm:22s} {sn:16s} groebner FAILED {e}"); continue
        # compare up to a scalar in C(U,V): ratio of primitive parts
        pr = sp.Poly(Rr.as_expr(), x, U, V).primitive()[1]
        pg = sp.Poly(Rg.as_expr(), x, U, V).primitive()[1]
        same = sp.simplify(sp.expand(pr.as_expr()*sp.LC(sp.Poly(pg.as_expr(),x))
                                     - pg.as_expr()*sp.LC(sp.Poly(pr.as_expr(),x)))) == 0
        print(f"  {nm:22s} {sn:16s} deg_x res={Rr.degree()} deg_x groebner={Rg.degree()} "
              f"proportional={same}")
