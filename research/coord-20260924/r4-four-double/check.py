#!/usr/bin/env python3
"""Exact complete four-double census and global intersection certificates."""
from itertools import combinations_with_replacement, permutations, product
from pathlib import Path
import json
import sympy as s


def admissible(q):
    return max(q) > 0 and q.count(max(q)) >= 2


def canonical(m, cusp, others):
    variants = []
    for p in permutations(range(3)):
        if any(m[p[i]] != m[i] for i in range(3)):
            continue
        i, k, n = cusp
        variants.append((tuple(m), (p[i], k, n),
                         tuple(sorted((p[j], kj, nj) for j, kj, nj in others))))
    return min(variants)


full = []
for m in combinations_with_replacement(range(1, 10), 3):
    if sum(m) != 11:
        continue
    choices = [(i, (m[i]-n)//2, n) for i in range(3) for n in range(1, 4)
               if m[i] >= n and (m[i]-n) % 2 == 0]
    for i, k in product(range(3), (1, 3)):
        n = m[i]-2*k
        if not 0 <= n <= 4 or 11-m[i] < (6 if k == 1 else 2):
            continue
        for others in combinations_with_replacement(choices, 3):
            K, N = [0]*3, [0]*3
            K[i], N[i] = k, n
            for j, kj, nj in others:
                K[j] += kj
                N[j] += nj
            if admissible(K) and admissible(N):
                full.append((m, (i, k, n), others))
assert len(full) == 14
classes = {canonical(*r) for r in full}
expected = [
    ((1,5,5), (1,1,3), ((0,0,1),(0,0,1),(2,1,3))),
    ((1,5,5), (1,1,3), ((1,2,1),(2,2,1),(2,1,3))),
    ((1,5,5), (1,1,3), ((1,1,3),(2,1,3),(2,1,3))),
    ((2,3,6), (0,1,0), ((1,1,1),(1,1,1),(2,2,2))),
    ((2,3,6), (1,1,1), ((0,0,2),(1,1,1),(2,2,2))),
    ((3,3,5), (0,1,1), ((0,1,1),(1,1,1),(1,1,1))),
    ((3,3,5), (0,1,1), ((0,0,3),(1,1,1),(1,0,3))),
    ((3,4,4), (1,1,2), ((1,1,2),(2,1,2),(2,1,2))),
]
assert classes == {canonical(*r) for r in expected}
rows = []
for letter, (m, cusp, others) in zip('ABCDEFGH', expected):
    K, N = [0]*3, [0]*3
    finite = 0
    for i, k, n in (cusp,)+others:
        K[i] += k
        N[i] += n
        finite += k*n
    d, e = max(K), max(N)
    delta = [(i, d-K[i]) for i in range(3) if K[i] < d]
    epsilon = [(i, e-N[i]) for i in range(3) if N[i] < e]
    assert len(delta) <= 1 and len(epsilon) <= 1
    actual = None
    if bool(delta) != bool(epsilon):
        actual = 0  # one marked and one unmarked limit
    elif delta and epsilon:
        if delta[0][0] != epsilon[0][0]:
            actual = 0
        elif delta[0][1] != epsilon[0][1]:
            actual = 4*min(delta[0][1], epsilon[0][1])
    required = 4*(d+e)-finite
    rows.append(dict(row=letter, m=m, cusp=cusp, others=others, K=K, N=N,
                     d=d, e=e, finite=finite, required=required,
                     delta=delta, epsilon=epsilon, actual=actual))
    if letter not in 'AF':
        assert actual is not None and actual != required
assert [(r['d'],r['e'],r['finite'],r['required'],r['actual']) for r in rows] == [
    (1,3,6,10,None),(3,4,10,18,12),(2,6,12,20,8),(2,2,6,10,4),
    (2,2,6,10,0),(2,2,4,12,None),(1,4,2,18,4),(2,4,8,16,8)]

# Independent local-map controls: same-point strict transforms require
# an excess term, while disjoint ones give the exact product.
x,y,t = s.symbols('x y t')
def order(poly, variable):
    pp=s.Poly(s.expand(poly), variable)
    assert not pp.is_zero
    return min(power[0] for power, coefficient in pp.terms() if coefficient)
# Blowdown (x,y)->(u=x,v=xy). E:y=0, E':y=1 -> v=0,v=u.
assert order(t,t)==1
# E:x=s^3,y=s -> v^3=u^4; E':y=1 -> v=u. Product 3*1.
assert order(t**3-t**4,t)==3
# Mutated control: E':y=x meets E at the exceptional point; excess remains.
assert order(t*t,t)==2 and order(t*t,t)!=1
# Infinity branches, checked from implicit equations rather than the formula.
assert order((t**4+t**5)**4-(t**4)**3,t)==12
r = s.symbols('r')
implicit = s.resultant(x-r**4, y-r**2-r**3, r)
assert order(implicit.subs({x:t**4,y:t**4+t**5}),t)==8
assert order(implicit.subs({x:t**4,y:t**2+2*t**3}),t)>8

# Row A, including all actual finite marked fibres.
z = s.symbols('z')
U=z**4-4*z
q=(4-z**3)/(z*z+z+1)
assert s.expand(s.diff(U,z)-4*(z-1)*(z*z+z+1))==0
assert s.expand(U+3-(z-1)**2*(z*z+2*z+3))==0
assert s.cancel(q-1+(z-1)*(z*z+2*z+3)/(z*z+z+1))==0
# This direct affine intersection count independently confirms I_inf=4:
# total 4*(1+3)=16, numerator degree 12, no denominator cancellation.
num,den=s.fraction(s.cancel(U+3*q**4))
assert s.degree(num,z)==12 and s.gcd(num,den)==1
assert 16-s.degree(num,z)==4 and 4!=rows[0]['required']
assert s.limit(U/q**4,z,s.oo)==1

# Row F equation verified first on its parametrization, then at the mate.
u,w,A,R = s.symbols('u w A R', nonzero=True)
T=t/A
curve=u*u-u*(R**4+4*R*R*T+2*T*T)+T**4
assert s.expand(curve.subs({u:w**4,t:A*w*(w-R)}))==0
l,b,eta=s.symbols('l b eta')
U=z**4-s.Rational(4,3)*l*z**3-2*z*z+4*l*z+6*l*l-s.Rational(7,3)*l**4
assert s.expand(s.diff(U,z)-4*(z-l)*(z*z-1))==0
assert s.expand(U.subs(z,-l))==0
critical=s.factor(U.subs(z,l))
assert critical==s.Rational(-8,3)*l*l*(l*l-3)
qeta=eta*(z*z-l*l)
fullpoly=U*U-U*(b*b+4*b*qeta+2*qeta*qeta)+qeta**4
assert s.factor(s.expand(fullpoly).coeff(z,8))==(eta-1)**2*(eta+1)**2
# eta=+/-1 absorbed into b=eta*r^2; its square remains r^4.
reduced=(U-(z*z-l*l)**2)**2-U*(b*b+4*b*(z*z-l*l))
assert s.expand(reduced).coeff(z,6)==-4*b+s.Rational(16,9)*l*l
chosen_b=s.Rational(4,9)*l*l
assert s.factor((b*b-critical).subs(b,chosen_b))==s.Rational(8,81)*l*l*(29*l*l-81)
assert s.factor(s.expand(reduced.subs(b,chosen_b)).coeff(z,5))==-s.Rational(16,27)*l*(5*l*l-9)
assert s.expand(5*(29*l*l-81)-29*(5*l*l-9))==-144

out={'status':'PASS','full_label_survivors':full,'classes':rows,
     'controls':['disjoint blowdown product','same-point excess mutation',
                 'unequal infinity orders','equal-order excess',
                 'row A direct affine intersection polynomial',
                 'row F direct parametrization identity and exact coefficients'],
     'scope':'Only exact four-double source carrier; no bounded scan or source construction.'}
folder=Path(__file__).parent
(folder/'check-output.json').write_text(json.dumps(out,indent=2)+'\n')
(folder/'scalar-survivors.json').write_text(json.dumps(full,indent=2)+'\n')
print('PASS: complete positive-pole census, 14 labelled survivors, 8 symmetry classes.')
print('PASS: 6 infinity-order contradictions; row A exact intersections; row F incompatible coefficients.')
print('PASS: independent local intersection, excess and parametrization controls.')
