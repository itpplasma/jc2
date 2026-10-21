"""Exact local/rational degree-five controls; never a polynomial Keller search."""
from pathlib import Path
import itertools
import json
import math
from collections import Counter, deque

import sympy as S

HERE = Path(__file__).resolve().parent
v, t, z, w, x, y, lam = S.symbols('v t z w x y lam')


def jac(f, g, a, b):
    return S.cancel(S.diff(f, a)*S.diff(g, b)-S.diff(f, b)*S.diff(g, a))


def zero(expr):
    assert S.cancel(expr) == 0, str(expr)


def puiseux_coefficient(r, m, shift_degree):
    """Q=v^r, P=v^5+lambda*v^shift_degree, coefficient of P^(m/5).

    Residue invariance under P=u^5 gives the exact formula; no fitted jets.
    """
    j = S.Rational(r-m, 5-shift_degree)
    if j.q != 1 or j < 0:
        return S.Integer(0)
    j = int(j)
    a = -S.Rational(m, 5)-1
    return S.expand((S.binomial(a, j) + S.Rational(shift_degree, 5)
                     * (S.binomial(a, j-1) if j else 0))*lam**j)


def normalizer_pair(h):
    if h == 2:
        return v**5+5*t*v, v**4+4*t, 20*t
    return v**5+5*t*v**3+S.Rational(15, 2)*t**2*v, v**2+2*t, 15*t**2


rows = []
for h, s in [(2, 1), (2, 2), (3, 1), (3, 3)]:
    K = s+h+2
    p = S.Rational(5*s, K)
    q = S.Rational(h-4*s, K)
    delta = S.Rational(h-4*s, 5*s)
    m = int(5*delta)
    F, G, det = normalizer_pair(h)
    scale = -S.Rational(K, 20 if h == 2 else 15)
    if (h, s) == (3, 3):
        P, Q = F+lam, scale*G
        coefficient = puiseux_coefficient(2, m, 0)
        shift_degree = 0
    else:
        P, Q = F+lam*G, scale*G
        shift_degree = 4 if h == 2 else 2
        coefficient = puiseux_coefficient(shift_degree, m, shift_degree)
    C0 = S.factor(scale*coefficient)
    assert C0 != 0
    # One SAME rational source and output pair, with a ramified prefix.
    xx = t**K+K*(v+t**s)*t**(h+1)
    yy = 1/t
    zero(jac(xx, yy, v, t)+K*t**(h-1))
    zero(jac(P, Q, v, t)/jac(xx, yy, v, t)-1)
    # Actual approximation: coefficients along the T=0 branch.
    tau_terms = []
    for degree in range(4 if h == 2 else 2, m, -1):
        coeff = S.factor(scale*puiseux_coefficient(
            4 if h == 2 else 2, degree, shift_degree))
        if coeff:
            tau_terms.append({'power': str(S.Rational(degree, 5)),
                              'coefficient': str(coeff)})
    B = -S.Rational(K, 5*h)
    phi = z**5
    psi = C0*z**m+B*z**-4
    zero(p*phi*S.diff(psi, z)-q*S.diff(phi, z)*psi-1)
    c = C0+B*z**(-S.Rational(h, s))
    zero(S.diff(c, z)-z**(-1-S.Rational(h, s))/p)
    # Deliberate coefficient mutation must break the SAME leading Jacobian.
    mutated_psi = C0*z**m+2*B*z**-4
    assert S.cancel(p*phi*S.diff(mutated_psi, z)
                    - q*S.diff(phi, z)*mutated_psi) == 2
    # Mutation of actual rational mate must break the exact full identity.
    assert S.cancel(jac(P, Q+v, v, t)/jac(xx, yy, v, t)-1) != 0
    # Birational generator identity, not the K-to-one alteration coordinate.
    vv = (x*y**K-1-K*y)/(K*y**(s+1))
    zero(xx.subs({v: vv, t: 1/y}, simultaneous=True)-x)
    zero(yy.subs(t, 1/y)-y)
    # Independent direct original-source derivative check at lambda=1.
    Px = P.subs({v: vv, t: 1/y, lam: 1}, simultaneous=True)
    Qx = Q.subs({v: vv, t: 1/y, lam: 1}, simultaneous=True)
    zero(jac(Px, Qx, x, y)-1)
    # Independent coefficient oracle in the birational uniformizer w.
    # Expand fractional powers with the recurrence for (1+D(w))^a;
    # this tests the residue-derived approximation coefficients themselves.
    Pw = S.expand(P.subs({v: z*w**(-s), t: 1/w, lam: 1}, simultaneous=True))
    Qw = S.expand(Q.subs({v: z*w**(-s), t: 1/w, lam: 1}, simultaneous=True))
    D = S.Poly(S.expand(Pw*w**(5*s)/z**5-1), w)
    remainder = {j: Qw.coeff(w, j) for j in range(-4*s, 4*s-h+1)}
    for term in tau_terms:
        degree = int(5*S.Rational(term['power']))
        coefficient = S.sympify(term['coefficient']).subs(lam, 1)
        N = 4*s-h+s*degree
        if N < 0:
            continue
        a = S.Rational(degree, 5)
        power = [S.Integer(1)]
        for n in range(1, N+1):
            power.append(S.expand(sum(((a+1)*k-n)*D.nth(k)*power[n-k]
                                      for k in range(1, n+1))/n))
        for j in remainder:
            n = j+s*degree
            if 0 <= n <= N:
                remainder[j] -= coefficient*z**degree*power[n]
    for j, value in remainder.items():
        zero(value-(psi.subs(lam, 1) if j == 4*s-h else 0))
    # Both outputs have a genuine pole along y=0.
    assert S.denom(S.cancel(Px)).subs(y, 0) == 0
    assert S.denom(S.cancel(Qx)).subs(y, 0) == 0
    rows.append({'h': h, 's': s, 'K': K, 'gamma': str(S.Rational(2, K)),
                 'p': str(p), 'q_res': str(q), 'delta': str(delta),
                 'C0': str(C0), 'B': str(B), 'mu_D': s,
                 'residue_degree': h//s, 'approximation': tau_terms,
                 'exact_J': 1, 'rational_field_degree': 5,
                 'actual_Keller_realization': False})

