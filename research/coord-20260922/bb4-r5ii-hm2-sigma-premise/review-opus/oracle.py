# Reviewer oracle (fresh, not the author). Different code path from smooth_cap_check.py:
# (1) own enumeration driven by (L0,(r,s),cone divisors,g,e1|gL0-1,e2|L0-1), no import of bb1/bb3;
#     mu from the BASE relation, then the sign-forced Euler identity Pi*E_fill = -1 checked directly
#     (not the closed form (4.4'')); n_2 from solving the rational transfer sum m_j = mu/(rs) h.
# (2) Gauss linking integrals for fibres of the (A,-B) S^3 action (|lk| rule, sign).
# (3) sympy: V-(2g-2) per Seifert pattern as rational functions.
import sys; sys.dont_write_bytecode = True
from fractions import Fraction as F
from math import gcd, prod
from itertools import combinations
import numpy as np, sympy as sp


res = {}; viol = []
conelists = [()] + [(A,) for A in range(2, 14)] + [c for c in combinations(range(2, 14), 2) if gcd(*c) == 1]
for L0 in range(5, 1300):
    rs_list = [(r, L0 - r) for r in range(2, L0) if r < L0 - r and gcd(r, L0 - r) == 1]
    for cones in conelists:
        t = len(cones); D = prod(cones)
        if not any(all(r % A == 0 or s % A == 0 for A in cones) for r, s in rs_list): continue
        for a2 in range(1, 41):
            if (L0 - 1) % a2: continue
            e2 = (L0 - 1) // a2
            for g in range(2, 13):
                for a1 in range(1, 41):
                    if (g * L0 - 1) % a1: continue
                    e1 = (g * L0 - 1) // a1
                    if t + (a1 > 1) + (a2 > 1) > 2 or g > e1 - 1: continue
                    mu_rs = F(e1 + e2 - t + sum(F(1, A) for A in cones), L0)   # base relation: mu/(rs)
                    Ef = mu_rs - F(g, a1) - F(1, a2)
                    Pi = D * a1 * a2
                    if Pi * Ef != -1: continue            # |H1(S3)|=1, sign forced
                    if (1 - D * a1) % a2 or (1 - g * D * a2) % a1: continue
                    c1, c2 = F(1, a1) / Ef, F(1, a2) / Ef   # h = c1 l1 + c2 l2 from m1+m2=(mu/rs)h
                    n2 = (c2 + 1) / a2                   # h = a2 m2 - l2, m2 = ell2 + n2 l2
                    V = n2 + (e2 - 1)
                    genuine = list(cones) + ([a1] if a1 > 1 else [])
                    gen = 0 if (a2 > 1 or len(genuine) <= 1) else (genuine[0] - 1) * (genuine[1] - 1) // 2
                    key = (t, cones, a1, a2, g, L0, e1, e2)
                    mu_int = any((mu_rs * r * s).denominator == 1 for r, s in rs_list
                                 if all(r % A == 0 or s % A == 0 for A in cones))
                    res[key] = (n2, V, gen, mu_int)
                    if not (n2.denominator == 1 and V > 2 * gen - 2): viol.append(key)
print('classes', len(res), 'maxL0', max(k[5] for k in res), 'violations(adjunction holds)', len(viol))
print('mu integral in', sum(v[3] for v in res.values()), 'classes')
print('min V-(2g-2)', min(v[1] - 2 * v[2] + 2 for v in res.values()))
for k in [(0, (), 5, 4, 4, 9, 7, 2), (0, (), 7, 2, 4, 9, 5, 4)]:
    print('mu20', k, 'n2,V,g =', [str(x) for x in res[k][:3]])

# (2) Gauss linking of fibres of (z1,z2)->(e^{iA th} z1, e^{-iB th} z2) on S3, stereographic to R3.
def curve(A, B, rho, phase, N=4000):
    th = np.linspace(0, 2 * np.pi, N, endpoint=False)
    if rho == 1:   z1, z2 = np.exp(1j * A * th / A), 0 * th        # order-A axis, winds once
    elif rho == 0: z1, z2 = 0 * th, np.exp(-1j * th)               # order-B axis
    else:
        z1 = np.sqrt(rho) * np.exp(1j * (A * th + phase)); z2 = np.sqrt(1 - rho) * np.exp(-1j * B * th)
    x = np.stack([z1.real, z1.imag, z2.real, z2.imag], 1)
    return x[:, :3] / (1 - x[:, 3:4])
def lk(P, Q):
    dP = np.roll(P, -1, 0) - P; dQ = np.roll(Q, -1, 0) - Q
    Pm = P + dP / 2; Qm = Q + dQ / 2; tot = 0.0
    for i in range(0, len(P), 1):
        R = Pm[i] - Qm; n = np.linalg.norm(R, axis=1) ** 3
        tot += np.sum(np.einsum('kj,kj->k', np.cross(dP[i][None, :], dQ), R) / n)
    return tot / (4 * np.pi)
for A, B in ((2, 3), (3, 5), (1, 4)):
    h1 = curve(A, B, 0.5, 0.3, 1500); h2 = curve(A, B, 0.3, 1.1, 1500)
    ax = curve(A, B, 1, 0, 1500)
    print('(A,B)=', (A, B), 'lk(h,h\')=%.3f' % lk(h1, h2), 'lk(h,axisA)=%.3f' % lk(h1, ax))

# (3) symbolic pattern inequalities, V = D a1 (t - sum 1/A) + D - 1 from L0 formula and n2=(1-D a1)/a2
A, B, a1, a2 = sp.symbols('A B a1 a2', positive=True)
def V(t, cones, a1_, a2_):
    D = prod(cones) if cones else 1
    L0 = D * a1_ * a2_ * (t - sum(sp.Integer(1) / c for c in cones) + sp.Integer(1) / a1_ + sp.Integer(1) / a2_)
    return sp.simplify((1 - D * a1_) / a2_ + (L0 - 1) / a2_ - 1)
pats = {'(0,a1>1,a2=1) unknot': (V(0, [], a1, 1), -2), '(1,a1=1,a2=1) unknot': (V(1, [A], 1, 1), -2),
        '(1,a1>1,a2=1) T(A,a1)': (V(1, [A], a1, 1), (A - 1) * (a1 - 1) - 2),
        '(2,1,1) T(A,B)': (V(2, [A, B], 1, 1), (A - 1) * (B - 1) - 2),
        '(a2>1) t=0': (V(0, [], a1, a2), -2), '(1,a1=1,a2>1)': (V(1, [A], 1, a2), -2),
        }
print('(0,a1=1,a2=1): L0 = Pi*(1/a1+1/a2) = 2 < 5, empty')
for k, (v, rhs) in pats.items(): print(k, 'V =', sp.factor(v), ' V-(2g-2) =', sp.factor(sp.simplify(v - rhs)))

# (4) set-level comparison with bb1 enum_hm2.py (run as a separate process, output parsed)
import subprocess, ast
src = open('/home/ert/proj/jc2/research/coord-20260922/bb1-r5ii-multiprime-singular/enum_hm2.py').read()
src = src.replace("for z in sorted(out, key=lambda z: (z[5], z))[:12]: print(z)", "print(repr([z[:8] for z in out]))")
o = subprocess.run([sys.executable, '-c', src], capture_output=True, text=True, timeout=100).stdout.splitlines()[-1]
theirs = set(ast.literal_eval(o)); print('set equal to bb1 enum_hm2 list:', theirs == set(res), len(theirs))
