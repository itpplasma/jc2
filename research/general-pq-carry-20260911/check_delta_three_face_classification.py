#!/usr/bin/env python3
"""Exact controls for the Delta=3 face classification; no repository writes.

Prediction, recorded first in candidate.md: ten K=1 types, three K=2 types;
delta need not be odd. These checks are behavioral oracles, not a proof of
unrestricted JC2 or realization by a Keller pair. Run with python3 -B.
"""
from functools import reduce
from math import gcd
import sys
import sympy as s

u, x, y = s.symbols('u x y')
a, b, c, d, e, z, C, p = s.symbols('a b c d e z C p')
R = s.Rational
passed = 0
failed = 0


def check(name, condition):
    global passed, failed
    if bool(condition):
        passed += 1
        print('PASS', name)
    else:
        failed += 1
        print('FAIL', name)


def zero(name, expression):
    check(name, s.cancel(s.expand(expression)) == 0)


def residual(f, aa, levels, total):
    return s.cancel(u*s.diff(f, u) +
                    (aa + sum(bb*u/(u-cc) for cc, bb in levels))*f-total)


# General symbolic families. f=-3*p*phi, total=3/K.
f1 = (u**3-R(3, 2)*c*u**2+C)/(u**2*(u-c))
f2 = (u**3-3*c*u**2+3*c**2*u+C)/(u*(u-c)**2)
f3 = (u**3-R(3, 2)*(c+d)*u**2+3*c*d*u+C)/(u*(u-c)*(u-d))
zero('K1-I full arbitrary-constant family', residual(f1, 2, [(c, 1)], 3))
zero('K1-II full arbitrary-constant family', residual(f2, 1, [(c, 2)], 3))
zero('K1-III full arbitrary-constant family', residual(f3, 1, [(c, 1), (d, 1)], 3))

d4 = -(2-b)*c/(1+b)
f4 = (u-c)*(u-d4)/u**2
zero('K1-IV symbolic level ratio', residual(f4, 2, [(c, b), (d4, 1-b)], 3))
c5 = ((2-b)*d+(1+b)*e)/3
f5 = (u-d)*(u-e)/(u*(u-c5))
zero('K1-V symbolic weighted level relation', residual(f5, 1, [(c5, 1), (d, b), (e, 1-b)], 3))
c6 = a*d/3
f6 = (u-d)/(u-c6)
zero('K1-VI symbolic level ratio', residual(f6, a, [(c6, 1), (d, 2-a)], 3))

# Independent polynomial coefficient identities encode the exact equations
# for the four quadratic families; the numerical ODE solver below does not
# use these equations.
N = (u-d)*(u-z)
transfer = u*s.diff(N, u)+a*N+(1-a)*u*(u-z)-3*(u-c)**2
zero('K1-VII two exact coefficient equations',
     transfer-((6*c-2*z-(1+a)*d)*u+a*d*z-3*c**2))
N = (u-d)*(u-e)
transfer = u*s.diff(N, u)+a*N+b*u*(u-e)+(1-a-b)*u*(u-d)-3*(u-c)**2
zero('K1-VIII two exact coefficient equations',
     transfer-((6*c-(2-b)*d-(1+a+b)*e)*u+a*d*e-3*c**2))
N = (u-e)*(u-z)
transfer = u*s.diff(N, u)+a*N+(1-a)*u*(u-z)-3*(u-c)*(u-d)
zero('K1-IX two exact coefficient equations',
     transfer-((3*(c+d)-2*z-(1+a)*e)*u+a*e*z-3*c*d))
N = (u-e)*(u-z)
transfer = u*s.diff(N, u)+a*N+b*u*(u-z)+(1-a-b)*u*(u-e)-3*(u-c)*(u-d)
zero('K1-X two exact coefficient equations',
     transfer-((3*(c+d)-(2-b)*e-(1+a+b)*z)*u+a*e*z-3*c*d))
zero('K2-A symbolic origin-pole family', residual((u-c)/u, 1, [(c, R(1, 2))], R(3, 2)))
zero('K2-B symbolic nonzero-pole family', residual((u-3*c)/(u-c), R(1, 2), [(c, 1)], R(3, 2)))
cC = 2*a*d/3
zero('K2-C symbolic two-level family', residual((u-d)/(u-cC), a,
     [(cC, 1), (d, R(1, 2)-a)], R(3, 2)))


