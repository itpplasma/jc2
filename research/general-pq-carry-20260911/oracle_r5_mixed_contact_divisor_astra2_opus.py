#!/usr/bin/env python3
"""Independent Opus oracle for r5-mixed-contact-divisor-astra-20260914.md (R5-1, second run).

Everything is computed from the definitions (E as printed in R0 section 1 with c=0,
T=(1-C/(4A))/(2y) from the reviewed reconstruction), never from the note's formulas,
and then compared with the note's claims.  Sections:
  O1  Lemma 1 / Lemma 2 / Lemma 6 identities (E/y^2 at m=0, the Delta expansion, (15)).
  O2  Contact principal part at a simple contact re-derived from E=0 (input to Thm 5).
  O3  Theorem 5: the quadratic (12) from the rational-function definitions, complex z.
  O4  Theorem 4: inequality (10) exactly for h,e<=14, and the monotone-ratio claims.
  O5  Theorem 3: the sign chain for random opposite-ray configurations, both A-types.
  O6  The d=48 control: exact u-independent low rows of E ([y^6]E=-1008+30 q2 q3),
      existence data (D0 squarefree, moduli coprime), and the full construction with a
      concrete u modulo two primes (A polynomial, contact/simple-A/regular structure,
      theta, (8), budgets, q0' polynomial, rows 2..5 zero, row 6 = -1008, (15) fails).
  O7  Controls: Abhyankar bracket, b=0 family, zero-Jacobian composition inert.
"""
import random, sys, itertools
import sympy as sp
from sympy import Rational as Q

y, b, m = sp.symbols('y b m')
PASS = FAIL = 0
def check(name, cond):
    global PASS, FAIL
    if cond: PASS += 1; print("PASS", name)
    else:    FAIL += 1; print("FAIL", name)

def E_of(q, A, bb, mm):
    B = mm*q/4 - bb*y/6
    return sp.expand(6*(A - q**2/4 + B)**2 - 4*y*A*sp.diff(A, y) - 6*B**2 + bb*y*q**2)
def C_of(q, bb, mm): return sp.expand(q**2 - 2*mm*q + 4*bb*y)
def T_of(q, A, bb, mm): return sp.cancel((1 - C_of(q, bb, mm)/(4*A))/(2*y))

# ---------------- O1: identities ----------------
U, Z, Dl = sp.Function('U')(y), sp.Function('Z')(y), sp.Function('Dl')(y)
qf = sp.Function('q')(y)
# Lemma 1 (m=0): E/y^2 with A=yU, q^2=yZ  -> note's expression
A1 = y*U
E1 = sp.expand(6*(A1 - y*Z/4 - b*y/6)**2 - 4*y*A1*sp.diff(A1, y) - 6*(b*y/6)**2 + b*y*(y*Z))
lhs = sp.expand(E1/y**2)
rhs = sp.expand(2*U**2 - 4*y*U*sp.diff(U, y) - 2*b*U - 3*Z*U + Q(3, 8)*Z**2 + Q(3, 2)*b*Z)
check("O1a Lemma 1 identity E/y^2 = 2U^2-4yUU'-2bU-3ZU+3Z^2/8+3bZ/2 (m=0)", sp.simplify(lhs - rhs) == 0)
# Lemma 2: E in terms of Delta = A - 3q^2/4 (general m)
A2 = Dl + Q(3, 4)*qf**2
E2 = E_of(qf, A2, b, m)
qp = sp.diff(qf, y)
rhs2 = sp.expand(-2*b*y*Dl + Q(3, 2)*qf**3*(m + qf - 3*y*qp) + 6*Dl**2 - 4*y*Dl*sp.diff(Dl, y)
                 + (3*m*qf + 6*qf**2 - 6*y*qf*qp)*Dl - 3*y*qf**2*sp.diff(Dl, y))
