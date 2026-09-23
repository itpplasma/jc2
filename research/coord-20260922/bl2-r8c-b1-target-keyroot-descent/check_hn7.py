#!/usr/bin/env python3
"""bl2 target-keyroot descent, first checkpoint h_N=7 (row 8c (b1), (N) leaf (3,7,4)).
Exact checks (sympy + pure integer second paths). Run: timeout 120 python3 check_hn7.py
Parts:
 A  twig data at h_N=7 (TD(iii) recursion, z=2m, z'=3m) and the NQ(ii) L0 filter
 B  weight -7 homogeneous generators of v_N=(4,-19) allowed by the E3=(1,-5) pole bound
 C  weight-rho homogeneous G with J(f^6u^2,G)=0 (sympy) vs Hamiltonian integer formula
 D  the rho=-22 solution and the L0 monomial u^2 of R=P^3-lam Q^2
 E  the contradiction window (-42,-38] and the level-2 target data for rho=-22,-28,-35
 F  controls: graded C x C* pair, Morrow
"""
import sys
import sympy as sp

f, u, lam, c, cp, a, b, p0 = sp.symbols('f u lam c cp a b p0')
ok = True


def check(cond, msg):
    global ok
    print(('PASS ' if cond else 'FAIL ') + msg)
    ok = ok and bool(cond)


def vN(i, j):
    return 4 * i - 19 * j


def vE3(i, j):
    return i - 5 * j


# ---- A ----
sols = []
for m1 in range(6):
    for m2 in range(6):
        for m3 in range(12):
            z, zp = (2 * m1, 2 * m2, 2 * m3), (3 * m1, 3 * m2, 3 * m3)
            p1, q1 = 2, 3
            p2, q2 = p1 + z[0], q1 + zp[0]
            p3, q3 = 2 * p2 - p1 + z[1], 2 * q2 - q1 + zp[1]
            pN, qN = 4 * p3 - p2 + z[2], 4 * q3 - q2 + zp[2]
            if pN == 14:
                sols.append(((m1, m2, m3), (p2, p3, pN), (q2, q3, qN)))