def rational_solver(aa, levels, total):
    """Solve the COMPLETE permitted-pole ansatz, independently of type tables."""
    aa = s.sympify(aa)
    den = u**int(aa) if aa.is_integer and aa > 0 else s.Integer(1)
    for cc, bb in levels:
        bb = s.sympify(bb)
        if bb.is_integer and bb > 0:
            den *= (u-cc)**int(bb)
    den = s.expand(den)
    degree = s.degree(den, u)
    if degree == 0:
        return None if residual(s.Integer(1), aa, levels, total) != 0 else (s.Integer(1), 0)
    variables = s.symbols('v0:'+str(degree))
    numerator = u**degree+sum(variables[j]*u**j for j in range(degree))
    expr = residual(numerator/den, aa, levels, total)
    equations = s.Poly(expr.as_numer_denom()[0], u).all_coeffs()
    solutions = s.linsolve(equations, variables)
    if solutions == s.EmptySet:
        return None
    values = next(iter(solutions))
    free = set().union(*(value.free_symbols for value in values)).intersection(variables)
    particular = [value.subs({v: 0 for v in free}) for value in values]
    result = s.cancel((u**degree+sum(particular[j]*u**j for j in range(degree)))/den)
    return result, len(free)


def pole_order(f, root):
    den = s.Poly(s.cancel(f).as_numer_denom()[1], u)
    count = 0
    while den.degree() > 0:
        quotient, remainder = s.div(den.as_expr(), u-root, u)
        if s.simplify(remainder) != 0:
            break
        den = s.Poly(quotient, u)
        count += 1
    return count


def pole_conditions(f, aa, levels):
    orders = [(0, aa, pole_order(f, 0))]
    orders += [(cc, bb, pole_order(f, cc)) for cc, bb in levels]
    if not any(k for _, _, k in orders):
        return False
    if any(k and s.sympify(bb) != k for _, bb, k in orders):
        return False
    if sum(k for _, _, k in orders) != s.degree(s.cancel(f).as_numer_denom()[1], u):
        return False
    for cc, _, k in orders[1:]:
        if k == 0 and s.simplify(s.cancel(f).subs(u, cc)) != 0:
            return False
    return True


# Explicit examples cover every type, with positive integer face exponents.
# They are faces and rational slices, not asserted Keller pairs.
I = s.I
c9, d9 = (11+s.sqrt(73))/12, (11-s.sqrt(73))/12
c10, d10 = (21+s.sqrt(249))/24, (21-s.sqrt(249))/24
d8, e8 = (12+5*I*s.sqrt(6))/7, (12-5*I*s.sqrt(6))/7
cases = [
 ('K1-I', 1, 2, 1, 1, 2, [(1, 1)], f1.subs({c: 1, C: 7})),
 ('K1-II', 1, 2, 1, 2, 1, [(1, 2)], f2.subs({c: 1, C: 7})),
 ('K1-III', 1, 2, 1, 1, 1, [(1, 1), (2, 1)], f3.subs({c: 1, d: 2, C: 7})),
 ('K1-IV', 1, 2, 1, 1, 2, [(1, R(1, 2)), (-1, R(1, 2))], (u-1)*(u+1)/u**2),
 ('K1-V', 1, 2, 1, 1, 1, [(2, 1), (1, R(1, 2)), (3, R(1, 2))], (u-1)*(u-3)/(u*(u-2))),
 ('K1-VI', 1, 2, 2, 1, R(1, 2), [(1, 1), (6, R(3, 2))], (u-6)/(u-1)),
 ('K1-VII', 1, 2, 2, 1, R(1, 2), [(1, 2), (2+2*I, R(1, 2))],
    (u-2-2*I)*(u-R(3, 2)+R(3, 2)*I)/(u-1)**2),
 ('K1-VIII', 1, 4, 2, 1, R(1, 2), [(1, 2), (d8, R(1, 4)), (e8, R(1, 4))],
    s.expand((u-d8)*(u-e8))/(u-1)**2),
 ('K1-IX', 1, 2, 2, 1, R(1, 2), [(c9, 1), (d9, 1), (1, R(1, 2))],
    (u-1)*(u-2)/s.expand((u-c9)*(u-d9))),
 ('K1-X', 1, 4, 2, 1, R(1, 2), [(c10, 1), (d10, 1), (1, R(1, 4)), (2, R(1, 4))],
    (u-1)*(u-2)/s.expand((u-c10)*(u-d10))),
 ('K2-A', 2, 2, 1, 1, 1, [(1, R(1, 2))], (u-1)/u),
 ('K2-B', 2, 2, 2, 1, R(1, 2), [(1, 1)], (u-3)/(u-1)),
 ('K2-C', 2, 2, 4, 1, R(1, 4), [(1, 1), (6, R(1, 4))], (u-6)/(u-1)),
]