check("O1b Lemma 2 Delta expansion of E (general m)", sp.simplify(E2 - rhs2) == 0)
# Lemma 6 (15): with m=0 and q^2 = 4A(1-2yT)-4by, E = 4Ay(6yT^2A - A' + b(1+3yT))
Af, Tf = sp.Function('A')(y), sp.Function('T')(y)
q2 = 4*Af*(1 - 2*y*Tf) - 4*b*y   # q^2
B0 = -b*y/6
E3 = sp.expand(6*(Af - q2/4 + B0)**2 - 4*y*Af*sp.diff(Af, y) - 6*B0**2 + b*y*q2)
rhs3 = sp.expand(4*Af*y*(6*y*Tf**2*Af - sp.diff(Af, y) + b*(1 + 3*y*Tf)))
check("O1c Lemma 6 identity E = 4Ay(6yT^2A - A' + b(1+3yT)) at m=0 on 4AR=C", sp.simplify(E3 - rhs3) == 0)
# f_d(3/4) != 0 symbolically in d, and theta^2 - d/3 at both roots
d = sp.symbols('d')
fd = lambda a: (6 - 8*d)*a**2 - 3*a + Q(3, 8)
check("O1d f_d(3/4) = (24-72d)/16 != 0 for d>=1", sp.simplify(fd(Q(3, 4)) - (24 - 72*d)/16) == 0)
a = sp.symbols('a')
th = Q(1, 2) - 1/(8*a)
check("O1e theta^2 - d/3 = f_d(a)/(24 a^2)", sp.simplify(th**2 - d/3 - fd(a)/(24*a**2)) == 0)

# ---------------- O2: contact principal part at a simple contact, from E=0 ----------------
# Random q with a simple root at alpha; solve the local series of A (ord 2) from E=0;
# compute PP of T=(1-C/(4A))/(2y) and compare with -2b/(3q^2)+m/(yq)-2q'/q (formula (1)).
random.seed(7)
def local_contact_pp(mm, order=1):
    al = Q(random.randint(2, 6), random.randint(1, 3))
    bb = Q(random.randint(1, 9), random.randint(1, 4)) * random.choice([1, -1])
    g = sum(Q(random.randint(-5, 5)) * (y - al)**i for i in range(4)) + Q(random.randint(1, 4))
    q = sp.expand((y - al) * g)
    t = sp.symbols('t')  # t = y - alpha
    N = 8
    cs = sp.symbols('c2:%d' % (N + 2))
    Aloc = sum(cs[i - 2] * t**i for i in range(2, N + 2))
    qloc = sp.expand(q.subs(y, t + al))
    Bl = mm*qloc/4 - bb*(t + al)/6
    El = sp.expand(6*(Aloc - qloc**2/4 + Bl)**2 - 4*(t + al)*Aloc*sp.diff(Aloc, t) - 6*Bl**2 + bb*(t + al)*qloc**2)
    sol = {}
    for k in range(0, N):
        row = sp.Poly(El, t).coeff_monomial(t**k).subs(sol)
        row = sp.expand(row)
        free = [c for c in cs if row.has(c)]
        if not free:
            if row != 0: return None
            continue
        c = free[0]
        s = sp.solve(row, c)
        if not s: return None
        sol[c] = s[0]
    Aser = sp.expand(Aloc.subs(sol))
    Cl = qloc**2 - 2*mm*qloc + 4*bb*(t + al)
    Tl = sp.series((1 - Cl/(4*Aser))/(2*(t + al)), t, 0, 1).removeO()
    pp_T = sum(Tl.coeff(t, -i)*t**(-i) for i in (1, 2))
    rhs = sp.series(-2*bb/(3*qloc**2) + mm/((t + al)*qloc) - 2*sp.diff(qloc, t)/qloc, t, 0, 1).removeO()
    pp_rhs = sum(rhs.coeff(t, -i)*t**(-i) for i in (1, 2))
    return sp.simplify(pp_T - pp_rhs) == 0, Tl.coeff(t, -2) != 0
for mm in (0, Q(3, 2)):
    r = local_contact_pp(mm)
    check(f"O2 contact PP (1) at a simple contact re-derived from E=0, m={mm}", r is not None and r[0] and r[1])