# Symbolic normalizer elimination and Jacobians: these give proofs, not cutoffs.
R = S.symbols('R')
normalizers = []
target_P = S.symbols('target_P')
for h in (2, 3):
    F, G, det = normalizer_pair(h)
    zero(jac(F, G, v, t)-det)
    tt = (R-v**(4 if h == 2 else 2))/(4 if h == 2 else 2)
    eliminated = S.factor(F.subs(t, tt))
    assert S.degree(eliminated, v) == 5
    zero(G.subs(t, tt)-R)
    # At the sole singular branch point, local fibre length is five.
    assert S.degree(eliminated.subs(R, 0), v) == 5
    equation = (4 if h == 2 else 8)*(eliminated-target_P)
    discriminant = S.factor(S.discriminant(equation, v))
    zero(discriminant-(800000*(target_P**4-R**5) if h == 2
                       else 1036800000*(target_P**2-R**5)**2))
    # First and second-order T changes at fixed F (and after target shear).
    Fshear = F+lam*G
    fixed = lambda expr: S.cancel(S.diff(expr, t)
                                 - S.diff(Fshear, t)/S.diff(Fshear, v)*S.diff(expr, v))
    first = fixed(G)
    assert S.cancel(first.subs(t, 0)) == 0
    second = S.cancel(fixed(first).subs(t, 0))
    if h == 2:
        zero(second-20/(v**3*(5*v+4*lam)))
    else:
        assert second == 0
        third = S.cancel(fixed(fixed(first)).subs(t, 0))
        zero(third-30/(v*(5*v**3+2*lam)))
    normalizers.append({'h': h, 'unscaled_J': str(det),
                        'P_in_v_R': str(eliminated),
                        'quintic_discriminant': str(discriminant),
                        'generic_missing_index_on_localized_source': h,
                        'local_fibre_length_at_origin': 5,
                        'Orevkov_sum': 5, 'plane_budget': 4})