for name, kk, pp, hh, delta, aa, levels, ff in cases:
    ee = hh+delta
    total = R(3, kk)
    aa = s.sympify(aa)
    check(name+' positive normalized data', aa > 0 and all(bb > 0 for _, bb in levels)
          and aa+sum(bb for _, bb in levels) == total)
    zero(name+' explicit rational ODE', residual(ff, aa, levels, total))
    result = rational_solver(aa, levels, total)
    check(name+' independently solved permitted-pole system', result is not None)
    if result is not None:
        solved, dimension = result
        zero(name+' independently solved ODE residual', residual(solved, aa, levels, total))
        check(name+' correct affine solution dimension', dimension == int(name in ('K1-I', 'K1-II', 'K1-III')))
    check(name+' actual finite pole orders and unpoled-level zeros', pole_conditions(ff, aa, levels))
    difference = pp*kk*aa
    ll = s.cancel((hh*difference-pp*kk)/delta)
    rr = ll+difference
    mults = [s.cancel(pp*kk*s.sympify(bb)/delta) for _, bb in levels]
    alpha = R(3*hh-kk, delta)
    check(name+' integral polynomial face multiplicities',
          ll.is_integer and ll >= 0 and rr.is_integer and rr > ll
          and all(mm.is_integer and mm > 0 for mm in mults)
          and alpha.is_integer and alpha > 0 and gcd(hh, ee) == 1)
    check(name+' exact source corner and weight',
          ll+hh*sum(mults) == pp*alpha
          and rr+ee*sum(mults) == pp*(alpha+3)
          and hh*rr-ee*ll == pp*kk)
    fu = s.expand(s.prod((u-cc)**int(mm) for (cc, _), mm in zip(levels, mults)))
    F = x**ll*y**rr*fu.subs(u, x**hh*y**ee)
    tau = x*y*ff.subs(u, x**hh*y**ee)/(-3*pp)
    # Differentiate the actual x,y expressions, separately from the ODE.
    actual = s.cancel(s.diff(F, x)/F)*s.diff(tau, y)-s.cancel(s.diff(F, y)/F)*s.diff(tau, x)
    zero(name+' actual differentiated J(F,tau)=F', actual-1)

# Every exceptional constant in the integer families remains in the family.
for name, ff, aa, levels, constants in [
 ('K1-I', f1.subs(c, 1), 2, [(1, 1)], [0, R(1, 2)]),
 ('K1-II', f2.subs(c, 1), 1, [(1, 2)], [0, -1]),
 ('K1-III', f3.subs({c: 1, d: 2}), 1, [(1, 1), (2, 1)], [0, -R(5, 2), -2]),
]:
    for constant in constants:
        sample = s.cancel(ff.subs(C, constant))
        zero(name+' cancellation C='+str(constant), residual(sample, aa, levels, 3))
        check(name+' retained pole after cancellation C='+str(constant), pole_conditions(sample, aa, levels))