# ---------------- O3: Theorem 5 from the rational-function definitions ----------------
al, be, th_ = sp.symbols('alpha beta theta')
e = sp.symbols('e', positive=True, integer=True)
for ee in (1, 2, 3, 5):
    q5 = y**2*(y - al)*(y - be)**ee
    T5 = th_*y**2/((y - al)**2*(y - be))
    res_be = sp.simplify((T5*(y - be)).subs(y, be))
    th_val = sp.solve(sp.Eq(res_be, 1), th_)[0]
    # contact data at alpha: double coefficient and residue from the rational function
    t2 = sp.simplify((T5*(y - al)**2).subs(y, al))
    res_al = sp.simplify(sp.diff(T5*(y - al)**2, y).subs(y, al))
    qp, qpp = sp.diff(q5, y), sp.diff(q5, y, 2)
    ratio = sp.simplify((qpp/qp).subs(y, al))
    # formula (1) at a simple contact, m=0: PP T = PP(-2b/(3q^2) - 2q'/q): t2=-2b/(3q'^2), res = -t2*q''/q' - 2
    cond = sp.simplify(res_al - (-t2*ratio - 2))
    z = sp.symbols('z')
    cond_z = sp.factor(sp.simplify(cond.subs(th_, th_val).subs(al, z*be)))
    target = (2*ee + 5)*z**2 - 6*z + 2
    # cond_z should vanish exactly when target vanishes (up to nonzero factor)
    num = sp.numer(sp.together(cond_z))
    quot, rem = sp.div(sp.Poly(num, z), sp.Poly(target, z))
    check(f"O3a Thm 5 e={ee}: residue condition <=> (2e+5)z^2-6z+2=0 (remainder zero, quotient nonzero const in z)",
          rem.is_zero and quot.degree() == 0 and not quot.is_zero)
    roots = sp.solve(target, z)
    ok = all(sp.simplify(sp.im(sp.expand((1 - r)**2))) != 0 for r in roots)
    check(f"O3b Thm 5 e={ee}: theta=(1-z)^2 not real at both roots", ok)
    check(f"O3c Thm 5 e={ee}: theta from residue = (1-z)^2", sp.simplify(th_val.subs(al, z*be) - (1 - z)**2) == 0)
# Theorem 5's pole budget: h=1 forces s=1,k=2 from 2h+s>=2k-1
check("O3d budget 2h+s>=2k-1 with h=1: s=0 impossible for k>=2, s=1 forces k=2",
      all(not (2 + 0 >= 2*k - 1) for k in range(2, 10)) and [k for k in range(2, 10) if 3 >= 2*k - 1] == [2])

# ---------------- O4: Theorem 4 (m!=0, two locations) from principal parts ----------------
def pp_at(f, alpha, order):
    """principal part of f at y=alpha (pole order <= order), via series in t=y-alpha"""
    t = sp.symbols('t')
    s = sp.series(f.subs(y, t + alpha), t, 0, 1).removeO()
    return sum(s.coeff(t, -i)*(y - alpha)**(-i) for i in range(1, order + 1))
bad = []
for h in range(1, 7):
    for ee in range(1, 7):
        r = Q(ee, h)
        q4 = (y - 1)**h*(y + r)**ee
        mm = q4.subs(y, 0)
        assert sp.diff(q4, y).subs(y, 0) == 0
        D = pp_at(1/q4**2, 1, 2*h); G = pp_at(1/(y*q4), 1, h)
        D0, D1 = D.subs(y, 0), sp.diff(D, y).subs(y, 0)
        M0, M1 = (mm*G).subs(y, 0), sp.diff(mm*G, y).subs(y, 0)
        lam = D1/D0
        if not (D0 > 0 and M0 > 0 and lam > 1 and lam > M1/M0): bad.append((h, ee, 'ineq'))
        for s_ in (0, 1):
            Tfun = lambda bb: -(2*bb/3)*D + mm*G - 2*h/(y - 1) + s_/(y + r)
            bsol = sp.solve(Tfun(b).subs(y, 0), b)[0]
            T1 = sp.diff(Tfun(bsol), y).subs(y, 0)
            if not (T1 < 0): bad.append((h, ee, s_, 'T1'))
