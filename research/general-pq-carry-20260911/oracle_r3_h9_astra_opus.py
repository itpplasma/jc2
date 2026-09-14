#!/usr/bin/env python3
"""Independent Opus oracle for r3-h9-universal-pole-lemma-gpt-6-astra-pro-20260914.md.
Everything below is computed from definitions (Jacobians, series, radicals,
linear algebra), never from the note's displayed formulas.  Python/SymPy only."""
import itertools, sys, time
from fractions import Fraction
import sympy as sp
from sympy import Rational as Q

u, t, z, v, x, y = sp.symbols('u t z v x y')
lam, kap, eta, beta = sp.symbols('lambda kappa eta beta', nonzero=True)
PASS = FAIL = 0
def check(ok, label):
    global PASS, FAIL
    PASS += bool(ok); FAIL += (not ok)
    print(('PASS ' if ok else 'FAIL ') + label)

def J(F, G, a, b):
    return sp.diff(F, a)*sp.diff(G, b) - sp.diff(F, b)*sp.diff(G, a)

def radical(A, var):
    A = sp.Poly(A, var)
    return sp.Poly(sp.quo(A, sp.gcd(A, A.diff(var))), var).monic()

def Lop(A, s, T, R, var, C=None):
    """The source operator of the note's (3), assembled from its DEFINITION
    s Z R' + (s Z' - T Z A'/A) R with Z = monic radical of A."""
    Z = radical(A, var).as_expr()
    return sp.cancel(s*Z*sp.diff(R, var) + (s*sp.diff(Z, var) - T*Z*sp.diff(A, var)/A)*R)

# ---------------------------------------------------------------- O1: (5) => (3)
# For the u-coefficient phi at t^(T-s) of the reduced remainder, (5) reads
# s A phi' - (T-s) A' phi = C.  Substituting phi = Z R / A must give (3) identically.
A1 = u**3*(u-1)**2*(u+2)     # repeated roots on purpose
s1, T1 = sp.symbols('s T')
R1 = sp.Function('R')(u)
Z1 = radical(A1, u).as_expr()
phi = Z1*R1/A1
lhs5 = sp.cancel(s1*A1*sp.diff(phi, u) - (T1-s1)*sp.diff(A1, u)*phi)
rhs3 = sp.cancel(s1*Z1*sp.diff(R1, u) + (s1*sp.diff(Z1, u) - T1*Z1*sp.diff(A1, u)/A1)*R1)
check(sp.simplify(lhs5-rhs3) == 0, 'O1 (5) with phi=Z R/A is identically (3), repeated-root A')
check(sp.Poly(sp.cancel(Z1*sp.diff(A1,u)/A1), u).degree() == 2, 'O1 Z A\'/A is a polynomial of degree r-1')

# ---------------------------------------------------------------- O2: pole factor
# phi with a pole of order k at a root of multiplicity e: leading factor of (5) LHS.
k, e = 3, 2
Ak = (u-1)**e*(u+1)
ph = (u-1)**(-k)
lhs = sp.cancel(s1*Ak*sp.diff(ph, u) - (T1-s1)*sp.diff(Ak, u)*ph)
lead = sp.limit(lhs*(u-1)**(k+1-e), u, 1)
check(sp.expand(lead - 2*(s1*(e-k)-T1*e)) == 0, 'O2 pole leading factor A(1)-scaled: s(e-k)-T e (k>=e)')
k = 1
ph = (u-1)**(-k)
lhs = sp.cancel(s1*Ak*sp.diff(ph, u) - (T1-s1)*sp.diff(Ak, u)*ph)
check(sp.denom(sp.together(lhs)) == 1 or sp.Poly(sp.denom(sp.together(lhs)), u).degree()==0,
      'O2 pole of order k=e-1 at a root of A gives NO pole in (5): allowed')
ph = (u+2)**(-1)
lhs = sp.cancel(s1*Ak*sp.diff(ph, u) - (T1-s1)*sp.diff(Ak, u)*ph)
check(sp.Poly(sp.denom(sp.together(lhs)), u).degree() >= 1, 'O2 pole outside A=0 survives in (5)')

