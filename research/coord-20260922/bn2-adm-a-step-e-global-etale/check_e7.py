"""bn2 Step-E controls at the source cusp-E7 divisor.

E7: x = L z^-2, y = L z^-3, L = 1 + z^7 s  (7th free divisor over the (2,3) cusp).
Route A (grading): f = sum_d z^-d f_d(L), f_d(L) = sum_{2i+3j=d} c_ij L^(i+j);
   v_E(f) = min over d, r with f_d^(r)(1) != 0 of (-d + 7 r).
Route B (numeric, independent): exact rational evaluation on the chart at two small
   z and a random s; v = log|f(z1)/f(z2)| / log(z1/z2), rounded.
Checks: (1) E7 data for (x,y); (2) control c7 = (x U^2, y U^3), U = 1 + c x (y^2-x^3)^2;
(3) random tame automorphisms: no component has v_E = -1, polar values in 2N u 3N.
"""
import random
from fractions import Fraction as Fr
import sympy as sp

x, y, z, s, L, mu = sp.symbols('x y z s L mu')
random.seed(20260923)


def vA(f):
    """Route A: weighted grading plus Taylor order at L=1."""
    P = sp.Poly(sp.expand(f), x, y)
    byd = {}
    for (i, j), c in P.terms():
        byd.setdefault(2 * i + 3 * j, 0)
        byd[2 * i + 3 * j] += c * L ** (i + j)
    best = None
    for d, fd in byd.items():
        g = sp.Poly(sp.expand(fd.subs(L, L + 1)), L)  # Taylor at L=1
        r = min(m[0] for m in g.monoms())
        val = -d + 7 * r
        best = val if best is None else min(best, val)
    return best


def vB(f, s0=Fr(3, 7)):
    """Route B: exact evaluation on the E7 chart, slope in z (z1/z2 = 1/10)."""
    import math
    fl = sp.lambdify((x, y), f, 'sympy')
    vals = []
    for zz in (Fr(1, 10**6), Fr(1, 10**7)):
        Lz = 1 + zz**7 * s0
        v = sp.Rational(fl(sp.Rational(Lz / zz**2), sp.Rational(Lz / zz**3)))
        vals.append(Fr(int(v.p), int(v.q)))
    r = abs(vals[1] / vals[0])  # ~ 10^-v
    return -round(math.log10(r.numerator) - math.log10(r.denominator))


def chart(f):
    return sp.expand(f.subs({x: L * z**-2, y: L * z**-3}).subs(L, 1 + z**7 * s))


# (1) E7 data for the automorphism control (P,Q)=(x,y)
print('E7 v_E(x),v_E(y) A:', vA(x), vA(y), ' B:', vB(x), vB(y))
# a(E)=1+ord_E(dx^dy): dx^dy = det d(x,y)/d(z,s) dz^ds
X = (1 + z**7 * s) * z**-2
Y = (1 + z**7 * s) * z**-3
jac = sp.factor(sp.diff(X, z) * sp.diff(Y, s) - sp.diff(X, s) * sp.diff(Y, z))
print('E7 dx^dy / dz^ds =', jac, '-> a(E)=2 iff this has z-order 1')
lam = sp.simplify((Y**2 / X**3))
print('E7 lambda=y^2/x^3 =', lam, ' sigma=z*y/x =', sp.simplify(z * Y / X))

# (2) control c7
c = sp.Rational(-4)  # zeros of 1+c s^2 at s=+-1/2
h = x * (y**2 - x**3) ** 2
U = 1 + c * h
P = x * U**2
Q = y * U**3
J = sp.expand(sp.diff(P, x) * sp.diff(Q, y) - sp.diff(P, y) * sp.diff(Q, x))
print('c7 J - U^4(1+15 c h) == 0:', sp.expand(J - U**4 * (1 + 15 * c * h)) == 0)
print('c7 v_E(P),v_E(Q),v_E(J) A:', vA(P), vA(Q), vA(J), ' B:', vB(P), vB(Q), vB(J))
print('c7 v_E(h)=', vA(h), vB(h), ' v_E(x(y^2-x^3)) =', vA(x * (y**2 - x**3)),
      vB(x * (y**2 - x**3)))
# leading coefficients on E (sigma and lambda)
Uc = chart(U)
print('c7 U|E =', sp.expand(Uc.subs(z, 0)))
# M = free blowup at p=(z=0,s=1/2): s = 1/2 + z*mu
def vM(f):
    g = sp.expand(chart(f).subs(s, sp.Rational(1, 2) + z * mu))
    num, den = sp.fraction(sp.together(g))
    on = min(m[0] for m in sp.Poly(sp.expand(num), z, mu).monoms())
    od = min(m[0] for m in sp.Poly(sp.expand(den), z, mu).monoms())
    return on - od, g
for name, f in (('P', P), ('Q', Q), ('J', J)):
    o, g = vM(f)
    lead = sp.factor(sp.expand(g * z**(-o)).subs(z, 0)) if name != 'J' else ''
    print('c7 v_M(%s) = %d' % (name, o), ' restriction:', lead)

# (3) Lemma N sample: components of random tame automorphisms (Jung words)
def rpoly(var, dmax):
    d = random.randint(1, dmax)
    return sum(sp.Rational(random.randint(-5, 5), random.randint(1, 4)) * var**k
               for k in range(0, d + 1)) + sp.Rational(random.choice([-2, -1, 1, 3])) * var**d


vals, bad, agree = set(), 0, 0
ntests = 0
for trial in range(24):
    f, g = x, y
    nsteps = random.randint(1, 3)
    for st in range(nsteps):
        a, b = random.choice([1, 2, -1]), random.choice([1, -3, 2])
        if st % 2 == 0:
            f, g = sp.expand(a * g + rpoly(f, 3 if nsteps < 3 else 2).subs(f, f)), f
        else:
            g = sp.expand(b * g + rpoly(x, 2).subs(x, f))
    # random affine change on the output side
    al = sp.Rational(random.randint(1, 5), random.randint(1, 3))
    comps = [sp.expand(f), sp.expand(g), sp.expand(f + al * g)]
    for comp in comps:
        if sp.Poly(comp, x, y).total_degree() > 40:
            continue
        a_, b_ = vA(comp), vB(comp)
        ntests += 1
        agree += (a_ == b_)
        vals.add(a_)
        if a_ == -1 or not (a_ % 2 == 0 or a_ % 3 == 0):
            bad += 1
            print('BAD', comp)
print('tame sample: %d coordinates, routes agree %d, bad %d' % (ntests, agree, bad))
print('observed v_E values of coordinates:', sorted(vals))
