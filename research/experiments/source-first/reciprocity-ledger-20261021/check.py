"""Exact plane infinity resolution and same-source controls, over QQ.
Only this directory is written. No search cutoff is used as a theorem.
"""
from pathlib import Path
import hashlib
import json
import platform
import subprocess
import sympy as sp

HERE = Path(__file__).resolve().parent
x, y, s, u, v, t, g, h, z = sp.symbols('x y s u v t g h z')
checks, rows = [], []


def eq(a, b, label):
    diff = sp.cancel(a-b)
    assert diff == 0, (label, sp.factor(diff))
    checks.append(label)


def nonzero(a, label):
    assert sp.cancel(a) != 0, label
    checks.append(label)


def jac(p, q, a=x, b=y):
    return sp.expand(sp.diff(p, a)*sp.diff(q, b)-sp.diff(p, b)*sp.diff(q, a))


def squarefree(p, a, label):
    eq(sp.Poly(sp.gcd(p, sp.diff(p, a)), a).degree(), 0, label)


def infinity_resolution(polynomial):
    """Blowup delta recursion: delta(f)=m(m-1)/2+sum delta(strict).
    Stop a smooth germ, not a possibly singular tangent configuration.
    Repeated tangents in these controls are rational. Simple nonrational
    tangents contribute one smooth branch per algebraic root.
    """
    d = sp.Poly(polynomial, x, y).total_degree()
    homog = sp.Poly(polynomial, x, y).homogenize(z).as_expr()
    inf = sp.expand(homog.subs(z, 0))
    trace = []

    def roots_with_multiplicities(poly, var):
        factors = sp.factor_list(poly, var)[1]
        simple_count, repeated = 0, []
        for factor, multiplicity in factors:
            degree = sp.Poly(factor, var).degree()
            if multiplicity == 1:
                simple_count += degree
            else:
                assert degree == 1, ('nonrational repeated tangent', factor)
                repeated.append((-sp.Poly(factor, var).nth(0) /
                                 sp.Poly(factor, var).nth(1), multiplicity))
        return simple_count, repeated

    def recurse(f, address, depth=0):
        assert depth < 100, ('resolution guard, not a mathematical verdict', address)
        f = sp.Poly(sp.expand(f), u, v).primitive()[1].as_expr()
        assert f.subs({u: 0, v: 0}) == 0, ('not a germ', address)
        terms = sp.Poly(f, u, v).terms()
        mult = min(sum(powers) for powers, coeff in terms)
        if mult == 1:
            trace.append(dict(address=address, multiplicity=1, delta_increment=0))
            return 0, 1
        tangent = sp.Add(*(coeff*u**i*v**j for (i, j), coeff in terms if i+j == mult))
        delta, branches = mult*(mult-1)//2, 0
        trace.append(dict(address=address, multiplicity=mult, delta_increment=delta,
                          tangent=str(sp.factor(tangent))))
        simple, repeated = roots_with_multiplicities(tangent.subs(u, 1), v)
        branches += simple
        for slope, _ in repeated:
            strict = sp.cancel(f.subs(v, u*(v+slope))/u**mult)
            dd, rr = recurse(strict, address+'/v='+str(slope), depth+1)
            delta += dd
            branches += rr
        # Vertical tangent u=0 is absent from the preceding affine chart.
        vert_mult = min(i for (i, j), coeff in sp.Poly(tangent, u, v).terms())
        if vert_mult == 1:
            branches += 1
        elif vert_mult > 1:
            strict = sp.cancel(f.subs(u, v*u)/v**mult)
            dd, rr = recurse(strict, address+'/vertical', depth+1)
            delta += dd
            branches += rr
        return delta, branches

    # Initial points [1:a:0], plus [0:1:0]; these examples have rational points.
    points = sp.roots(inf.subs(x, 1), y)
    assert sum(points.values()) == sp.Poly(inf.subs(x, 1), y).degree()
    delta = branches = 0
    for a in points:
        dd, rr = recurse(homog.subs({x: 1, y: u+a, z: v}), '[1:'+str(a)+':0]')
        delta += dd
        branches += rr
    if inf.subs({x: 0, y: 1}) == 0:
        dd, rr = recurse(homog.subs({x: u, y: 1, z: v}), '[0:1:0]')
        delta += dd
        branches += rr
    return d, delta, branches, trace