# A zero discriminant in the level-ratio quadratic is NOT removed. Here the
# quadratic determining the nonresonant level in IX has a double root,
# while all ACTUAL face levels are still distinct and nonzero.
cc = s.Integer(1)
dd = 3+2*s.sqrt(2)
ee = cc+dd  # a=1/2: e=3(c+d)/(2(1+a))=c+d
zz = R(3, 4)*(cc+dd)
ff = (u-ee)*(u-zz)/((u-cc)*(u-dd))
# Correct discriminant-zero c,d is solved below rather than assumed.
ratio = 3+2*s.sqrt(2)
# For a=1/2: 9*a^2*(1+d)^2 - 24*a*(a+1)*d = 0 gives d=3 +/- 2 sqrt(2).
zero('K1-IX ratio discriminant-zero equation', R(9, 4)*(1+ratio)**2-18*ratio)
zero('K1-IX retained ratio-discriminant-zero ODE', residual(ff, R(1, 2),
     [(cc, 1), (dd, 1), (ee, R(1, 2))], 3))

# Merged levels and a level reaching zero are re-canonicalized, not saturated.
zero('III repeated nonzero levels merge into II',
     f3.subs(d, c)-f2)
zero('V pole level zero re-canonicalizes as IV',
     f5.subs(e, -(2-b)*d/(1+b))-(u-d)*(u+(2-b)*d/(1+b))/u**2)

removed = [
 ('K1 no integral resonance', R(1, 2), [(1, R(5, 4)), (2, R(5, 4))], 3),
 ('K1 origin double pole cannot support three other levels', 2, [(1, R(1, 3)), (2, R(1, 3)), (3, R(1, 3))], 3),
 ('K1 origin simple pole cannot support three other levels', 1, [(1, R(2, 3)), (2, R(2, 3)), (3, R(2, 3))], 3),
 ('K1 origin and one simple pole cannot support three further levels', 1,
    [(1, 1), (2, R(1, 3)), (3, R(1, 3)), (4, R(1, 3))], 3),
 ('K1-VI incorrect ratio', R(1, 2), [(1, 1), (2, R(3, 2))], 3),
 ('K1-VII incorrect ratio', R(1, 2), [(1, 2), (2, R(1, 2))], 3),
 ('K1-IX incorrect ratio', R(1, 2), [(1, 1), (2, 1), (3, R(1, 2))], 3),
 ('K1-IV incorrect ratio', 2, [(1, R(1, 2)), (2, R(1, 2))], 3),
 ('K1-V incorrect weighted relation', 1, [(1, 1), (2, R(1, 2)), (3, R(1, 2))], 3),
 ('K1 double nonzero pole cannot support three further levels', R(1, 2),
    [(1, 2), (2, R(1, 6)), (3, R(1, 6)), (4, R(1, 6))], 3),
 ('K1 two simple poles cannot support three further levels', R(1, 2),
    [(1, 1), (2, 1), (3, R(1, 6)), (4, R(1, 6)), (5, R(1, 6))], 3),
 ('K2 origin pole cannot support two levels', 1, [(1, R(1, 4)), (2, R(1, 4))], R(3, 2)),
 ('K2-C incorrect ratio', R(1, 4), [(1, 1), (2, R(1, 4))], R(3, 2)),
 ('K2 no integral resonance', R(1, 2), [(1, R(1, 2)), (2, R(1, 2))], R(3, 2)),
 ('K2 origin exponent above one', R(5, 4), [(1, R(1, 4))], R(3, 2)),
]
for name, aa, levels, total in removed:
    check(name+' has no rational ODE solution', rational_solver(aa, levels, total) is None)


def partitions(total, length=None, floor=1):
    if total == 0:
        if length in (None, 0):
            yield ()
        return
    if length == 0:
        return
    for first in range(floor, total+1):
        for rest in partitions(total-first, None if length is None else length-1, first):
            yield (first,)+rest


def resonance_type(kk, aa, bs):
    ss = len(bs)
    ones = sum(bb == 1 for bb in bs)
    twos = sum(bb == 2 for bb in bs)
    if kk == 2:
        if aa == 1 and ss == 1:
            return 'A'
        if ones == 1 and ss == 1:
            return 'B'
        if ones == 1 and ss == 2:
            return 'C'
        return None
    if aa == 2:
        return {1: 'I', 2: 'IV'}.get(ss)
    if aa == 1:
        if ss == 1:
            return 'II'
        if ss == 2 and ones == 2:
            return 'III'
        if ss == 3 and ones == 1:
            return 'V'
        return None
    if twos == 1:
        return {2: 'VII', 3: 'VIII'}.get(ss)
    if ones == 2:
        return {3: 'IX', 4: 'X'}.get(ss)
    if ones == 1 and ss == 2:
        return 'VI'
    return None