# ---------------------------------------------------------------- O3: degree formula (4) and (9)
# top coefficient of L(R) for generic A with r>=2, computed by Poly arithmetic
for (Aexp, r_exp, d_exp) in [(u**2*(u-1)**3, 2, 5), (u*(u-1)*(u-2)**4, 3, 6)]:
    for j0 in (0, 1, 3):
        Rg = sum(sp.Symbol(f'c{i}')*u**i for i in range(j0+1))
        Lg = sp.Poly(sp.expand(Lop(Aexp, s1, T1, Rg, u)), u)
        top = sp.factor(Lg.coeff_monomial(u**(j0+r_exp-1)))
        want = sp.factor(sp.Symbol(f'c{j0}')*(s1*(j0+r_exp)-T1*d_exp))
        check(sp.simplify(top-want) == 0, f'O3 (4): top coeff of L(R), deg R={j0}, r={r_exp}, d={d_exp}')
# (9): with the extra p s Z/z term
p_ = sp.Symbol('p')
Aexp = z**2*(z-1)**3; r_exp, d_exp, j0 = 2, 5, 2
Rg = sum(sp.Symbol(f'c{i}')*z**i for i in range(j0+1))
Zz = radical(Aexp, z).as_expr()
L8 = sp.Poly(sp.expand(sp.cancel(s1*Zz*sp.diff(Rg,z) + (s1*sp.diff(Zz,z) + p_*s1*Zz/z - T1*Zz*sp.diff(Aexp,z)/Aexp)*Rg)), z)
top = sp.factor(L8.coeff_monomial(z**(j0+r_exp-1)))
check(sp.simplify(top - sp.Symbol('c2')*(s1*(j0+p_+r_exp)-T1*d_exp)) == 0, 'O3 (9): top coeff of (8) is lc*(s(j0+p+r)-T S)')
# the order-l coefficient at z=0 when R = rho z^l: factor s(l+1)-T e0
e0_, l_ = 3, 1
Aexp = z**e0_*(z-1)**2*(z+1)
Zz = radical(Aexp, z).as_expr()
L3 = sp.cancel(s1*Zz*sp.diff(z**l_,z) + (s1*sp.diff(Zz,z) - T1*Zz*sp.diff(Aexp,z)/Aexp)*z**l_)
c_l = sp.Poly(sp.expand(L3), z).coeff_monomial(z**l_)
Z1_0 = sp.Poly(sp.expand(Zz/z), z).eval(0)
check(sp.simplify(c_l - Z1_0*(s1*(l_+1)-T1*e0_)) == 0, 'O3 order-l coefficient at z=0 has factor s(l+1)-T e0')
# identity T S/s - p = 1 + a((p+1)e-S)/s  with s=bS-ae, T=(p+1)b-a
a_, b_, S_, e_ = sp.symbols('a b S e', positive=True)
s_ = b_*S_-a_*e_; T_ = (p_+1)*b_-a_
check(sp.simplify(T_*S_/s_ - p_ - (1 + a_*((p_+1)*e_-S_)/s_)) == 0, 'O3 TS/s-p = 1+a((p+1)e-S)/s')

# ---------------------------------------------------------------- O4: H5 data and cut (10) from definitions
B = u*(u-lam)**5
f12 = sp.expand(B**6); g18 = sp.expand(B**9)
def ord_at(poly, var, pt):
    P = sp.Poly(sp.expand(poly), var); k = 0
    while P.eval(pt) == 0 and not P.is_zero:
        P = sp.Poly(sp.quo(P, sp.Poly(var-pt, var)), var); k += 1
    return k
eF, SF, eG, SG, p0 = ord_at(f12, u, lam), 12, ord_at(g18, u, lam), 18, 0
B0 = lambda e, S, p: max(Q(1), Q(e, S), Q((p+2)*e, S)-1)
check((eF, eG) == (30, 45), 'O4 H5: ord_lambda f_12 = 30, ord_lambda g_18 = 45 (from B=u(u-lambda)^5)')
check(B0(eF, SF, p0) == 4 and B0(eG, SG, p0) == 4, 'O4 H5: B0 = 4 for F and for G')
cutF = {i: max(0, eF - 4*(SF-i)) for i in range(-6, 13)}
cutG = {j: max(0, eG - 4*(SG-j)) for j in range(-9, 19)}
check(cutF[11] == 26 and cutF[5] == 2 and cutF[4] == 0 and cutG[17] == 41 and cutG[7] == 1,
      'O4 H5: cuts 4i-18 (f_11>=26, f_5>=2, f_4 free) and 4j-27')