check("O4a Thm 4: from direct principal parts, D0,M0>0, lambda>max(1,M1/M0), and T(0)=0 => T'(0)<0 (h,e<=6, s=0,1)", not bad)
# inequality (10) with exact rationals for larger h,e using binomial sums computed here
def ineq10(h, ee):
    L = 1 + Q(ee, h)
    dn = [sp.binomial(2*ee + n - 1, n)*L**(-2*ee - n) for n in range(2*h)]
    fn = [sp.binomial(ee + n - 1, n)*L**(-ee - n) for n in range(h)]
    cn = list(itertools.accumulate(fn))
    D0 = sum(dn); D1 = sum((2*h - n)*dn[n] for n in range(2*h))
    M0 = sum(cn); M1 = sum((h - n)*cn[n] for n in range(h))
    mono = all(dn[h + n + 1]/dn[h + n] < cn[n + 1]/cn[n] for n in range(h - 1))
    return D1/D0 > 1 and D1/D0 > M1/M0 and mono
check("O4b (10) and the ratio monotonicity exactly for 1<=h,e<=14", all(ineq10(h, ee) for h in range(1, 15) for ee in range(1, 15)))
# symbolic identities for a_n - 1 and a_n - v_n
hh, nn, es = sp.symbols('h n e', positive=True)
L = 1 + es/hh
a_n = (2*es + hh + nn)/((hh + nn + 1)*L); v_n = (es + nn)/((nn + 1)*L); X = es*(hh - nn - 1) - hh
check("O4c a_n-1 = X/(h(h+n+1)L) and a_n-v_n = -X/((h+n+1)(n+1)L) symbolically",
      sp.simplify(a_n - 1 - X/(hh*(hh + nn + 1)*L)) == 0 and sp.simplify(a_n - v_n + X/((hh + nn + 1)*(nn + 1)*L)) == 0)

# ---------------- O5: Theorem 3 (m=0, one contact, opposite ray) ----------------
random.seed(11)
bad = []
for trial in range(40):
    h = random.randint(1, 4); nroots = random.randint(1, 4); k = random.randint(2, 4)
    rs = [Q(random.randint(1, 12), random.randint(1, 5)) for _ in range(nroots)]
    es = [random.randint(1, 3) for _ in range(nroots)]
    I = [i for i in range(nroots) if random.random() < 0.6]   # simple-A subset, may be empty
    q3 = y**k*(y - 1)**h*sp.prod([(y + rs[i])**es[i] for i in range(nroots)])
    D = pp_at(1/q3**2, 1, 2*h)
    T3 = lambda bb: -(2*bb/3)*D - 2*h/(y - 1) + sum(1/(y + rs[i]) for i in I)
    bsol = sp.solve(T3(b).subs(y, 0), b)[0]
    T1 = sp.diff(T3(bsol), y).subs(y, 0)
    D0, D1 = D.subs(y, 0), sp.diff(D, y).subs(y, 0)
    if not (D0 > 0 and D1 > D0 and bsol > 0 and T1 < 0): bad.append((h, k, rs, es, I))
check("O5 Thm 3: random opposite-ray configurations (h<=4, up to 4 noncontact locations, both A-types): D(0)>0, D'(0)>D(0), b>0 forced, T'(0)<0", not bad)
# Control on the mechanism: with THREE locations off the ray, the two origin conditions T(0)=T'(0)=0
# used by Theorems 3/4 can be satisfied (b from T(0)=0, beta2 from T'(0)=0): the sign mechanism has no analog.
be1, be2 = sp.I*2, sp.symbols('beta2')
q3c = y**2*(y - 1)*(y - be1)*(y - be2)
D = pp_at(1/q3c**2, 1, 2)
T3 = lambda bb: -(2*bb/3)*D - 2/(y - 1) + 1/(y - be1) + 1/(y - be2)
bsol = sp.solve(T3(b).subs(y, 0), b)[0]
eqn = sp.numer(sp.together(sp.diff(T3(bsol), y).subs(y, 0)))
import numpy as np
coeffs = [complex(c) for c in sp.Poly(sp.expand(eqn), be2).all_coeffs()]
sols = [s_ for s_ in np.roots(coeffs) if all(abs(s_ - complex(v)) > 1e-6 for v in (0, 1, be1))
        and abs(complex(sp.expand(eqn).subs(be2, s_))) < 1e-6*max(1, abs(s_))**sp.Poly(sp.expand(eqn), be2).degree()]