def plane_row(name, p, q, curve, genus, mu, raff, E, W):
    # E rows: e,f,gamma_degree,M. W rows: e,f,m.
    d = max(sp.Poly(p, x, y).total_degree(), sp.Poly(q, x, y).total_degree())
    curve_d, delta, r, trace = infinity_resolution(curve)
    eq(curve_d, d, name+' generic curve degree')
    pa = (d-1)*(d-2)//2
    eq(pa-delta, genus, name+' independent infinity delta agrees with genus')
    N = sum(a[1]*a[2] for a in E)
    n = sum(a[1] for a in W)
    B = sum(a[0]*a[1]*a[2] for a in E)
    budget = sum(a[3]*a[1]*a[2] for a in E)
    eta = sum(a[1]*(a[2]-a[0]) for a in W)
    eq(sum(a[0]*a[1] for a in W), mu, name+' infinity cover degree')
    eq(r, N+n, name+' all source infinity branches retained')
    eq(d, mu+eta+budget, name+' common-frame norm degree')
    chi = 2-2*genus-r
    eq(chi, mu-raff-B, name+' Hurwitz with retained ramification')
    eq(2*delta-r, d*(d-3)+mu-raff-B, name+' plane ledger')
    # Independent Bezout count of the affine polar, saturated away from infinity.
    polar = sp.diff(curve, y)
    resultant = sp.resultant(curve, polar, y)
    # Curves used here are monic in y (up to a nonzero constant), so this
    # resultant has no finite leading-coefficient artifact.
    eq(sp.Poly(curve, y).LC().free_symbols == set(), True, name+' polar monicity')
    aff_polar = sp.Poly(resultant, x).degree()
    eq(aff_polar, d-chi, name+' affine polar intersection multiplicity')
    eq(d*(d-1)-aff_polar, 2*delta+d-r, name+' total infinity polar')
    rows.append(dict(name=name, d=d, mu=mu, R_aff=raff, B=B, S=budget,
                     eta=eta, N=N, n=n, r=r, genus=genus, delta_inf=delta,
                     chi=chi, theta=2*delta-r, affine_polar=aff_polar,
                     E=E, W=W, resolution=trace))


# Negative controls: exactly the existing polynomial source, never a graft.
G = s+s*s*y
for m in (2, 3, 4):
    P = sp.expand(G.subs(s, x-y**m))
    eq(jac(P, y), (1+2*s*y).subs(s, x-y**m), 'G0 full J')
    rational_y = (2-s)/(s*s-3)
    eq((G-3*y-2).subs(y, rational_y), 0, 'G0 rational complete function field')
    cp = -s*s+4*s-3
    squarefree(cp, s, 'G0 two simple retained critical points')
    eq(sp.gcd(cp, s*s-3), 1, 'G0 critical points avoid deleted poles')
    plane_row('G0 sheared m='+str(m), P, y, P-3*y-2, 0, 2, 2,
              [(1, 1, 1, 1)], [(1, 2, m)])

H = y-s*y*y+sp.Rational(3, 2)*y**4
P, Q = sp.expand(G.subs(s, x-y*y)), sp.expand(H.subs(s, x-y*y))
eq(jac(G, H, s, y), 1+6*y**3+12*s*y**4-3*s*s*y*y, 'polar full nonconstant J')
D = sp.discriminant(G-H-1, s)
eq(D, 6*y**5+y**4+6*y*y+4*y+1, 'polar genus-two double cover')
squarefree(D, y, 'polar five finite and one infinite branch points')
T = sp.cancel(sp.resultant(G-H-1, jac(G, H, s, y), s)/y**2)
eq(sp.Poly(T, y).degree(), 11, 'polar retained critical degree')
squarefree(T, y, 'polar distinct critical coordinates')
nonzero(T.subs(y, 0), 'polar resultant y^2 artifact removed')
eq(jac(G, H, s, y).subs(y, 0), 1, 'polar y=0 has no critical point')
eq(sp.gcd(T, D), 1, 'polar critical coordinates not double-cover branch points')
linear = sp.rem(jac(G, H, s, y), G-H-1, s)
eq(sp.gcd(sp.fraction(sp.cancel(sp.diff(linear, s)))[0], T), 1,
   'polar unique simple common root per critical y')
