#!/usr/bin/env python3
"""Cross-model independent review by Claude Sonnet (script).
Independent derivation for R16_U3_POSITIVE_WEIGHT_DESCENT (Theorem PW),
using: (a) a random Keller-shaped instance built from tame generators,
(b) the Kummer control, (c) the common-power control,
(d) a direct linear-algebra re-derivation of the core mechanism
    (weighted Euler + vanishing leading Jacobian => power relation),
independent of the fan-propagation proof text in 03-legal-descent.md.
"""
import random
import json
import sympy as sp

x, y = sp.symbols('x y')

def jac(P, Q):
    return sp.expand(sp.diff(P, x) * sp.diff(Q, y) - sp.diff(P, y) * sp.diff(Q, x))

def weighted_degree(poly, a, b):
    p = sp.Poly(poly, x, y)
    if p.is_zero:
        return None
    return max(a * m[0] + b * m[1] for m in p.monoms())

def leading_form(poly, a, b):
    p = sp.Poly(poly, x, y)
    if p.is_zero:
        return sp.Integer(0)
    d = weighted_degree(poly, a, b)
    terms = [c * x**m[0] * y**m[1] for m, c in p.terms() if a * m[0] + b * m[1] == d]
    return sp.expand(sum(terms))

results = {}

# ---------------------------------------------------------------
# (a) Random Keller-shaped instances: compositions of tame generators
# ---------------------------------------------------------------
random.seed(20260919)

def random_tame_pair(steps=3, maxdeg=3, maxcoef=3):
    P, Q = x, y
    for _ in range(steps):
        choice = random.choice(['sx', 'sy', 'swap', 'scale'])
        if choice == 'sx':
            d = random.randint(2, maxdeg)
            c = random.randint(1, maxcoef)
            P, Q = sp.expand(P + c * Q**d), Q
        elif choice == 'sy':
            d = random.randint(2, maxdeg)
            c = random.randint(1, maxcoef)
            P, Q = P, sp.expand(Q + c * P**d)
        elif choice == 'swap':
            P, Q = Q, P
        else:
            c = random.choice([2, 3, -2])
            P, Q = sp.expand(c * P), Q
    return sp.expand(P), sp.expand(Q)

pw_checks = []
NTRIALS = 12
for trial in range(NTRIALS):
    P, Q = random_tame_pair()
    kappa = sp.simplify(jac(P, Q))
    assert kappa.free_symbols == set(), f"trial {trial}: Jacobian not constant: {kappa}"
    if kappa == 0:
        continue
    dP, dQ = sp.total_degree(sp.Poly(P, x, y)), sp.total_degree(sp.Poly(Q, x, y))
    if dP + dQ <= 2:
        continue
    found_relation = False
    for a in range(1, 5):
        for b in range(1, 5):
            if sp.gcd(a, b) != 1:
                continue
            Aw, Bw = leading_form(P, a, b), leading_form(Q, a, b)
            # try both orientations: Bw = c*Aw^m  or Aw = c*Bw^m
            for (F, G, Fname, Gname) in [(Aw, Bw, 'P', 'Q'), (Bw, Aw, 'Q', 'P')]:
                dF = weighted_degree(F, a, b) if F != 0 else None
                dG = weighted_degree(G, a, b) if G != 0 else None
                if dF is None or dF == 0:
                    continue
                for m in range(1, 7):
                    if dG != m * dF:
                        continue
                    # candidate ratio c = G / F^m must be a nonzero constant
                    ratio = sp.cancel(G / F**m)
                    ratio = sp.simplify(ratio)
                    if ratio.free_symbols == set() and ratio != 0:
                        c = ratio
                        found_relation = True
                        # perform the prescribed subtraction on ORDINARY degree
                        if Gname == 'Q':
                            newQ = sp.expand(Q - c * P**m)
                            d_before, d_after = dQ, sp.total_degree(sp.Poly(newQ, x, y)) if newQ != 0 else -1
                            newkappa = sp.simplify(jac(P, newQ))
                        else:
                            newP = sp.expand(P - c * Q**m)
                            d_before, d_after = dP, sp.total_degree(sp.Poly(newP, x, y)) if newP != 0 else -1
                            newkappa = sp.simplify(jac(newP, Q))
                        pw_checks.append({
                            'trial': trial, 'weight': (a, b), 'm': m,
                            'cancel': Gname, 'deg_before': d_before, 'deg_after': d_after,
                            'degree_dropped': d_after < d_before,
                            'jacobian_preserved': sp.simplify(newkappa - kappa) == 0,
                        })
    results[f'trial_{trial}'] = {
        'P': str(P), 'Q': str(Q), 'kappa': str(kappa),
        'deg_sum': dP + dQ, 'relation_found': found_relation,
    }

all_dropped = all(c['degree_dropped'] for c in pw_checks)
all_jac_preserved = all(c['jacobian_preserved'] for c in pw_checks)

print("=== (a) Random Keller-instance PW replay ===")
print(f"trials: {NTRIALS}, cancellations found: {len(pw_checks)}")
print(f"ALL degree_dropped: {all_dropped}")
print(f"ALL jacobian_preserved: {all_jac_preserved}")
if pw_checks[:3]:
    print("sample:", pw_checks[:3])

