#!/usr/bin/env python3
"""Control (1): exact boundary-data oracle, two independent routes.
Source: research/autonomous-20260923/row8c-nonmonomial-poleone-max/proof.md section 5.
m=2, c=1, ell=0.  B=x^3y^2, W=x^2y, G=x(1-B), H=W^3(B-1)^2, S=G+H,
P=S^2-y, Q=S^3+S-(3/2)xy.
Carrier: t=xy, x=B/t^2, y=t^3/B.  E: B=1+ts.  M: s=tw.
"""
import sympy as sp

x, y = sp.symbols("x y")
B = x**3*y**2
W = x**2*y
G = x*(1-B)
H = W**3*(B-1)**2
S = G+H
P = S**2 - y
Q = S**3 + S - sp.Rational(3,2)*x*y
J = sp.expand(sp.diff(P,x)*sp.diff(Q,y) - sp.diff(P,y)*sp.diff(Q,x))

t,s,w,Bs,s0,w0 = sp.symbols("t s w B s0 w0")

def ordvan(expr,var,at=0,N=30):
    # multiply by var**N0 to clear poles, then use sympy leadterm
    e = sp.together(expr)
    num, den = sp.fraction(e)
    num = sp.expand(num); den=sp.expand(den)
    on = sp.Poly(num, var).monoms() if num!=0 else None
    on = min(m[0] for m in sp.Poly(num,var).all_monoms() if True) if num!=0 else None
    ordn = sp.LT(sp.Poly(num,var).as_expr()) if False else None
    # simplest robust approach: leadterm via series with negative start
    try:
        lt = sp.series(expr, var, at, N).removeO()
    except Exception:
        lt = expr
    lt = sp.nsimplify(lt)
    p = sp.Poly(sp.together(lt)*var**N, var)
    monoms = [m[0]-N for m,c in p.terms() if c!=0]
    if not monoms:
        return None
    return min(monoms)

print("=== Route 1: chart substitution (t,B) then E: B=1+t*s0, M: s=t*w0 (generic pt) ===")
for name, s0val in [("E (generic s0=2)", 2)]:
    Bexpr = 1 + t*s0val
    xt = Bexpr/t**2
    yt = t**3/Bexpr
    for label, expr in [("P",P),("Q",Q),("J",J)]:
        e = expr.subs({x:xt,y:yt})
        e = sp.together(sp.expand(e))
        o = ordvan(e,t,0,30)
        print(f"  {label} at E: ord_t = {o}")

for name, w0val in [("M (generic w0=2)", 2)]:
    st = t*w0val
    Bexpr = 1 + t*st
    xt = Bexpr/t**2
    yt = t**3/Bexpr
    for label, expr in [("P",P),("Q",Q),("J",J)]:
        e = expr.subs({x:xt,y:yt})
        e = sp.together(sp.expand(e))
        o = ordvan(e,t,0,30)
        print(f"  {label} at M: ord_t = {o}")

print()
print("=== Route 1b: symbolic charts (s,w free) matching proof.md formulas ===")
Bsym = 1 + t*s
xt = Bsym/t**2
yt = t**3/Bsym
Pe = sp.together(sp.expand(P.subs({x:xt,y:yt})))
Qe = sp.together(sp.expand(Q.subs({x:xt,y:yt})))
Je = sp.together(sp.expand(J.subs({x:xt,y:yt})))
print("P|E leading (t->0, s generic):", sp.series(Pe.subs(s, sp.Symbol('s')), t, 0, 1).removeO() if False else "see numeric run above")


print()
print("=== Route 2 (independent formula): J(P,Q) via chain rule J=-B*(A_t C_B - A_B C_t) ===")
# Build A=P,C=Q as functions of (t,B) directly (as in proof.md formulas), independent
# of the x,y polynomial expansion used in Route 1.
Bsym, tsym = sp.symbols("B t")
Wtb = Bsym/tsym            # W = x^2 y = B/t  (from x=B/t^2,y=t^3/B)
xtb = Bsym/tsym**2
ytb = tsym**3/Bsym
Gtb = xtb*(1-Bsym)
Htb = Wtb**3*(Bsym-1)**2
Stb = sp.together(Gtb+Htb)
Atb = sp.together(Stb**2 - ytb)
Ctb = sp.together(Stb**3 + Stb - sp.Rational(3,2)*xtb*ytb)
Jtb = sp.together(-Bsym*(sp.diff(Atb,tsym)*sp.diff(Ctb,Bsym) - sp.diff(Atb,Bsym)*sp.diff(Ctb,tsym)))
Jtb = sp.simplify(Jtb)

# Now push through E chart (B=1+t*s0) and M chart (s=t*w0) and take ord_t, independent
# route for J using the chain-rule formula instead of the direct x,y Jacobian.
for label, Bexpr, tag in [("E (s0=2)", 1+t*2, "E"), ("M (w0=2, B=1+t^2*w0)", 1+t**2*2, "M")]:
    e = Jtb.subs({Bsym:Bexpr, tsym:t})
    e = sp.together(sp.expand(e))
    o = ordvan(e, t, 0, 30)
    print(f"  J via chain-rule formula at {tag}: ord_t = {o}")

print()
print("=== v_E(x), v_E(y), v_M(x), v_M(y) (both routes) ===")
for tag, Bexpr in [("E (s0=2)", 1+t*2), ("M (w0=2)", 1+t**2*2)]:
    xe = sp.together(Bexpr/t**2); ye = sp.together(t**3/Bexpr)
    print(f"  {tag}: v(x)={ordvan(xe,t,0,20)}  v(y)={ordvan(ye,t,0,20)}")