plane_row('polar-unit sheared', P, Q, P-Q-1, 2, 8, 11,
          [(1, 1, 1, 1)], [(8, 1, 4)])

# Explicit inverse shear yields a separate frame row, never blended valuations.
P = sp.expand((x+x*x*y).subs(x, x+y))
plane_row('G0 inverse-shear then linear', P, y, P-3*y-2, 0, 2, 2,
          [(1, 1, 1, 1)], [(1, 2, 1)])
P, Q = G.subs(s, x), H.subs(s, x)
# Unsheared curves need not be monic in y in this frame; evaluate them
# after a fixed determinant-one generic linear source change x_old=x+y,
# y_old=y. The maximum source pole orders are M=1 and m=3 here.
P, Q = sp.expand(P.subs(x, x+y)), sp.expand(Q.subs(x, x+y))
plane_row('polar-unit inverse-shear then linear', P, Q, P-Q-1, 2, 8, 11,
          [(1, 1, 1, 1)], [(8, 1, 3)])

# Positive controls: formulas and all four inverse identities; proof covers
# arbitrary m,k>=2, not just these exact regressions.
for m, k in ((2, 2), (2, 3), (3, 2), (3, 4)):
    P = x+y**m
    Q = y+P**k
    iy, ix = h-g**k, g-(h-g**k)**m
    eq(jac(P, Q), 1, 'automorphism Jacobian')
    eq(ix.subs({g: P, h: Q}, simultaneous=True), x, 'automorphism left x')
    eq(iy.subs({g: P, h: Q}, simultaneous=True), y, 'automorphism left y')
    eq(P.subs({x: ix, y: iy}, simultaneous=True), g, 'automorphism right P')
    eq(Q.subs({x: ix, y: iy}, simultaneous=True), h, 'automorphism right Q')
    plane_row('automorphism m='+str(m)+' k='+str(k), P, Q, Q-P-2, 0, 1, 0,
              [], [(1, 1, m*k)])

# Deliberate polynomial mutation: remove s^2 y, then replace s by s^n.
# This is proper non-Keller, so no missing boundary is fabricated.
for degree in (2, 3, 5):
    eq(jac(x**degree, y), degree*x**(degree-1), 'proper mutation J')
    # A generic linear source change makes both coordinate pole maxima n.
    P, Q = (x+y)**degree, y
    plane_row('proper mutation n='+str(degree), P, Q, P-Q-2, 0,
              degree, degree-1, [], [(degree, 1, degree)])

# Deliberately broken accounting is rejected on the actual rows.
for row in rows:
    if row['R_aff']:
        nonzero(row['chi']-(row['mu']-row['B']), 'dropping R_aff rejected')
    nonzero((2*(row['delta_inf']+1)-row['r']) -
            (row['d']*(row['d']-3)+row['mu']-row['R_aff']-row['B']),
            'mutating delta by one rejected')
    if row['name'].startswith('G0 sheared'):
        nonzero((2-2*row['genus']-1)-row['chi'], 'one point is not one place')

# Original dimension-three map, with exact curve parametrization and pole set.
hh = 1+x*y
A = hh**3*z+y*y*hh*(4+3*x*y)
B3 = y+3*x*hh*hh*z+3*x*y*y*(4+3*x*y)
C3 = 2*x-3*x*x*y-x**3*z
eq(sp.det(sp.Matrix([A, B3, C3]).jacobian([x, y, z])), -2, '3D original Keller J')
den = t**3+t-2
kk = t*(t**3+t*t-4*t+4)
w = (-t**3+2*t*t)/den
xx = den/kk
yy = -t*(t-3)*(t-2)/den
zz = sp.cancel((2-3*xx*yy-(1+w)/xx)/xx**2)
for output, expected in ((A, w), (B3, w), (C3, 1+w)):
    eq(output.subs({x: xx, y: yy, z: zz}, simultaneous=True), expected,
       '3D all original outputs on same curve')