print('A: data with p_N=14:', sols)
check(len(sols) == 2 and all(s[2][2] == 21 for s in sols), 'A: exactly two data, q_N=21')
surv = []
for mm, pp, qq in sols:
    # degree d of P(0,u) (resp. Q(0,u)) needs v_E3(u^d)=-5d>=-p3 and v_N(u^d)=-19d>=-pN
    dP = min(pp[1] // 5, pp[2] // 19)
    dQ = min(qq[1] // 5, qq[2] // 19)
    print('   m=%s p=%s q=%s  max deg P(0,u)=%d  max deg Q(0,u)=%d' % (mm, pp, qq, dP, dQ))
    if dP >= 1 or dQ >= 1:  # NQ(Q1): F does not contract L0
        surv.append((mm, pp, qq, dP, dQ))
check(len(surv) == 1 and surv[0][0] == (0, 1, 0) and surv[0][3:] == (0, 1),
      'A: NQ(ii) leaves only m=(0,1,0): P const on L0, deg Q(0,u)=1')
p3 = surv[0][1][1]

# ---- B ----
gens = [(i, j) for j in range(0, 60) for i in range(0, 400) if vN(i, j) == -7]
allowed = [g for g in gens if 2 * vE3(*g) >= -p3]
print('B: weight -7 monomials (j<60):', gens[:4], '... allowed by E3 bound:', allowed)
check(allowed == [(3, 1)], 'B: m = gamma f^3 u (E3 bound kills f^3u t^k, k>=1)')
check(sp.gcd(3, 1) == 1, 'B: f^3u is not a proper power (radical weight -7)')

# ---- C ----
Pin = c * (f**3 * u)**2


def jac(A, B):
    return sp.expand(sp.diff(A, f) * sp.diff(B, u) - sp.diff(A, u) * sp.diff(B, f))


kerdims, kerdims2 = {}, {}
for rho in range(-41, -21):
    mons = [(i, j) for j in range(0, 12) for i in range(0, 80) if vN(i, j) == rho]
    cs = sp.symbols('g0:%d' % max(1, len(mons)))
    G = sum(cs[k] * f**i * u**j for k, (i, j) in enumerate(mons))
    Jx = sp.Poly(jac(Pin, G), f, u)
    eqs = [co for co in Jx.coeffs()]
    sol = sp.linsolve(eqs, cs[:len(mons)]) if mons else {()}
    free = 0
    if mons:
        s0 = list(sol)[0]
        free = len(set().union(*[e.free_symbols for e in s0]) & set(cs[:len(mons)]))
    kerdims[rho] = free
    # second path: Hamiltonian of f^6u^2 on f^i u^j is (6j-2i) f^(i+5) u^(j+1)
    kerdims2[rho] = sum(1 for (i, j) in mons if 6 * j - 2 * i == 0)
print('C: kernel dims by rho (sympy):', {r: d for r, d in kerdims.items() if d})
check(kerdims == kerdims2, 'C: sympy kernel dims = Hamiltonian integer count for all rho in [-41,-22]')
check(all(kerdims[r] == (1 if r % 7 == 0 else 0) for r in kerdims),
      'C: J(in P, G)=0 has a solution iff 7 | rho, and then G = r (f^3u)^(-rho/7)')

# ---- D ----
mons = [(i, j) for j in range(0, 12) for i in range(0, 80) if vN(i, j) == -22]
cs = sp.symbols('h0:%d' % len(mons))
G = sum(cs[k] * f**i * u**j for k, (i, j) in enumerate(mons))
eq = sp.Poly(jac(Pin, G) + 2 * lam * cp * (f**3 * u)**3, f, u).coeffs()
s22 = sp.solve(eq, cs, dict=True)
print('D: rho=-22 monomials', mons, 'solution', s22)
check(len(s22) == 1 and sp.simplify(s22[0][cs[0]] + lam * cp / (2 * c)) == 0,
      'D: rho=-22 forces in_N R = -(lam c\'/2c) f^4 u^2 (monomial)')
R0 = sp.expand(p0**3 - lam * (a + b * u)**2)
check(sp.Poly(R0, u).coeff_monomial(u**2) == -lam * b**2,
      'D: R(0,u)=P(0,u)^3-lam Q(0,u)^2 has u^2-coefficient -lam b^2 != 0 (lam=A0(0)^3!=0, b!=0)')
check(vN(0, 2) == -38, 'D: v_N(u^2) = -38, so v_N(R) <= -38 (monomial valuation, no cancellation)')

# ---- E ----
window = list(range(-41, -37))  # TD(ii): v_N(R) > 3 v_N(P) = -42 ; L0: v_N(R) <= -38
bad = [r for r in window if r >= -22 or kerdims[r] > 0]
print('E: window for v_N(R):', window, ' admissible (rho>=-22 or dependent in R):', bad)
check(bad == [], 'E: no admissible v_N(R): h_N=7 has no Keller realisation')
# level-2 target data of the would-be candidates (for the record): nu(e)=7, A_loc=a(N)+6h=27
for rho in (-22, -28, -35):
    ny = rho + 42
    print('E: rho=%d: nu(e)=7 nu(y)=%d A_loc=27 monomial-in-(e,y)=%s; after key-root steps nu(y\')=20,'
          ' o=gcd(7,20)=%d, a(D\')=7+20-42=%d' % (rho, ny, 7 + ny == 27, sp.gcd(7, 20), 7 + 20 - 42))
check(7 + 20 - 42 == -15, "E: (V) a(N)=o a(D') holds with o=1 at the level-2 divisor: (V) alone is silent")

# ---- F ----
l1 = 1
P0, Q0 = u**2, u**3 + l1 * f / u
check(sp.simplify(jac(P0, Q0)) == -2 * l1, 'F: graded control J(P0,Q0)=-2 lam (constant)')
check(sp.simplify(P0.subs(f, 0)) == u**2, 'F: graded control: P0(0,u)=u^2 nonconstant, so it fails'
      ' at the step "p_N=14<19 => P const on L0" (no N of weight (4,-19))')
check(sp.simplify((P0**3 - Q0**2).subs(f, 0)) == 0, 'F: graded control: R0(0,u)==0 (no u^2 monomial)')
g = f**4 * u - 2 * f
check(jac(g**2, g**3) == 0, 'F: Morrow J=0: the step J(P,R)=-2 lam Q loses its nonzero right side')

print('ALL PASS' if ok else 'SOME FAIL')
sys.exit(0 if ok else 1)
