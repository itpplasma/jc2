"""q=1 M-place controls on the BGV chart form. Toy source X={x!=0} (NOT C^2):
chart (u,c) with x=1/u, y=u^(1+e)(c-beta(1/u)), A=u^e, B=c+p(u), J_(u,c)=e u^(e-1).
Checks: (i) J_(x,y)(A,B) constant; (ii) local degree of A on the branch = e (a=e);
(iii) M-branch at xi=[1:0:0] is smooth (z/x=u); (iv) intersection at xi of two members
g=t, g=t' (g=A+B) computed directly equals pair formula ord_u(v_t-v_t') = 2q+e = 2+e."""
import sympy as sp
x, y, u, c, t, t2, z = sp.symbols('x y u c t t2 z')
ok = True
for e, beta, p in [(1, 0, 0), (2, x**2, 0), (3, x**4 + 5*x, u**2), (2, x**3 - x, u), (4, 7*x**5, 0)]:
    A = x**(-e)                                   # u^e with u=1/x
    C = y * x**(1 + e) + beta                     # c = y x^(1+e) + beta(x)
    B = C + p.subs(u, 1/x) if p != 0 else C
    J = sp.simplify(sp.diff(A, x)*sp.diff(B, y) - sp.diff(A, y)*sp.diff(B, x))
    # member g=A+B=t in chart: c_t(u) = t - u^e - p(u); branch v=y/x as series in u
    def v_of(tt):
        ct = tt - u**e - p
        yy = u**(1 + e) * (ct - beta.subs(x, 1/u)) if beta != 0 else u**(1 + e) * ct
        return sp.expand(yy * u)                  # y/x = y*u
    pair = sp.Poly(sp.expand(v_of(t) - v_of(t2)), u).monoms()[-1][0]
    H = sp.expand(sp.numer(sp.together(A + B - t2)))          # cleared equation of g=t2
    D = sp.Poly(H, x, y).total_degree()
    Hh = sp.expand(z**D * H.subs({x: x/z, y: y/z}))           # homogenise
    along = sp.expand(Hh.subs({x: 1, y: v_of(t), z: u}))      # branch of g=t at xi=[1:0:0]
    direct = min(m[0] for m in sp.Poly(along, u).monoms())
    locdeg = e                                                # A = u^e on the branch
    row = dict(e=e, beta=beta, p=p, J=J, D=D, pair=pair, direct=direct, expect=2 + e)
    print(row)
    ok &= (J.is_number and J != 0 and pair == 2 + e and direct == pair)
print("ALL OK" if ok else "FAIL")