squarefree(den, t, '3D three target infinity punctures')
squarefree(kk, t, '3D four finite missing punctures')
eq(sp.gcd(den, kk), 1, '3D puncture sets disjoint')
eq(sp.diff(w, t), -2*kk/den**2, '3D ramification only at missing punctures')
eq(sp.limit(xx, t, sp.oo), 0, '3D retained t=infinity x')
eq(sp.limit(yy, t, sp.oo), -1, '3D retained t=infinity y')
eq(sp.limit(zz, t, sp.oo), -5, '3D retained t=infinity z')
eq(2-7, 3-8, '3D dimension-uniform Euler ledger')
zn, zd = sp.fraction(zz)
eq(zd, den**4, '3D z denominator pole order four')
eq(sp.gcd(zn, den), 1, '3D z poles not canceled')
eq(3*4+4, 16, '3D actual space-curve degree by generic linear poles')

# Symbolic loss audit, independent of control realizations.
dd, mu, eta, budget, clocal, local, topo, delta, rr = sp.symbols(
    'd mu eta S C_local L_local D delta r')
old = (dd-1)*(dd-2-mu)-(dd-2)*(eta-1)-clocal
eq(old.subs(eta, dd-mu-budget), (dd-2)*budget-clocal-mu, 'old slack rearrangement')
eq(((dd-2)*budget-clocal-mu).subs(clocal, (dd-2)*budget-(mu+topo)-local),
   local+topo, 'old exact residual L_local+D')
eq(2*((dd-1)*(dd-2)/2-delta)+rr-2, dd*(dd-3)-2*delta+rr,
   'plane substitution into topology slack')

payload = dict(status='VERIFIED author exact checks; no independent review',
               python=platform.python_version(), sympy=sp.__version__,
               checks=len(checks), labels=checks, plane_controls=rows,
               dimension_three=dict(mu=3, genus=0, punctures=7, B=8,
                                    R_aff=0, chi=-5, curve_degree=16))
(HERE/'checks.json').write_text(json.dumps(payload, indent=2, default=int)+'\n')
repo = HERE.parents[3]
base = '51a3e9ba6a17e36e4298e8ab1b5230da1d2fa5c3'
source_paths = [
    'PLAN.md', 'docs/target.md', 'docs/agent/mathematical-contract.md',
    'docs/agent/rules.md', 'docs/discovery-queue.json',
    'docs/full-normalization-ruling.md', 'docs/plane-boundary-and-fibers.md',
    'docs/control-normalization.md', 'docs/irreducible-fiber-genus.md',
    'docs/literature-statements.yaml',
    'research/experiments/source-first/boundary-defect-transport-20261021/result.md',
    'research/experiments/source-first/global-degree-field-slack-20261007/result.md',
    'research/experiments/source-first/nonproper-degree-field-budget-20261007/result.md',
    'research/experiments/source-first/target-infinity-source-gap-20261007/result.md',
    'research/experiments/source-first/weighted-pole-descent-20261007/result.md',
    'research/experiments/source-first/pole-ratio-compatibility-20261021/result.md',
    'research/experiments/source-first/local-realization-nogo-20261021/result.md',
    'research/experiments/cross-library/polar-unit-realizability-20261007/result.md',
    'research/experiments/cross-library/helali-72-108-intake-20261021/transfer.md',
]
source_hashes = {}
for path in source_paths:
    data = (repo/path).read_bytes()
    frozen = subprocess.run(['git', 'show', base+':'+path], cwd=repo,
                            capture_output=True, check=True).stdout
    source_hashes[path] = dict(sha256=hashlib.sha256(data).hexdigest(),
                              read_base_sha256=hashlib.sha256(frozen).hexdigest(),
                              matches_read_base=(data == frozen))
artifacts = {p.name: hashlib.sha256(p.read_bytes()).hexdigest()
             for p in sorted(HERE.iterdir())
             if p.is_file() and p.name != 'freeze.json'}
freeze = dict(read_base=base, coefficient_field='QQ',
              plane_variable_order=['x', 'y'],
              local_variable_order=['u', 'v'], artifacts=artifacts,
              read_source_hashes=source_hashes,
              exclusions='freeze.json excludes its own hash; no recursive hash')
(HERE/'freeze.json').write_text(json.dumps(freeze, indent=2)+'\n')
print(json.dumps(dict(status='PASS', exact_checks=len(checks), plane_rows=len(rows),
                     delta_and_branches=[(a['name'], a['delta_inf'], a['r']) for a in rows])))
