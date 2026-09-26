"""Independent exact local controls; no actual Keller source is constructed."""
import itertools
import json
import math
from pathlib import Path
import sympy as s

checks = []
def check(name, condition):
    assert condition, name
    checks.append(name)

u, c, a, b, d, t, z, P, T = s.symbols('u c a b d t z P T')
def jac(f, h):
    return s.expand(s.diff(f, u)*s.diff(h, c)-s.diff(f, c)*s.diff(h, u))
def groebner(expressions, variables):
    return s.groebner(expressions, *variables, domain=s.QQ)
def same_ideal(left, right, variables):
    gl, gr = groebner(left, variables), groebner(right, variables)
    return all(gr.reduce(f)[1] == 0 for f in left) and all(gl.reduce(f)[1] == 0 for f in right)
def full_minors(relations, pair, variables, substitution):
    matrix = s.Matrix([[s.diff(f, v) for v in variables] for f in relations+pair])
    n = len(variables)
    return [s.expand(matrix[list(rows), :].det().subs(substitution, simultaneous=True))
            for rows in itertools.combinations(range(matrix.rows), n)]

# Full presentation minors, independently of the candidate's cofactor formula.
rel = [a*d-b*b]
F, G = d*d+4*b, d**3+6*b*d+6*a
sub = {a:u*u, b:u*c, d:c*c}
f, g = F.subs(sub), G.subs(sub)
check('finite_control_full_J', jac(f,g) == -48*u*u)
check('finite_control_branch_c_zero', g.subs(c,0) == 6*u*u)
check('finite_control_other_branch', s.expand(g.subs(u,-c**3/4)) == -c**6/8)
finite_minors = full_minors(rel, [F,G], [a,b,d], sub)
nonfinite_minors = full_minors(rel, [a,-24*b], [a,b,d], sub)
check('finite_full_Fitt0', same_ideal(finite_minors, [u*u], [u,c]))
check('same_J_nonfinite_same_Fitt0', same_ideal(finite_minors, nonfinite_minors, [u,c]))
brackets = [jac(v,h) for v in [u*u,u*c,c*c] for h in [f,g]]
check('finite_derivative_image_maximal_ideal', same_ideal(brackets, [u*u,u*c,c*c], [u,c]))
check('finite_derivative_image_proper', all(h.subs({u:0,c:0}) == 0 for h in brackets))
check('smooth_finite_derivative_image_unit', jac(u,c) == 1 and jac(u**3,c) == 3*u*u)

# A full-J mutation with the same generic u-order must change the ideal.
mutant_pair = [a, -24*b*d]
mutant_minors = full_minors(rel, mutant_pair, [a,b,d], sub)
check('mutation_generic_u_order_unchanged', jac(u*u,-24*u*c**3) == -144*u*u*c*c)
check('mutation_Fitt0_changes', not same_ideal(finite_minors, mutant_minors, [u,c]))

# Non-Gorenstein scalar order-three quotient, with nonfinite exact-J control.
w = s.symbols('w0:4')
rels3 = [w[0]*w[2]-w[1]**2, w[0]*w[3]-w[1]*w[2], w[1]*w[3]-w[2]**2]
sub3 = dict(zip(w, [u**3,u*u*c,u*c*c,c**3]))
minors3 = full_minors(rels3, [w[0],w[1]], list(w), sub3)
check('scalar_three_full_Fitt0', same_ideal(minors3, [u**6,u**5*c,u**4*c*c], [u,c]))
check('scalar_three_hull_is_strict', not same_ideal(minors3, [u**4], [u,c]))
point_gb = groebner([s.cancel(h/u**4) for h in minors3 if h != 0], [u,c])
check('scalar_three_point_length', point_gb.reduce(u*u)[1] == 0 and
      point_gb.reduce(c*c)[1] == 0 and
      sum(point_gb.reduce(u**i*c**j)[1] != 0 for i in range(2) for j in range(2)) == 3)