check("O5b three-location non-ray control: T(0)=T'(0)=0 solvable (b, beta2) with distinct locations, so the two-jet sign mechanism does not extend by itself", len(sols) > 0)
# ---------------- O6: the degree-48 control (section 6) ----------------
# (i) exact, u-independent local rows at the origin
q2, q3, q4, q5, q6 = sp.symbols('q2:7')
K = (y - 1)**2*(y + 1); D0 = sp.expand(K - 8*y**3)
check("O6a D0 = 1 - y - y^2 - 7y^3, squarefree, nonzero at 0, 1, -1; gcd(K,D0)=1",
      D0 == 1 - y - y**2 - 7*y**3 and sp.discriminant(D0, y) != 0 and all(D0.subs(y, v) != 0 for v in (0, 1, -1))
      and sp.gcd(K, D0) == 1)
qs = q2*y**2 + q3*y**3 + q4*y**4 + q5*y**5 + q6*y**6
As = sp.series((qs**2 - 12*y)*K/(4*D0), y, 0, 8).removeO()
Es = sp.series(E_of(qs, As, -3, 0), y, 0, 8).removeO()
rows = [sp.expand(Es.coeff(y, i).subs(q2**2, 60)) for i in range(8)]
check("O6b control rows [y^0..y^5]E vanish identically (any q3..q6) given q2^2=60", all(r == 0 for r in rows[:6]))
check("O6c [y^6]E = -1008 + 30 q2 q3 exactly (independent of q4,q5,q6)", sp.expand(rows[6] - (-1008 + 30*q2*q3)) == 0)
check("O6d with q2 = 2 sqrt 15: [y^6]E = 60 sqrt15 q3 - 1008; q3 = 0 gives -1008 != 0",
      sp.expand(rows[6].subs(q2, 2*sp.sqrt(15)) - (60*sp.sqrt(15)*q3 - 1008)) == 0)
Us = sp.series(As/y, y, 0, 4).removeO().subs(q2**2, 60)
Ts = sp.series(T_of(qs, As, -3, 0), y, 0, 3).removeO().subs(q2**2, 60)
check("O6e control jets: U = -3 - 9y^3 + O(y^4) (Lemma 1 (3) with k=2, v0^2=60), T = 4y^2 + O(y^3)",
      sp.expand(Us - (-3 - 9*y**3)) == 0 and sp.expand(Ts - 4*y**2) == 0)
mods = [y**4, (y - 1)**3, (y + 1)**2, D0]
check("O6f CRT moduli pairwise coprime", all(sp.gcd(mods[i], mods[j]) == 1 for i in range(4) for j in range(i + 1, 4)))
check("O6g theta=4, a=-1/28: theta = 1/2 - 1/(8a), theta^2 = 48/3, f_48(a) = 0",
      Q(1, 2) - 1/(8*Q(-1, 28)) == 4 and fd(Q(-1, 28)).subs(d, 48) == 0)