# Zero-limit family: symbolic argument in result.md, exact sampled checks here.
zero_checks = []
for h in (2, 3):
    for s in (1, 2, 3, 4, 5, 6, 7, 8, 13, 20):
        K = s+h+2
        g = math.gcd(s, h)
        eta = s//g
        B = -S.Rational(K, 5*h)
        p = S.Rational(5*s, K)
        q = S.Rational(h-4*s, K)
        phi, psi = z**5, B*z**-4
        zero(p*phi*S.diff(psi, z)-q*S.diff(phi, z)*psi-1)
        assert S.Rational(K, 5*eta)*p == g
        assert g*(h//g) == h
        zero_checks.append({'h': h, 's': s, 'eta': eta,
                            'mu_D': g, 'residue_degree': h//g})

# Positive polynomial Keller and negative polynomial degree-five controls.
PP = x+y**2
QQ = y+PP**3
zero(jac(PP, QQ, x, y)-1)
u, r = S.symbols('u r')
ix, iy = r-(u-r**3)**2, u-r**3
zero(PP.subs({x: ix, y: iy}, simultaneous=True)-r)
zero(QQ.subs({x: ix, y: iy}, simultaneous=True)-u)
zero(ix.subs({r: PP, u: QQ}, simultaneous=True)-x)
zero(iy.subs({r: PP, u: QQ}, simultaneous=True)-y)
negative_J = jac((x*(y-1))**5, y, x, y)
assert negative_J != 1

# Exhaustive finite group calculation: ALL subgroups of S5, no geometry inferred.
perms = list(itertools.permutations(range(5)))
index = {p: i for i, p in enumerate(perms)}
identity = index[tuple(range(5))]
product = [[index[tuple(a[b[j]] for j in range(5))] for b in perms] for a in perms]


def closure(gens):
    seen = {identity}
    queue = deque([identity])
    while queue:
        a = queue.popleft()
        for b in gens:
            c = product[a][b]
            if c not in seen:
                seen.add(c)
                queue.append(c)
    return frozenset(seen)


subgroups = {frozenset([identity]): ()}
queue = deque(subgroups)
while queue:
    group = queue.popleft()
    gens = subgroups[group]
    for a in range(120):
        if a in group:
            continue
        new = closure(gens+(a,))
        if new not in subgroups:
            subgroups[new] = gens+(a,)
            queue.append(new)
assert len(subgroups) == 156
transitive = [g for g in subgroups if len({perms[a][0] for a in g}) == 5]
group_counts = Counter(len(g) for g in transitive)
assert dict(group_counts) == {5: 6, 10: 6, 20: 6, 60: 1, 120: 1}
surviving_counts = Counter()
for group in transitive:
    fixed_elements = [a for a in group if any(perms[a][i] == i for i in range(5))]
    if closure(fixed_elements) == group:
        surviving_counts[len(group)] += 1
assert dict(surviving_counts) == {10: 6, 20: 6, 60: 1, 120: 1}


def parity(p):
    return sum(p[i] > p[j] for i in range(5) for j in range(i+1, 5)) % 2


A5 = frozenset(i for i, p in enumerate(perms) if parity(p) == 0)
S5 = frozenset(range(120))
for group in (A5, S5):
    inertia = [a for a in group if sum(perms[a][i] != i for i in range(5))
               == (3 if group == A5 else 2)]
    assert closure(inertia) == group
    stabilizer = frozenset(a for a in group if perms[a][0] == 0)
    assert closure([a for a in inertia if perms[a][0] == 0]) == stabilizer

# An A5 completion of each marked h-sheet block; unmarked sheets are explicit.
double_swap = index[(1, 0, 3, 2, 4)]
triple = index[(1, 2, 0, 3, 4)]
assert double_swap in A5 and triple in A5

report = {'scope': 'VERIFIED exact controls; no plane polynomial Keller exclusion',
          'rows': rows, 'normalizers': normalizers,
          'zero_limit_sample_checks': zero_checks,
          'positive_automorphism': 'all four identities checked for m=2,n=3; universal proof in result.md',
          'negative_polynomial_J': str(negative_J),
          'mutations': 'all four doubled residual coefficients and altered rational mates rejected',
          'all_S5_subgroups': len(subgroups),
          'transitive_group_order_counts': dict(sorted(group_counts.items())),
          'fixed_point_generated_counts': dict(sorted(surviving_counts.items())),
          'A5_S5_inertia_and_stabilizer_generation': True,
          'BEFORE_AFTER': 'unchanged'}
(HERE/'checks.json').write_text(json.dumps(report, indent=2)+'\n')
print(json.dumps({'rows': [{k: row[k] for k in ('h', 's', 'C0', 'B', 'exact_J')}
                          for row in rows],
                  'groups': dict(sorted(group_counts.items())),
                  'zero_checks': len(zero_checks),
                  'verdict': 'rational mu=5 realizations; polynomial Keller GAP'}, indent=2))