# ---------------------------------------------------------------
# (b) Kummer control: P = C^r, Q = C^s + Z/(r C^{r-1}), J(C,Z)=1
# ---------------------------------------------------------------
print("\n=== (b) Kummer control (rational, violates polynomiality) ===")
kummer_checks = []
for (C, Z) in [(x, y), (x + y**2, y), (x, x*y + y**3)]:
    if sp.expand(jac(C, Z)) != 1:
        continue
    for r, s in [(2, 3), (3, 5), (2, 5)]:
        Pk = sp.expand(C**r)
        Qk = sp.together(C**s + Z / (r * C**(r - 1)))
        Jk = sp.simplify(jac(Pk, Qk))
        is_poly = sp.fraction(sp.together(Qk))[1].is_number
        kummer_checks.append({
            'C': str(C), 'Z': str(Z), 'r': r, 's': s,
            'jacobian': str(Jk), 'jacobian_is_one': sp.simplify(Jk - 1) == 0,
            'Q_is_polynomial': is_poly,
        })
print(json.dumps(kummer_checks, indent=1))
kummer_ok = all(k['jacobian_is_one'] and not k['Q_is_polynomial'] for k in kummer_checks)
print("Kummer control behaves as claimed (J=1 exactly, Q not polynomial):", kummer_ok)

# ---------------------------------------------------------------
# (c) Common-power control: P = H^r, Q = beta*H^s  =>  J(P,Q) = 0
# ---------------------------------------------------------------
print("\n=== (c) Common-power control (zero Jacobian) ===")
cp_checks = []
for (u, v) in [(2, 3), (1, 4), (3, 5)]:
    for (r, s) in [(2, 3), (3, 4), (2, 4)]:
        H = x**u * y**v
        beta = sp.Rational(3, 2)
        Pc, Qc = sp.expand(H**r), sp.expand(beta * H**s)
        Jc = sp.expand(jac(Pc, Qc))
        cp_checks.append({'u': u, 'v': v, 'r': r, 's': s, 'jacobian_zero': Jc == 0})
print(json.dumps(cp_checks))
cp_ok = all(c['jacobian_zero'] for c in cp_checks)
print("Common-power control has identically zero Jacobian in all cases:", cp_ok)

# ---------------------------------------------------------------
# (d) Direct linear-algebra re-derivation of the core mechanism:
#     weighted-homogeneous A,B with J(A,B)=0 forces B = c*A^m
#     (independent method: solve the linear system on B's coefficients)
# ---------------------------------------------------------------
print("\n=== (d) Direct linear-algebra check of Euler+vanishing-Jacobian mechanism ===")
a_wt, b_wt = 1, 2
a0, a1, a2 = sp.symbols('a0 a1 a2')
A = a0 * x**4 + a1 * x**2 * y + a2 * y**2   # weighted degree 4 at weight (1,2)
m = 2
b0, b1, b2, b3, b4 = sp.symbols('b0 b1 b2 b3 b4')
B = b0*x**8 + b1*x**6*y + b2*x**4*y**2 + b3*x**2*y**3 + b4*y**4  # weighted degree 8

JAB = sp.expand(jac(A, B))
poly_JAB = sp.Poly(JAB, x, y)
coeffs_in_b = [sp.Poly(c, b0, b1, b2, b3, b4).as_expr() for c in poly_JAB.coeffs()]
sol = sp.linsolve(coeffs_in_b, b0, b1, b2, b3, b4)
sol = list(sol)[0] if sol else None
print("Solution space of J(A,B)=0 for B's coefficients (should be 1-dim, prop. to A^2):")
print(sol)

# compare to A^2's coefficient vector
A2 = sp.expand(A**2)
pA2 = sp.Poly(A2, x, y)
A2_coeffs = {m_: c for m_, c in pA2.terms()}
target_order = [(8,0), (6,1), (4,2), (2,3), (0,4)]
A2_vec = [A2_coeffs.get(t, 0) for t in target_order]
print("A^2 coefficient vector (same monomial order):", A2_vec)

# Check solution is proportional to A2_vec generically (substitute generic a0,a1,a2)
subs_generic = {a0: 2, a1: 3, a2: 5}
sol_num = [sp.simplify(s.subs(subs_generic)) if s is not None else None for s in sol] if sol else None
A2_vec_num = [sp.simplify(v.subs(subs_generic)) if hasattr(v, 'subs') else v for v in A2_vec]
print("Numeric solution (a0,a1,a2)=(2,3,5):", sol_num)
print("Numeric A^2 vector:                 ", A2_vec_num)
ratios = []
for sv, av in zip(sol_num, A2_vec_num):
    if av != 0:
        ratios.append(sp.nsimplify(sv / av) if sv is not None else None)
print("ratios b_i / (A^2)_i (should all be equal, the constant c):", ratios)
mechanism_ok = len(set(ratios)) == 1

print("\n=== SUMMARY ===")
summary = {
    'a_random_instance_all_degree_dropped': all_dropped,
    'a_random_instance_all_jacobian_preserved': all_jac_preserved,
    'a_num_cancellations_tested': len(pw_checks),
    'b_kummer_control_ok': kummer_ok,
    'c_common_power_control_ok': cp_ok,
    'd_euler_mechanism_gives_unique_power_relation': mechanism_ok,
}
print(json.dumps(summary, indent=1))