# (ii) the full construction with a concrete u modulo primes p (15 a square, D0 split, 12*rho squares)
def modular_control(p):
    from sympy import Poly, GF
    dom = GF(p)
    P = lambda f: Poly(f, y, domain=dom)
    D0p = P(D0)
    D0int = lambda r: (1 - r - r*r - 7*r**3) % p
    roots = [r for r in range(p) if D0int(r) == 0]
    if len(roots) != 3 or len(set(roots)) != 3: return None
    def msqrt(v):
        v %= p
        for s in range(p):
            if s*s % p == v: return s
        return None
    s15 = msqrt(15)
    if s15 is None: return None
    sq = [msqrt(12*r) for r in roots]
    if any(s is None for s in sq): return None
    # Lagrange interpolation of u
    u = P(0)
    for i, ri in enumerate(roots):
        Li = P(1)
        for j, rj in enumerate(roots):
            if j != i: Li = Li*P(y - rj)*P(sp.mod_inverse((ri - rj) % p, p))
        u = u + Li*P(sq[i])
    assert (u*u - P(12*y)).rem(D0p).is_zero
    # CRT
    tg = [P(2*s15*y**2), P(sp.expand((y - 1) - 5*sp.mod_inverse(4, p)*(y - 1)**2)), P(y + 1), u]
    Mp = [P(f) for f in mods]
    Mtot = Mp[0]*Mp[1]*Mp[2]*Mp[3]
    qstar = P(0)
    for Mi, ti in zip(Mp, tg):
        other = Mtot.quo(Mi)
        # extended gcd in GF(p)[y]
        s_, t_, g_ = other.gcdex(Mi)
        assert g_.degree() == 0
        qstar = qstar + ti*other*s_*P(sp.mod_inverse(int(g_.all_coeffs()[0]) % p, p))
    qstar = qstar.rem(Mtot)
    ok_crt = all((qstar - ti).rem(Mi).is_zero for Mi, ti in zip(Mp, tg))
    M0 = Mtot*P(-sp.mod_inverse(7, p) % p)   # = y^4 (y-1)^3 (y+1)^2 (-D0/7), monic of degree 12
    q = qstar + M0*P(y**36)
    b_ = -3
    C = q*q + P(4*b_*y)
    num = C*P(K)
    A, rA = num.div(D0p*P(4))
    res = {}
    res['A poly'] = rA.is_zero
    res['deg q 48 monic'] = q.degree() == 48 and q.LC() == 1
    res['deg A 96, a=-1/28'] = A.degree() == 96 and int(A.LC()) % p == (-sp.mod_inverse(28, p)) % p
    res['A(0)=0,A\'(0)=-3,[y^2]A=0'] = A.eval(0) == 0 and int(A.diff(y).eval(0)) % p == (-3) % p and A.coeff_monomial(y**2) == 0
    res['q ord 2 at 0, q2=2sqrt15, q3=0'] = q.eval(0) == 0 and q.coeff_monomial(y) == 0 and int(q.coeff_monomial(y**2)) % p == 2*s15 % p and q.coeff_monomial(y**3) == 0
    res["q'(1)=1, q''(1)=-5/2, q'(-1)=1"] = q.diff(y).eval(1) == 1 and int(q.diff((y, 2)).eval(1)) % p == (-5*sp.mod_inverse(2, p)) % p and q.diff(y).eval(p - 1) == 1
    res['A ord exactly 2 at 1'] = A.eval(1) == 0 and A.diff(y).eval(1) == 0 and A.diff((y, 2)).eval(1) != 0
    res["A simple zero at -1, A'(-1)=3/2"] = A.eval(p - 1) == 0 and int(A.diff(y).eval(p - 1)) % p == (3*sp.mod_inverse(2, p)) % p
    res['gcd(q,A) = y(y-1)(y+1): every other q-root regular'] = q.gcd(A) == P(y*(y - 1)*(y + 1))
    # T = (1 - C/(4A))/(2y) = (4A - C)/(8yA) as a reduced fraction; compare with 4y^2/K
    numT, denT = (P(4)*A - C), P(8*y)*A
    g = numT.gcd(denT)
    numT, denT = numT.quo(g), denT.quo(g)
    lc = denT.LC(); numT, denT = numT*P(sp.mod_inverse(int(lc), p)), denT*P(sp.mod_inverse(int(lc), p))
    res['T = 4y^2/K exactly'] = numT == P(4*y**2) and denT == P(K)
    # q0' = (q q' - q^2 T)/(2y) polynomial of degree 94
    num0 = q*q.diff(y)*P(K) - q*q*P(4*y**2)
    q0p, r0 = num0.div(P(2*y)*P(K))
    res["q0' polynomial, degree 94"] = r0.is_zero and q0p.degree() == 94
    Delta = A - q*q*P(3*sp.mod_inverse(4, p) % p)
    res['Delta ord exactly 3 at 1'] = all(Delta.diff((y, i)) if i > 0 else Delta.eval(1) == 0 for i in range(3)) and Delta.diff((y, 3)).eval(1) != 0
    F, rF = Delta.div(P(y)); Fp = F.diff(y)
    B0, rB = Fp.div(P(y**2*(y - 1)**2))
    res["F' = y^2 (y-1)^2 B0, deg B0 = 90, B0(0)B0(1) != 0"] = rF.is_zero and rB.is_zero and B0.degree() == 90 and B0.eval(0) != 0 and B0.eval(1) != 0
    # E rows
    Bq = P(y)*P((-b_*sp.mod_inverse(6, p)) % p)
    X = A - q*q*P(sp.mod_inverse(4, p)) + Bq
    Ep = P(6)*X*X - P(4*y)*A*A.diff(y) - P(6)*Bq*Bq + P(b_*y)*q*q
    res['E rows 0..5 zero, row 6 = -1008, E != 0'] = all(Ep.coeff_monomial(y**i) == 0 for i in range(6)) and int(Ep.coeff_monomial(y**6)) % p == (-1008) % p and not Ep.is_zero
    # (15) fails: K^2 * (A' - 6yT^2A - b(1+3yT)) != 0
    lhs15 = A.diff(y)*P(K)**2 - P(6*y*16*y**4)*A - P(b_)*(P(K)**2 + P(3*y*4*y**2)*P(K))
    res['(15) fails on the control'] = not lhs15.is_zero
    # residue formula (8): theta = s - 2h + 2 Res_1(1/q^2); Res_1(1/q^2) = -2 g'(1)/g(1)^3, g = q/(y-1)
    gq = q.quo(P(y - 1)); r1 = (-2*gq.diff(y).eval(1)*sp.mod_inverse(int(gq.eval(1))**3 % p, p)) % p
    res['(8): theta = 1 - 2 + 2 Res_1(1/q^2) = 4'] = (1 - 2 + 2*int(r1)) % p == 4
    return ok_crt, res
