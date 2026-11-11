# Independent review, scope S5: Theorem 5, both directions, from (K) alone.
# Part 1 uses undetermined FUNCTIONS of r, so the coefficient identities are universal
# (no degree ansatz).  Part 2 rebuilds (P,Q) in the v-chart from random integer (U,V,beta)
# and checks the defect identity and the membership conditions.
# Run: python3 review_s5_reduction.py
import random
import sympy as sp

r, v, w, a, b = sp.symbols('r v w a b')
kap = -a*b
th = lambda f: r*sp.diff(f, r)

print('Part 1: universal coefficient identities')
# (1a) v-chart, general form of Theorem 5
A2, A1, A0, B1, B0 = [sp.Function(n)(r) for n in ('A2', 'A1', 'A0', 'B1', 'B0')]
P = a*r*v**3 + A2*v**2 + A1*v + A0
Q = b*r*v**2 + B1*v + B0
J = sp.expand(sp.diff(P, r)*sp.diff(Q, v) - sp.diff(P, v)*sp.diff(Q, r) - kap*(r*v**4 + v**2 - 1))
c = sp.Poly(J, v)
print(' v^4 coefficient zero:', sp.simplify(c.coeff_monomial(v**4)) == 0)
e3 = a*(B1 - 3*th(B1)) + 2*b*(th(A2) - A2)
print(' v^3 coefficient = a(1-3theta)B1 + 2b(theta-1)A2:', sp.simplify(c.coeff_monomial(v**3) - e3) == 0)
# r-expansion of the v^3 equation with B1 = b10 + b11 r + ..., A2 = a20 + a21 r + ...
b10, b11, b12, a20, a21, a22 = sp.symbols('b10 b11 b12 a20 a21 a22')
B1s = b10 + b11*r + b12*r**2; A2s = a20 + a21*r + a22*r**2
e3s = sp.Poly(sp.expand(a*(B1s - 3*th(B1s)) + 2*b*(th(A2s) - A2s)), r)
print(' v^3 equation, coefficients of r^0, r^1:', e3s.coeff_monomial(1), ',', e3s.coeff_monomial(r),
      ' (so B1(0)=0 forces A2(0)=0, and B1\'(0)=0 always)')

# (1b) w-chart: Q without linear term
At2, At1, At0, C0, be = [sp.Function(n)(r) for n in ('At2', 'At1', 'At0', 'C0', 'beta')]
Pw = a*r*w**3 + At2*w**2 + At1*w + At0
Qw = b*r*w**2 + C0
jw = r*(w - be)**4 + (w - be)**2 - 1
Jw = sp.Poly(sp.expand(sp.diff(Pw, r)*sp.diff(Qw, w) - sp.diff(Pw, w)*sp.diff(Qw, r) - kap*jw), w)
E3 = 2*b*(th(At2) - At2) - 4*a*b*r*be
E2 = b*(2*th(At1) - At1) - 3*a*r*sp.diff(C0, r) + a*b*(6*r*be**2 + 1)
E1 = 2*b*r*sp.diff(At0, r) - 2*At2*sp.diff(C0, r) - a*b*(4*r*be**3 + 2*be)
E0 = -At1*sp.diff(C0, r) + a*b*(r*be**4 + be**2 - 1)
for k, E in ((4, 0), (3, E3), (2, E2), (1, E1), (0, E0)):
    print(' w^%d coefficient as derived by hand:' % k, sp.simplify(Jw.coeff_monomial(w**k) - E) == 0)
U, V = sp.Function('U')(r), sp.Function('V')(r)
subsUV = {At1: a*U, sp.diff(C0, r): -b*V}
dI = U*V - (1 - be**2 - r*be**4)
dII = 2*r*sp.diff(U, r) - U + 3*r*V + 6*r*be**2 + 1
print(' w^0 equation = a b * defect(I):', sp.simplify(E0.subs(sp.diff(C0, r), -b*V).subs(At1, a*U) - a*b*dI) == 0)
print(' w^2 equation = a b * defect(II):',
      sp.simplify(E2.subs(sp.diff(C0, r), -b*V).subs(At1, a*U).doit() - a*b*dII) == 0)
# the shift v -> w = v + beta: Q = b r v^2 + 2 b r beta v + (C0 + b r beta^2)
print(' shift: b r (v+beta)^2 + C0 has linear coefficient 2 b r beta:',
      sp.expand(sp.Poly(sp.expand((b*r*w**2 + C0).subs(w, v + be)), v).coeff_monomial(v) - 2*b*r*be) == 0)