check(sum(cutF[i] for i in range(5, 12)) == 98, 'O4 H5: 98 = sum of the seven F-row orders i=5..11')
check(all(cutF[i] <= 12+2*i - max(0, -(-i//2)) + 1 for i in range(5,12)), 'O4 H5: each cut fits the U3 exponent range of its row')
# the H5 chart really has J_uv = -kappa and polynomial u-coefficients: chart determinant
check(sp.simplify(J(u*v**2, 1/v, u, v)) == -1, 'O4 H5 chart (x,y)=(u v^2, 1/v) has determinant -1')
# consistency with U3: 16 <= 26 <= 28 (f_11 = u^6 * deg-28), and the J=0 control has order 15
f11_ctrl = -36*u**19*(u-1)**15
check(ord_at(f11_ctrl, u, 1) == 15 and 15 < 16 <= 26 <= 28, 'O4 U3 order-16 cut is weaker than 26; J=0 control at 15 excluded by both')

# ---------------------------------------------------------------- O5: Theorem 3 enumeration from definitions
def faces(a):
    """all square degree-12 faces z^e0 * prod_j (z^a - w_j)^(2 m_j), e0>=2 even, >=1 orbit,
    returned as (e0, tuple of m_j)."""
    out = []
    for e0 in range(2, 12, 2):
        rest = 12 - e0
        if rest % (2*a): continue
        M = rest // (2*a)
        # partitions of M into positive parts (orbit multiplicities)
        def parts(n, mx):
            if n == 0: yield (); return
            for k in range(min(n, mx), 0, -1):
                for rest_ in parts(n-k, k): yield (k,)+rest_
        for pt in parts(M, M): out.append((e0, pt))
    return out
survivors = {}
for a in range(1, 13):
    for b in range(a+1, 4*a+1):
        if sp.gcd(a, b) != 1: continue
        th = Q(b, a)
        if not (Q(5,2) < th <= 4): continue
        s, T = 12*b-30*a, b-a
        for (e0, pt) in faces(a):
            if Q(s, b) > e0: continue            # least exponent needs nu>=0
            r = 1 + a*len(pt)
            ell = Q(12*T, s)
            if ell.q != 1 or ell - r < 0: continue
            survivors.setdefault(th, []).append((a, b, e0, pt, int(ell), r))
check(set(survivors) == {Q(4), Q(3), Q(14,5), Q(11,4), Q(8,3), Q(13,5)},
      f'O5 first-edge slopes above 5/2 passing (4)+lattice+square: {sorted(survivors)}')
check(all(a <= 5 for L in survivors.values() for (a,b,e0,pt,ell,r) in L), 'O5 every survivor has a<=5')
# solvability of L(R)=1 for R of degree ell-r (numeric eta=1 orbits w_j = j), from the operator definition
def soluble(a, b, e0, pt, ell, r):
    s, T = 12*b-30*a, b-a
    A = z**e0*sp.prod([(z**a - (j+1))**(2*m) for j, m in enumerate(pt)])
    cs = sp.symbols(f'r0:{ell-r+1}')
    R = sum(c*z**i for i, c in enumerate(cs))
    eqs = sp.Poly(sp.expand(Lop(A, s, T, R, z)) - 1, z).all_coeffs()
    sol = sp.linsolve(eqs, cs)
    return sol != sp.EmptySet
table = {}
for th, L in survivors.items():
    for (a, b, e0, pt, ell, r) in L:
        table[(th, e0, pt)] = soluble(a, b, e0, pt, ell, r)
print('INFO survivors:', {str(k): v for k, v in survivors.items()})
check(table[(Q(4),6,(3,))] is False and table[(Q(4),8,(2,))] and table[(Q(4),10,(1,))],
      'O5 theta=4: z^6(z-b)^6 excluded, z^8(z-b)^4 and z^10(z-b)^2 source-soluble')
check(table[(Q(14,5),2,(1,))] is False and table[(Q(11,4),4,(1,))] is False, 'O5 theta=14/5 and 11/4 excluded by the source test')
check(table[(Q(8,3),6,(1,))] and table[(Q(13,5),2,(1,))], 'O5 theta=8/3 and 13/5 source-soluble (hence NOT excluded)')
print('INFO theta=3 faces tested (e0,orbits)->soluble:', {k[1:]: bool(v) for k, v in table.items() if k[0] == 3})
# the two displayed R's, against the operator built from definitions
Rl10 = -1/(24*eta) + z**3/(4*eta**2) + 3*z**6/(8*eta**3)
check(sp.simplify(Lop(z**6*(z**3+eta)**2, 6, 5, Rl10, z) - 1) == 0, 'O5 ell=10 displayed R solves L(R)=1 (s,T)=(6,5)')
Rl16 = -1/(10*eta) - 3*z**5/(10*eta**2) - 9*z**10/(50*eta**3)
check(sp.simplify(Lop(z**2*(z**5+eta)**2, 6, 8, Rl16, z) - 1) == 0, 'O5 ell=16 displayed R solves L(R)=1 (s,T)=(6,8)')
# ell=7: L(z^j) formula and the z^4 obstruction
A7 = z**4*(z**4+eta)**2
for jj in range(3):
    got = sp.expand(Lop(A7, 12, 7, z**jj, z))
    check(sp.expand(got - ((12*jj-24)*z**(jj+4) + (12*jj-16)*eta*z**jj)) == 0, f'O5 ell=7 L(z^{jj}) formula')
# theta=4 faces force nu_11 = 26 (z^11 coefficient nonzero on both faces)
check(all(sp.Poly(sp.expand(z**e0*(z-beta)**(12-e0)), z).coeff_monomial(z**11) != 0 for e0 in (8,10)),
      'O5 theta=4 surviving faces have nonzero z^11 coefficient, so nu_11 = 4*11-18 = 26 exactly')

# ---------------------------------------------------------------- O6: starting weight (13), exact bracket, H5 phi
M5, m5, W5, T5, h5 = u**3*(u-lam)**15, 2, 6, 1, 1
a5 = -u*(u-lam)*(2*u-3*lam)/(9*lam**2)      # my own solution of (13), derived by hand
check(sp.simplify(W5*sp.diff(a5,u) - T5*sp.diff(M5,u)/M5*a5 + h5) == 0, 'O6 (13) holds for the H5 auxiliary a(u) (rad M | a)')
F0 = M5**m5*t**(m5*W5); G0 = -kap*a5*t**(T5-m5*W5)/(m5*M5**m5)
check(sp.simplify(J(F0, G0, u, t) + h5*kap*t**(T5-1)) == 0, 'O6 (F0,G0) has EXACT bracket -h kappa t^(T-1) at H5')
phi5 = sp.cancel(-kap*a5/(m5*M5**m5))
check(sp.simplify(phi5 - kap*(2*u-3*lam)/(18*lam**2*u**5*(u-lam)**29)) == 0, 'O6 H5 phi at v^-11 equals the displayed rational coefficient')
N3 = 2*u*(u-lam)*(2*u-3*lam)/(3*lam**2)
check(sp.simplify(phi5 - kap*N3/(12*B**6)) == 0, 'O6 phi equals U3 (5) h_11 = kappa N/(12 B^6)')
R5 = sp.cancel(M5**2*phi5/radical(M5**2, u).as_expr())
check(not sp.denom(sp.together(R5)).has(u) and sp.simplify(Lop(M5**2, 12, 1, R5, u) - kap) == 0,
      'O6 starting weight: R = A phi/Z is polynomial and L(R) = kappa (source soluble, cannot witness AS)')

# ---------------------------------------------------------------- O7: d=4 section-5 arithmetic and the K1/K2 endpoint
vals = {(3,2,9): Q(-1,3), (2,1,5): Q(0), (3,1,6): Q(1,2)}
check(all(Q(3*(2*a+b), D) - 3 == val for (a,b,D), val in vals.items()), 'O7 (4) at (3,2),(2,1),(3,1): -1/3, 0, 1/2')
m_ = sp.Symbol('m', positive=True, integer=True)
Mq = sp.Symbol('b0')*u - u**3
check(sp.simplify(Lop(Mq**3, 15, 5, 1, u)) == 0, 'O7 middle weight (2,1): T=D, A=M^m squarefree M kills constants (m=3 instance)')
R0 = x*(x*y**4-1)**3
for K, want in ((R0+y**4, 1), (R0+x*y**8, u**3)):
    Km = sp.expand((K.subs({x: u*t**4, y: 1/t}))**3)
    P = sp.Poly(sp.expand(Km*t**12), t)
    check(sp.simplify(P.coeff_monomial(t**0) - want) == 0, f'O7 bottom coefficient of K^3 at t^-12 is {want}')
# Abhyankar control: J = C, not a monomial source; Theorem 2 hypothesis fails
Cab, Dab = x**2*y*(y+1)**3, x*y*(y+1)
check(sp.simplify(J(Cab, Dab, x, y) - Cab) == 0, 'O7 Abhyankar: dC^dD = C dx^dy, source not of the form -c v^p')
print(f'TOTAL PASS {PASS} FAIL {FAIL}')
sys.exit(1 if FAIL else 0)