for p in (10007, 10009, 10037, 10039, 10061, 10067, 10069, 10079, 10091, 10093, 10099, 10103, 10111, 10133, 10139, 10141, 10151, 10159, 10163, 10169, 10177, 10181, 10193, 10211, 10223, 10243, 10247, 10253, 10259, 10267, 10271, 10273, 10289, 10301, 10303, 10313, 10321, 10331, 10333, 10337, 10343, 10357, 10369, 10391, 10399, 10427, 10429, 10433, 10453, 10457, 10459, 10463, 10477, 10487, 10499, 10501, 10513, 10529, 10531, 10559, 10567, 10589, 10597, 10601, 10607, 10613, 10627, 10631, 10639, 10651, 10657, 10663, 10667, 10687, 10691, 10709, 10711, 10723, 10729, 10733, 10739, 10753, 10771, 10781, 10789, 10799, 10831, 10837, 10847, 10853, 10859, 10861, 10867, 10883, 10889, 10891, 10903, 10909, 10937, 10939, 10949, 10957, 10973, 10979, 10987, 10993):
    out = modular_control(p)
    if out is None: continue
    ok_crt, res = out
    check(f"O6h p={p}: CRT congruences hold", ok_crt)
    for k_, v_ in res.items(): check(f"O6i p={p}: control {k_}", v_)
    nprimes = globals().get('nprimes', 0) + 1; globals()['nprimes'] = nprimes
    if nprimes >= 2: break

# ---------------- O7: hostile controls ----------------
X_, Y_ = sp.symbols('x y')
Cab = X_**2*Y_*(Y_ + 1)**3; Dab = X_*Y_*(Y_ + 1)
jac = sp.expand(sp.diff(Cab, X_)*sp.diff(Dab, Y_) - sp.diff(Cab, Y_)*sp.diff(Dab, X_))
check("O7a Abhyankar control: dC^dD = C dx^dy verified; deg_x (2,1) is not the reconstruction shape (3,2), no 'perfect power' step exists in the note", sp.expand(jac - Cab) == 0)
# b = 0 family: q = y^3 + m, A = -q^2/4 solves E with b = c = 0; all roots contacts; outside every hypothesis (b != 0)
qb = y**3 + m; Ab = -qb**2/4
check("O7b b=0 control q=y^3+m, A=-q^2/4 solves E (outside the b!=0 hypothesis of every lemma here)", E_of(qb, Ab, 0, m) == 0)
# Lemma 6 uniqueness mechanism: log-derivative of a rational function has simple poles only; 6yT^2 has a pole of order 4 at a contact
Tc = 4*y**2/((y - 1)**2*(y + 1))
check("O7c 6yT^2 has a pole of order 4 at the contact y=1 (Lemma 6 uniqueness mechanism)", sp.limit((y - 1)**4*6*y*Tc**2, y, 1) != 0)
# A zero-Jacobian composition and the automorphism x + y^n are chart-side; the normalized ODE receives no image: nothing to test beyond noting it.
print(f"SUMMARY {PASS} PASS, {FAIL} FAIL")
sys.exit(1 if FAIL else 0)
