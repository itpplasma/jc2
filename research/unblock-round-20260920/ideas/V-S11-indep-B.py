# Independent test of Lemma D, Thm 2 (N = ab - I_inf), Thm 3 and Lemma E
# on a FRESH Keller pair not used in the packet: P = x+(y+x^2)^3, Q = y+x^2  (deg 6,2).
# I_inf is computed by an INDEPENDENT method: multiplicity of z in Res_y(f_h,g_h)
# after a generic linear change of coordinates (never from N).
import sympy as sp
x, y, z, t = sp.symbols('x y z t')

def jac(P,Q): return sp.expand(sp.diff(P,x)*sp.diff(Q,y)-sp.diff(P,y)*sp.diff(Q,x))

def potential(P,Q,r,s):
    A = sp.expand(r*sp.diff(Q,y)*P - s*sp.diff(P,y)*Q)
    B = sp.expand(s*sp.diff(P,x)*Q - r*sp.diff(Q,x)*P)
    # S_x = -B , S_y = A-(r+s)x
    S = sp.integrate(-B, x)
    rem = sp.expand(A-(r+s)*x - sp.diff(S,y))
    S = sp.expand(S + sp.integrate(rem, y))
    assert sp.expand(sp.diff(S,x)+B)==0, "S_x wrong"
    assert sp.expand(sp.diff(S,y)-(A-(r+s)*x))==0, "S_y wrong -> no polynomial potential"
    return S,A,B

def in_ideal(f, gens):
    G = sp.groebner([sp.Poly(g,x,y) for g in gens], x, y, order='lex')
    return sp.simplify(G.reduce(sp.expand(f))[1]) == 0

def ideal_eq(g1,g2):
    return all(in_ideal(f,g2) for f in g1) and all(in_ideal(f,g1) for f in g2)

def Iinf(f,g):
    """sum of local intersection multiplicities on z=0 of the projective closures,
       via multiplicity of z in Res_y after a generic change moving [0:1:0] off."""
    df, dg = sp.Poly(f,x,y).total_degree(), sp.Poly(g,x,y).total_degree()
    # generic linear change
    c = {x: x+3*y, y: 5*x+7*y}   # invertible, generic enough; line at infinity preserved
    f2, g2 = sp.expand(f.subs(c,simultaneous=True)), sp.expand(g.subs(c,simultaneous=True))
    fh = sp.expand(sp.Poly(f2,x,y).homogenize(z).as_expr())
    gh = sp.expand(sp.Poly(g2,x,y).homogenize(z).as_expr())
    R = sp.Poly(sp.resultant(sp.Poly(fh,y), sp.Poly(gh,y)), x, z)
    assert R.total_degree()==df*dg or R.as_expr()==0, (R.total_degree(), df*dg)
    # multiplicity of z as a factor
    m = 0
    Re = R.as_expr()
    while sp.simplify(sp.expand(Re/z)).is_polynomial(x,z) and sp.expand(Re.subs(z,0))==0:
        Re = sp.cancel(Re/z); m += 1
    return m, df*dg

P = sp.expand(x+(y+x**2)**3); Q = sp.expand(y+x**2)
print("FRESH PAIR P =", P, "  Q =", Q, "  J =", jac(P,Q), " deg", sp.Poly(P,x,y).total_degree(), sp.Poly(Q,x,y).total_degree())
for (rv,sv) in [(2,3),(3,7),(3,1),(1,1)]:
    S,A,B = potential(P,Q,rv,sv)
    F = sp.expand(sp.diff(S,x)); G = sp.expand(sp.diff(S,y)+(rv+sv)*x)
    d4 = sp.expand(sp.diff(S,x,2)*sp.diff(S,y,2)-sp.diff(S,x,1,y,1)**2 - (rv+sv)*sp.diff(S,x,1,y,1) - rv*sv)
    print(f"  r={rv} s={sv}: deg F,G = {sp.Poly(F,x,y).total_degree()},{sp.Poly(G,x,y).total_degree()}",
          " (1) ideal eq:", ideal_eq([F,G],[P,Q]), " (4) in (P,Q):", in_ideal(d4,[P,Q]),
          " resonant r*b==s*a:", rv*2==sv*6)

def N_of(P,Q,a0,b0):
    G = sp.groebner([sp.Poly(P-a0,x,y), sp.Poly(Q-b0,x,y)], x, y, order='grevlex')
    if list(G.exprs)==[sp.Integer(1)]: return 0
    lead = [sp.Poly(g,x,y).LM(order='grevlex') for g in G.exprs]
    # count standard monomials
    cnt=0
    for i in range(0,40):
        for j in range(0,40):
            if not any(sp.Poly(x**i*y**j,x,y).LM(order='grevlex') for _ in [0]): pass
            m = sp.Poly(x**i*y**j,x,y)
            if not any(sp.div(sp.Poly(x**i*y**j,x,y), sp.Poly(sp.prod([x**e for e in [0]]),x,y))[1] for _ in []): pass
            div = False
            for g in G.exprs:
                lm = sp.Poly(g,x,y).monoms(order='grevlex')[0]
                if i>=lm[0] and j>=lm[1]: div=True; break
            if not div: cnt+=1
    return cnt

print("--- Theorem 2 test, raw pair, independent I_inf (resultant z-multiplicity) ---")
for (a0,b0) in [(0,0),(sp.Rational(1,3),2)]:
    N = N_of(P,Q,a0,b0)
    m, prod = Iinf(sp.expand(P-a0), sp.expand(Q-b0))
    print(f"  t=({a0},{b0}): N = {N}, deg*deg = {prod}, I_inf = {m}, ab-I_inf = {prod-m}  -> {'OK' if prod-m==N else 'FAIL'}")
print("--- Theorem 3 test, eigenfield pair r=2,s=3 and resonant r=3,s=1 ---")
for (rv,sv) in [(2,3),(3,1)]:
    S,A,B = potential(P,Q,rv,sv)
    F = sp.expand(sp.diff(S,x)); G = sp.expand(sp.diff(S,y)+(rv+sv)*x)
    N = N_of(P,Q,0,0)
    m, prod = Iinf(F,G)
    print(f"  r={rv},s={sv}: N={N}, dF*dG={prod}, I_inf={m}, diff={prod-m} -> {'OK' if prod-m==N else 'FAIL'}")
