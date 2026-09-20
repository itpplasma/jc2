"""S10 run 4: (a) R(P,Q;x) == 0 identically  (b) N = mu  (c) multiplicity lemma
ord_{x=x0} R(b;x) = #{fibre points over b with that x}, positive at points
where J != 0 and NEGATIVE at a critical value  (d) x-degree drop of R(b;.)
equals the missing weight mu - |F^{-1}(b)|."""
import sympy as sp, importlib.util
spec = importlib.util.spec_from_file_location("lib", "P-S10-x-resultant-lib.py")
lib = importlib.util.module_from_spec(spec); spec.loader.exec_module(lib)
x, y, U, V = lib.x, lib.y, lib.U, lib.V
SIG = (1, 2, 3, 7)

def fibre(P, Q, u0, v0):
    sols = sp.solve([sp.expand(P-u0), sp.expand(Q-v0)], [x, y], dict=True)
    out = []
    for s in sols:
        if x in s and y in s:
            out.append((sp.simplify(s[x]), sp.simplify(s[y])))
    return out

CASES = [
 ("identity",            x, y),
 ("shear (x,y+x^3)",     x, y+x**3),
 ("aut (x+y^2, ...)",    x+y**2, y+(x+y**2)**2),
 ("F_2 (x, xy^2+y)",     x, x*y**2+y),
 ("F_3 (x, xy^3+y)",     x, x*y**3+y),
 ("(x, y^2)",            x, y**2),
 ("(x, y^3+xy)",         x, y**3+x*y),
]
print('(a) R(P,Q;x) == 0 identically, and (b) N vs mu (mu by solving a fibre)')
for name, P, Q in CASES:
    Ps, Qs = lib.coords_change(P, Q, SIG)
    d = lib.resultant_data(Ps, Qs)
    ident = sp.expand(d['R'].subs({U: Ps, V: Qs}, simultaneous=True))
    u0, v0 = sp.Rational(5, 3), sp.Rational(-7, 2)
    fb = fibre(Ps, Qs, u0, v0)
    print('  %-22s N=%d  R(P,Q;x)=%s  |F^-1(5/3,-7/2)|=%d  distinct x: %d'
          % (name, d['N'], sp.simplify(ident), len(fb), len(set(p[0] for p in fb))))

print()
print('(c) multiplicity lemma.  ord_{x=x0} R(b;x) vs #fibre points with that x.')
def mult_test(name, P, Q, u0, v0):
    Ps, Qs = lib.coords_change(P, Q, SIG)
    d = lib.resultant_data(Ps, Qs)
    Rb = sp.Poly(sp.expand(d['R'].subs({U: u0, V: v0})), x)
    fb = fibre(Ps, Qs, u0, v0)
    Jv = [sp.simplify(lib.jac(Ps, Qs).subs({x: p[0], y: p[1]})) for p in fb]
    facs = sp.factor_list(Rb.as_expr())
    mults = sorted([m for f, m in facs[1] for _ in range(sp.degree(f, x))])
    cnt = {}
    for p in fb:
        cnt[sp.nsimplify(p[0])] = cnt.get(sp.nsimplify(p[0]), 0) + 1
    print('  %-30s b=(%s,%s)  deg_x R(b;.)=%d  |F^-1(b)|=%d' %
          (name, u0, v0, Rb.degree(), len(fb)))
    print('     factor multiplicities of R(b;x):', [(str(f), m) for f, m in facs[1]])
    print('     fibre points per x-value        :', list(cnt.values()),
          '   J at fibre points:', Jv)

mult_test('POS  (x,y^3+xy) generic b',      x, y**3+x*y, sp.Integer(1), sp.Integer(2))
mult_test('NEG  (x,y^2) at critical V=0',   x, y**2,     sp.Integer(3), sp.Integer(0))
mult_test('NEG  (x,y^3+xy) at cusp value',  x, y**3+x*y, sp.Integer(-3), sp.Integer(2))
mult_test('POS  F_3 generic b',             x, x*y**3+y, sp.Integer(1), sp.Integer(2))

print()
print('(d) x-degree drop on S_F: F_3, b=(0,V0) in S_F={U=0}')
Ps, Qs = lib.coords_change(x, x*y**3+y, SIG)
d = lib.resultant_data(Ps, Qs)
for v0 in [sp.Integer(1), sp.Integer(5)]:
    Rb = sp.Poly(sp.expand(d['R'].subs({U: 0, V: v0})), x)
    fb = fibre(Ps, Qs, sp.Integer(0), v0)
    print('   b=(0,%s): deg_x R(b;.)=%d  mu=%d  |F^-1(b)|=%d  drop=%d  missing=%d'
          % (v0, Rb.degree(), d['N'], len(fb), d['N']-Rb.degree(), d['N']-len(fb)))

print()
print('(e) x NOT primitive: F_2 in the GIVEN coordinates')
d0 = lib.resultant_data(x, x*y**2+y)
print('   R =', sp.factor(d0['R']), '  disc_x R =', d0['D'],
      '  -> R/R_0 = (minpoly)^2, disc vanishes identically')