# elimination of V: (III)
g = r*be**2; Kk = U - g
Vsol = sp.solve(dII, V)[0]
lhs = 3*r*(dI.subs(V, Vsol))
III = 3*(Kk**2 - Kk - r) - 2*U*sp.diff(r*U - r, r)
print(' 3 r * defect(I) with V from (II) equals (III):', sp.simplify(lhs - III) == 0)

print('Part 2: random integer instances, v-chart, degrees n = 1..4')
random.seed(20261111)
x = sp.Symbol('x')
ok = True
for n in (1, 2, 3, 4):
    for trial in range(3):
        ri = lambda: random.randint(-5, 5)
        beta = sum(ri()*r**i for i in range(1, n + 1))
        Up = sum(ri()*r**i for i in range(0, 2*n + 2))          # NOT assumed to satisfy U(0)=1
        Vp = sum(ri()*r**i for i in range(0, 2*n + 1))
        av, bv, al1, c00, a00 = [random.choice([-3, -2, -1, 1, 2, 3]) for _ in range(5)]
        # (theta-1) At2 = 2 a r beta : coefficientwise
        At2p = al1*r + sum(sp.Rational(2*av, k - 1)*beta.coeff(r, k - 1)*r**k for k in range(3, n + 2)) \
            + (2*av*beta.coeff(r, 1)*r**2 if n >= 1 else 0)
        assert sp.expand(th(At2p) - At2p - 2*av*r*beta) == 0
        C0p = c00 - bv*sp.integrate(Vp, r)
        A0der = sp.cancel((At2p*sp.diff(C0p, r) + av*bv*beta*(2*r*beta**2 + 1))/(bv*r))
        assert sp.denom(A0der) == 1
        A0p = a00 + sp.integrate(sp.expand(A0der), r)
        Pp = sp.expand((av*r*w**3 + At2p*w**2 + av*Up*w + A0p).subs(w, v + beta))
        Qp = sp.expand((bv*r*w**2 + C0p).subs(w, v + beta))
        Jp = sp.expand(sp.diff(Pp, r)*sp.diff(Qp, v) - sp.diff(Pp, v)*sp.diff(Qp, r) + av*bv*(r*v**4 + v**2 - 1))
        dIp = sp.expand(Up*Vp - (1 - beta**2 - r*beta**4))
        dIIp = sp.expand(2*r*sp.diff(Up, r) - Up + 3*r*Vp + 6*r*beta**2 + 1)
        ok = ok and sp.expand(Jp - av*bv*(dIp + dIIp*(v + beta)**2)) == 0
        # shape in the v-chart
        Pc = sp.Poly(Pp, v); Qc = sp.Poly(Qp, v)
        ok = ok and Pc.coeff_monomial(v**3) == av*r and Qc.coeff_monomial(v**2) == bv*r
        ok = ok and Pc.coeff_monomial(v**2).subs(r, 0) == 0 and Qc.coeff_monomial(v).subs(r, 0) == 0
        ok = ok and sp.expand(Pc.coeff_monomial(v) .subs(r, 0) - av*Up.subs(r, 0)) == 0
print(' J_(r,v)(P,Q) - kappa j0 = a b (dI + dII (v+beta)^2) on 12 random instances, and')
print(' A3 = a r, B2 = b r, A2(0) = B1(0) = 0, A1(0) = a U(0):', ok)

print('Part 3: degree bookkeeping')
# leading coefficients: beta ~ c r^n, U ~ u r^(2n+1), V ~ vv r^(2n)
n, cc, u, vv = sp.symbols('n c u vv')
lead_I = u*vv + cc**4                       # r^(4n+1)
lead_II = (4*n + 1)*u + 3*vv + 6*cc**2      # r^(2n+1)
# would the r^(2n+1) terms of B0 = C0 + b r beta^2 cancel?  C0 ~ -b vv/(2n+1) r^(2n+1)
cancel = vv - (2*n + 1)*cc**2
sol = sp.solve([lead_I, lead_II, cancel], [u, vv, n], dict=True)
print(' leading-term system plus cancellation in B0: solutions (u, vv, n) =', sol,
      ' (only n = -1 and n = -2/3: no cancellation for n >= 1, so deg B0 = 2 deg beta + 1)')
