"""Numerical/symbolic identities quoted in result.md sections 3 (Lemmas 4, 6, 8) checked with sympy."""
import sympy as sp
m, s = sp.symbols('m s', positive=True)
r = (3*m - 1)/m
sig = lambda a, e: (2 - (1 + r)*a)/((1 + r)*m*e - 1)
print('sigma for a=-2m, e=3:', sp.simplify(sig(-2*m, 3)), '; binom(3m,2)*sigma - 3m^2 =', sp.simplify(3*m*(3*m - 1)/2*sig(-2*m, 3) - 3*m**2))
print('Lemma 6 with mu=6m: 3m(2+2m) - 2*3m^2 - 6m =', sp.expand(3*m*(2 + 2*m) - 2*3*m**2 - 6*m))
print('Lemma 4.2: Delta at w=(rho,sig) on the arc =', sp.expand((7*m + 7*(3*m - 1))*sp.Symbol('rho') - sp.Symbol('rho') - 2*sp.Symbol('sg') + 2*sp.Symbol('rho')))
# Lemma 8: the split bound B(s*) for every split of e_C = 3 (and e_C = 1, 2) into positive parts; slope > 0 and B(sigma_C) = binom(m e_C,2) sigma_C
ok_slope = ok_eq = True
for mm in range(2, 8):
    rr = sp.Rational(3*mm - 1, mm)
    for eC, aC in [(3, -2*mm), (2, -2*mm + 3), (1, -2*mm + 7)]:
        for parts in [p for p in sp.utilities.iterables.partitions(eC) ]:
            es = [k for k, v in parts.items() for _ in range(v)]
            if len(es) < 2: continue
            sgC = (2 - (1 + rr)*aC)/((1 + rr)*mm*eC - 1)
            B = lambda st: mm**2*sum(es[i]*es[j] for i in range(len(es)) for j in range(i + 1, len(es)))*st + \
                sum(sp.binomial(mm*e, 2)*(2 - (1 + rr)*(aC + mm*(eC - e)*st))/((1 + rr)*mm*e - 1) for e in es)
            st = sp.Symbol('st'); slope = sp.diff(B(st), st)
            ok_slope &= bool(slope > 0); ok_eq &= sp.simplify(B(sgC) - sp.binomial(mm*eC, 2)*sgC) == 0
print('Lemma 8 for m=2..7, e_C<=3, all splits: slope > 0:', ok_slope, '; bound equals binom(m e_C,2) sigma_C at s*=sigma_C:', ok_eq)
# Theorem 8 region: only (-2d,3d) has (1,1)-weight d, and a+3k <= 7m with equality only there (Q); same for P
for mm in range(2, 8):
    for d, v in [(mm, 2*mm), (3*mm - 1, 2*(3*mm - 1))]:
        pts = [(a, k) for a in range(-2*d, v + 1) for k in range(0, 4*d) if (3*mm - 1)*a + 2*mm*k <= v]
        top = [p for p in pts if p[0] + p[1] >= d]
        face = [p for p in pts if p[0] + 3*p[1] >= sp.Rational(7, 1)*d*(1 if d == mm else 1)]
        assert top == [(-2*d, 3*d)] and max(p[0] + 3*p[1] for p in pts) == 7*d and face == [(-2*d, 3*d)], (mm, d, top, face)
print('Theorem 8 regions m=2..7: unique point of (1,1)-weight d and of (1,3)-weight 7d is (-2d,3d): True')