# Finite arithmetic enumeration from INTEGER exponents, independent of the
# closed-form slope lists. This is an exact finite table, not a JC2 proof.
corner_tables = {}
by_type = {}
nu_count = 0
for gg in range(1, 7):
    for kk in (1, 2):
        found = set()
        for hh in range(1, gg*kk+1):
            for delta in range(1, 2*gg+1):
                ee = hh+delta
                if gcd(hh, ee) != 1 or (3*hh-kk) % delta:
                    continue
                alpha = (3*hh-kk)//delta
                if alpha < 1:
                    continue
                for difference in range(1, 3*gg):
                    if (3*gg-difference) % delta or (hh*difference-kk*gg) % delta:
                        continue
                    ll = (hh*difference-kk*gg)//delta
                    rr = ll+difference
                    if ll < 0 or (ll > 0 and hh >= gg*kk):
                        continue
                    multiplicity_sum = (3*gg-difference)//delta
                    if multiplicity_sum < 1:
                        continue
                    if ll == 0 and hh*rr != gg*kk:
                        continue
                    for length in range(1, 5):
                        for mults in partitions(multiplicity_sum, length):
                            aa = R(difference, gg*kk)
                            bs = tuple(R(delta*mm, gg*kk) for mm in mults)
                            kind = resonance_type(kk, aa, bs)
                            if kind is None:
                                continue
                            found.add(alpha)
                            by_type.setdefault((kk, kind, gg), set()).add(alpha)
                            # p=2*g, N=2 makes this a literal initial denominator.
                            pp = 2*gg
                            actual_nu = pp//reduce(gcd, (pp, 2*rr, *(2*mm for mm in mults)))
                            if kk == 1 and kind in ('II', 'VII', 'VIII'):
                                eps = gcd(delta, 2)
                                VV = R(eps*pp, delta)
                                other = [2*mm for mm, bb in zip(mults, bs) if bb != 2]
                                predicted_nu = R(delta, eps)*VV/reduce(gcd, (int(VV), *other))
                            elif kk == 1:
                                vv = R(pp, delta)
                                jj = R(2*difference, delta)
                                predicted_nu = delta*vv/reduce(gcd, (int(vv), int(jj), *(2*mm for mm in mults)))
                            else:
                                vv = R(pp, delta)
                                jj = R(2*difference, delta)
                                predicted_nu = delta*vv/gcd(int(vv), int(jj))
                            assert actual_nu == predicted_nu and gg % actual_nu == 0
                            for index in range(-pp+1, pp+2):
                                rational_power = all(index*2*mm % pp == 0 for mm in (rr, *mults))
                                assert rational_power == (index % actual_nu == 0)
                            nu_count += 1
        corner_tables[gg, kk] = found
        closed = set()
        if kk == 1:
            for hh in range(1, gg):
                for delta in range(1, 2*gg+1):
                    if gg % (delta//gcd(delta, 2)) == 0 and (3*hh-1) % delta == 0:
                        closed.add((3*hh-1)//delta)
            closed.add(3*gg-1)
            if gg % 2:
                closed.add((3*gg-1)//2)
        else:
            for delta in range(1, gg+1, 2):
                if gg % delta:
                    continue
                for hh in range(1, 2*gg+1):
                    if (3*hh-2) % delta == 0 and gcd(hh, delta) == 1:
                        closed.add((3*hh-2)//delta)
        check('g='+str(gg)+' K='+str(kk)+' integer-exponent enumeration equals proved corner formula', found == closed)
        print('TABLE g='+str(gg)+' K='+str(kk), [(al, al+3) for al in sorted(found)])
check('all enumerated nu formulae and signed-index valuation equivalences', nu_count > 0)
print('INFO integer multiplicity configurations checked:', nu_count)
for kk, kinds in [(1, ['I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X']), (2, ['A', 'B', 'C'])]:
    for kind in kinds:
        print('TYPE TABLE', kk, kind, [sorted(by_type.get((kk, kind, gg), set())) for gg in range(1, 7)])

# Primitive-root equality stratum and an actual negative-x countercontrol.
def polynomial_part_root(P, exponent, alpha, beta):
    t = s.Symbol('root_t')
    normalized = s.expand((P/(x**(alpha*exponent)*y**(beta*exponent))).subs(y, 1/t))
    defect = s.expand(normalized-1)
    assert defect.subs(t, 0) == 0
    # Formal monic root, not SymPy's analytic principal square root.
    series = s.expand(sum(s.binomial(R(1, exponent), k)*defect**k for k in range(beta+1)))
    truncated = sum(series.coeff(t, j)*t**j for j in range(beta+1))
    return s.expand(x**alpha*y**beta*truncated.subs(t, 1/y))

rr = x*y**4-y**2
Pgood = rr**2+y**3+y+1
zero('K2 equality type retains polynomial root despite lower source terms', polynomial_part_root(Pgood, 2, 1, 4)-rr)
Pbad = rr**2+y**4
zero('K2 equality hostile nonsquare face has actual 1/(2x) pole', polynomial_part_root(Pbad, 2, 1, 4)-rr-1/(2*x))
check('K2 equality hostile face fails its rational-slice ODE',
      rational_solver(1, [(1+I, R(1, 4)), (1-I, R(1, 4))], R(3, 2)) is None)
check('strict-slope alternatives reduce to e=2,h=1,K=2,alpha=1',
      [(kk, hh, ee, R(3*hh-kk, ee-hh)) for kk in (1, 2) for ee in range(2, 16)
       for hh in range(1, ee) if gcd(hh, ee) == 1 and kk >= ee] == [(2, 1, 2, 1)])

# Jacobian-zero pure compositions intentionally survive all applicable face
# and polynomial-root statements; no Keller conclusion is drawn.
for rr, kk, hh, ee, aa, levels, ff in [
 (x*y**4-y, 1, 1, 3, 1, [(1, 2)], (u-1)/u),
 (x*y**4-y**2, 2, 1, 2, 1, [(1, R(1, 2))], (u-1)/u),
 (y*(x*y**2-1)**2, 1, 1, 2, 1, [(1, 2)], (u-1)/u),
]:
    PP, QQ = rr**2, rr**3
    zero('hostile composition has J(P,Q)=0: '+str(rr), s.diff(PP, x)*s.diff(QQ, y)-s.diff(PP, y)*s.diff(QQ, x))
    zero('hostile composition retains its rational slice: '+str(rr), residual(ff, aa, levels, R(3, kk)))
    # First and third use the C=-c^3 member of II.
    primitive_alpha = s.degree(rr, x)
    primitive_beta = s.degree(rr, y)
    zero('hostile composition polynomial root survives: '+str(rr), polynomial_part_root(PP, 2, primitive_alpha, primitive_beta)-rr)

# Offline calibration: these are copied corner integers from the supplied
# repository audit, not a fresh verification of the external paper.
GGV = [(4,12),(5,20),(6,15),(6,30),(7,21),(7,35),(7,42),(8,24),
       (8,28),(9,21),(9,24),(9,36),(10,25),(10,30),(10,40),(11,33),
       (12,28),(12,30),(12,33),(12,36),(14,35),(15,35),(18,30)]
calibration = {}
for xx, yy in GGV:
    dd = gcd(xx, yy)
    alpha, beta = xx//dd, yy//dd
    if beta-alpha == 3:
        calibration.setdefault((alpha, beta), []).append(dd)
        for gg in range(1, min(6, dd-1)+1):
            if dd % gg == 0:
                assert alpha in corner_tables[gg, 1] | corner_tables[gg, 2]
check('GGV Delta=3 corners and all d values retained',
      calibration == {(1, 4): [5, 9, 10], (2, 5): [3, 5, 6, 7]})
survivor = (2, 7, 8, 12)
check('published survivor degree and corner dictionary gives Delta=5',
      ((survivor[0]+survivor[1])*survivor[2], (survivor[0]+survivor[1])*survivor[3]) == (72, 108)
      and survivor[1]-survivor[0] == 5)
check('compatible survivor slice fails the Delta=3 budget', residual((u-1)/u, 1, [(1, 4)], 3) == 2)
zero('compatible Delta=5 rational slice remains outside this classification',
     residual((u-1)/u, 1, [(1, 4)], 5))
# Additional controls for the final alpha=1 and zero-stratum assertions.
alpha_one_witnesses = [
 (1, 'I', 1, 2, 2, 2, [1]),
 (1, 'II', 1, 2, 1, 1, [2]),
 (1, 'III', 1, 2, 2, 1, [1, 1]),
 (1, 'IV', 1, 2, 4, 2, [R(1, 2), R(1, 2)]),
 (1, 'V', 1, 2, 4, 1, [1, R(1, 2), R(1, 2)]),
 (1, 'VI', 1, 2, 4, R(3, 2), [1, R(1, 2)]),
 (1, 'VII', 2, 5, 10, R(1, 2), [2, R(1, 2)]),
 (1, 'VIII', 2, 5, 20, R(1, 2), [2, R(1, 4), R(1, 4)]),
 (1, 'IX', 2, 5, 10, R(1, 2), [1, 1, R(1, 2)]),
 (1, 'X', 2, 5, 20, R(1, 2), [1, 1, R(1, 4), R(1, 4)]),
 (2, 'A', 1, 1, 1, 1, [R(1, 2)]),
 (2, 'B', 3, 7, 7, R(1, 2), [1]),
 (2, 'C', 3, 7, 21, R(1, 3), [1, R(1, 6)]),
]
for kk, kind, hh, delta, gg, aa, bs in alpha_one_witnesses:
    difference = s.sympify(gg*kk)*aa
    LL = s.cancel((hh*difference-gg*kk)/delta)
    RR = LL+difference
    mults = [s.cancel(s.sympify(gg*kk)*bb/delta) for bb in bs]
    ell0 = RR if LL == 0 else 1
    check('alpha=1 witness K='+str(kk)+' '+kind,
          3*hh-kk == delta and aa+sum(bs) == R(3, kk)
          and resonance_type(kk, aa, tuple(bs)) == kind
          and all(value.is_integer for value in [LL, RR, *mults])
          and LL >= 0 and RR > 0 and all(mm > 0 for mm in mults)
          and hh*ell0 <= gg*kk and (LL == 0 or hh*ell0 < gg*kk)
          and gg//reduce(gcd, (gg, int(RR), *(int(mm) for mm in mults))) == gg)

for cc, dd in [(3, 1), (1, 3)]:
    ff = s.cancel(f3.subs({c: cc, d: dd, C: 0}))
    zero('III simultaneous origin/level cancellation '+str((cc, dd)),
         residual(ff, 1, [(cc, 1), (dd, 1)], 3))
    check('III remaining pole after simultaneous cancellation '+str((cc, dd)),
          pole_conditions(ff, 1, [(cc, 1), (dd, 1)]))

tt = (83+4*s.sqrt(385))/27
other_e, other_z = 9*(1+tt)/11, 9*(1+tt)/10
ff = (u-other_e)*(u-other_z)/((u-1)*(u-tt))
zero('X retained zero discriminant of ratio quadratic', 27*(1+tt)**2-220*tt)
zero('X zero-discriminant ODE with distinct actual levels', residual(ff, R(1, 2),
     [(1, 1), (tt, 1), (other_e, R(1, 6)), (other_z, R(1, 3))], 3))
check('X zero-discriminant actual pole conditions', pole_conditions(ff, R(1, 2),
     [(1, 1), (tt, 1), (other_e, R(1, 6)), (other_z, R(1, 3))]))

Ds, vv = s.symbols('D_chart v_chart')
rr = x*y**4-y**2
Pgood = rr**2+y**3+y+1
zero('polynomial primitive root alone does not give polynomial chart transform',
     Pgood.subs({x: Ds*vv**4+vv**2, y: 1/vv}, simultaneous=True)
     -Ds**2-vv**(-3)-vv**(-1)-1)

print('SUMMARY:', passed, 'PASS;', failed, 'FAIL; SymPy', s.__version__)
sys.exit(bool(failed))