# Semigroup enumeration checks the canonical generators and wedge coefficients.
semigroup_cases = 0
for order in range(2,14):
    for residue in range(1,order):
        if math.gcd(order,residue) != 1:
            continue
        H = [(i,j) for i in range(order+1) for j in range(order+1)
             if (i or j) and (i-residue*j) % order == 0]
        def decomposable(v):
            return any(h != v and h[0] <= v[0] and h[1] <= v[1] for h in H)
        hilbert = [h for h in H if not decomposable(h)]
        interior = [h for h in hilbert if h[0] and h[1]]
        check(f'canonical_generators_{order}_{residue}', all(
            any(h[0] <= i and h[1] <= j for h in interior)
            for i in range(1,3*order+1) for j in range(1,3*order+1)
            if (i-residue*j) % order == 0))
        check(f'wedge_independent_coefficients_{order}_{residue}', all(
            (x[0]+y[0],x[1]+y[1]) not in interior for x in H for y in H
            if x[0]*y[1]-x[1]*y[0]))
        semigroup_cases += 1

def valuation(expr):
    num, den = s.fraction(s.cancel(expr))
    if num == 0:
        return math.inf
    return min(m[0] for m in s.Poly(num,t).monoms())-min(m[0] for m in s.Poly(den,t).monoms())

# Rational differentiation from the inverse matrix, including mixed words.
for e in [1,2,3,5]:
    H = z+t**e*(1+z+t)
    ht, hz = s.diff(H,t), s.diff(H,z)
    du = lambda f: s.cancel(s.diff(f,t)/ht)
    dv = lambda f: s.cancel(s.diff(f,z)-hz*s.diff(f,t)/ht)
    original = t*(2+z+z*t)+t**3
    values = [original]
    for k in range(1,4):
        values = [op(v) for v in values for op in [du,dv]]
        orders = [valuation(v) for v in values]
        check(f'all_words_{e}_{k}', min(orders) == (1-k*e if e>1 else 0))
    check(f'commutation_{e}', s.cancel(du(dv(original))-dv(du(original))) == 0)
normal = lambda f: s.cancel(s.diff(f,t)/(2*t))
check('power_rule_mutation_rejected', normal(normal(t)) == -1/(4*t**3) and valuation(t*t*normal(normal(t))) == -1)
check('valuation_one_hypothesis_necessary', normal(normal(t*t)) == 0)

# Minimal polynomial and norm by resultants; numerator change by differentiation.
for e in [2,3,5]:
    for n in [1,2,4]:
        aa = P-1
        minimal = s.resultant(t**e-P, T-aa**n*t, t)
        check(f'shear_minimal_{e}_{n}', s.expand(minimal-(T**e-P*aa**(n*e))) == 0)
        D0 = e*e*t**(2*(e-1))
        DN = aa**(n*(e-1))*D0
        norm0 = s.resultant(t**e-P,D0,t)
        normn = s.resultant(t**e-P,DN,t)
        check(f'shear_norm_{e}_{n}', s.expand(normn-aa**(n*e*(e-1))*norm0) == 0)
        delta = lambda h: s.cancel(s.diff(h,t)/(e*t**(e-1)))
        raw = delta((t**e-1)**n*t)
        expected = (t**e-1)**n*delta(t)+n*(t**e-1)**(n-1)*t
        check(f'shear_numerator_{e}_{n}', s.cancel(raw-expected) == 0)
        check(f'omit_correction_rejected_{e}_{n}', s.cancel(raw-(t**e-1)**n*delta(t)) != 0)
        check(f'missing_prime_order_preserved_{e}_{n}', valuation(DN.subs(P,t**e)) == valuation(D0))

result = {'status':'PASS', 'check_count':len(checks), 'checks':checks,
          'semigroup_cases':semigroup_cases, 'sympy':s.__version__,
          'coefficient_field':'QQ (rational functions for derivative controls)',
          'scope':'Exact bounded local controls; universal conclusions rest on the written audit.'}
Path(__file__).with_name('controls.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k != 'checks'},indent=2))
