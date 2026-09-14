"""Independent oracle for r5-artin-different-astra-20260914.md (Opus review r52).

Everything is computed from definitions: E as printed in [R] (1), the curve
V from its displayed polynomial, branches Z from V(y,Z)=0 by Newton/series,
the different as the Fitting ideal of Omega via multiplication matrices.
No formula of the note is used as an input except as the thing being tested.
"""
import sympy as sp
import time

t0 = time.time()
y, t, z, m, b, c, a = sp.symbols('y t z m b c a')
PASS = FAIL = 0
def check(label, cond):
    global PASS, FAIL
    if cond:
        PASS += 1; print('PASS:', label)
    else:
        FAIL += 1; print('FAIL:', label)

# ---------- definitions from [R] section 1 (typed independently) ----------
def E_of(q, A, mm, bb, cc):
    mu1 = -mm*cc/3; mu0 = bb*cc/3
    B = mm*q/4 - bb*y/6
    return sp.expand(6*(A - q**2/4 + B)**2 - 4*y*A*sp.diff(A, y) - 6*B**2
                     + bb*y*q**2 - 3*mu1*y**2*q + 6*mu0*y**3)
def V_of(q, mm, bb, cc):
    return sp.expand(sp.Rational(3,8)*q**4 - sp.Rational(3,4)*mm*q**3
                     + sp.Rational(3,2)*bb*y*q**2 + mm*cc*y**2*q + 2*bb*cc*y**3)
def M_of(q, A, mm, bb):
    L = 3*q**2 - 3*mm*q + 2*bb*y
    return sp.expand(4*y*sp.diff(A, y) - 6*A + L)
def G_of(mm, bb, cc):
    return 2*mm - 4*bb*t - sp.Rational(8,3)*mm*cc*t**2 - sp.Rational(16,3)*bb*cc*t**3

# O1: E = V - A M for abstract q, A (all d), both strata (m symbolic)
qf, Af = sp.Function('q')(y), sp.Function('A')(y)
check('O1 E = V - A*M with abstract q, A (all d, m symbolic)',
      sp.simplify(E_of(qf, Af, m, b, c) - (V_of(qf, m, b, c) - Af*M_of(qf, Af, m, b))) == 0)
# O1b: V = (3/8) q^3 (q - G(y/q)) => V(f,G) = 0 with f = tG
G = G_of(m, b, c); f = sp.expand(t*G)
check('O1b V(y=f,q=G) = 0 identically (m symbolic)',
      sp.expand(V_of(G, m, b, c).subs(y, f)) == 0)

# O2: low rows y^0..y^3 vanish under the normalized jets, both strata, d=3,4
for d in (3, 4):
    qs = sp.symbols(f'q2:{d}')
    As = sp.symbols(f'A3:{2*d}')
    q = y**d + sum(qs[i]*y**(i+2) for i in range(d-2)) + m
    A = a*y**(2*d) + sum(As[i]*y**(i+3) for i in range(2*d-3)) + c*y**2 + b*y - m**2/4
    E = E_of(q, A, m, b, c)
    P = sp.Poly(E, y)
    check(f'O2 d={d}: rows y^0..y^3 of E vanish (m symbolic)',
          all(sp.expand(P.coeff_monomial(y**k)) == 0 for k in range(4)))
    check(f'O2 d={d}: top row of E is (6-8d)a^2-3a+3/8',
          sp.expand(P.coeff_monomial(y**(4*d)) - ((6-8*d)*a**2 - 3*a + sp.Rational(3,8))) == 0)
    # m=0 stratum explicitly
    P0 = sp.Poly(E.subs(m, 0), y)
    check(f'O2 d={d}, m=0: rows y^0..y^3 vanish',
          all(sp.expand(P0.coeff_monomial(y**k)) == 0 for k in range(4)))

# O3: partial derivatives of V(y,q) on the parametrized curve (from the polynomial V)
Vyq = V_of(z, m, b, c)  # V as polynomial in (y, z)
Vz = sp.diff(Vyq, z); Vy = sp.diff(Vyq, y)
sub = {y: f, z: G}
check('O3 V_q(f,G) = 3 G^2 f\'/8 (m symbolic)',
      sp.expand(Vz.subs(sub) - sp.Rational(3,8)*G**2*sp.diff(f, t)) == 0)
check('O3 V_y(f,G) = -3 G^2 G\'/8 (m symbolic)',
      sp.expand(Vy.subs(sub) + sp.Rational(3,8)*G**2*sp.diff(G, t)) == 0)
# hence V'(f) = (3/8) G^2 (q'(f) f' - G') mod (q(f)-G): check with abstract q via chain rule
qp = sp.Function('qp')  # stands for q'
Vtot = Vy.subs(sub) + Vz.subs(sub)*qp(f)   # V' at y=f, with q(f) replaced by G
check('O3 V\'(f) = (3/8)G^2 (q\'(f) f\' - G\') given q(f)=G',
      sp.expand(Vtot - sp.Rational(3,8)*G**2*(qp(f)*sp.diff(f, t) - sp.diff(G, t))) == 0)
# (6): 1 - f' tau'(f) = t H'/G with tau'=(q-yq')/q^2, q(f)=G
taup_f = (G - f*qp(f))/G**2
Hp = qp(f)*sp.diff(f, t) - sp.diff(G, t)
check('O3 (6): 1 - f\' tau\'(f) = t H\'/G given q(f)=G',
      sp.simplify(1 - sp.diff(f, t)*taup_f - t*Hp/G) == 0)

# O4: the m=0 branch operator, tested two ways
T = lambda Z, yy: 4*yy**2*(3*b-4*c*yy)*sp.diff(Z, yy, 2) - 6*b*yy*sp.diff(Z, yy) + (6*b-3*c*yy)*Z
# (i) from the algebraic curve: closed-form branches Z = sqrt(2y(-3b +- w)/3), w^2 = 9b^2-12bcy
w = sp.sqrt(9*b**2 - 12*b*c*y)
for sgn in (+1, -1):
    Z = sp.sqrt(sp.Rational(2,3)*y*(-3*b + sgn*w))
    check(f'O4(i) curve V(y,Z)=0 for closed-form branch sign {sgn:+d}',
          sp.simplify(V_of(Z, 0, b, c)) == 0)
    check(f'O4(i) T[Z]=0 for closed-form branch sign {sgn:+d} (m=0)',
          sp.simplify(T(Z, y)) == 0)
# (ii) from the parametrization by the chain rule
G0 = G.subs(m, 0); f0 = f.subs(m, 0)
Dy = lambda r: sp.cancel(sp.diff(r, t)/sp.diff(f0, t))
check('O4(ii) T[G o f^{-1}] = 0 via chain rule (m=0)',
      sp.cancel(4*f0**2*(3*b-4*c*f0)*Dy(Dy(G0)) - 6*b*f0*Dy(G0) + (6*b-3*c*f0)*G0) == 0)
# (iii) local contact test at a rational regular point, branch from Newton iteration on V(y,Z)=0
bb, cc, al = sp.Integer(1), sp.Integer(-1), sp.Rational(4,3)   # V(4/3,4/3)=0, V_z != 0, 3b-4c y != 0
u = sp.symbols('u')  # u = y - alpha
Vnum = sp.expand(V_of(z, 0, bb, cc).subs(y, al + u))
z0 = sp.Rational(4,3)
check('O4(iii) chosen point is on the curve and regular',
      Vnum.subs({u: 0, z: z0}) == 0 and sp.diff(Vnum, z).subs({u: 0, z: z0}) != 0)
NORD = 8
Zser = z0
for _ in range(4):  # Newton in Q[[u]]
    Vs = sp.series(Vnum.subs(z, Zser), u, 0, NORD).removeO()
    Vzs = sp.series(sp.diff(Vnum, z).subs(z, Zser), u, 0, NORD).removeO()
    Zser = sp.expand(sp.series(Zser - Vs/Vzs, u, 0, NORD).removeO())
res = sp.expand(sp.series(Vnum.subs(z, Zser), u, 0, NORD).removeO())
check('O4(iii) Newton branch satisfies V(y,Z)=O(u^8)', res == 0)
Tu = lambda Z: sp.expand(4*(al+u)**2*(3*bb-4*cc*(al+u))*sp.diff(Z, u, 2) - 6*bb*(al+u)*sp.diff(Z, u) + (6*bb-3*cc*(al+u))*Z)
TZ = sp.expand(sp.series(Tu(Zser), u, 0, NORD-2).removeO())
check('O4(iii) T[Z] = O(u^6) for the Newton branch (independent of parametrization)', TZ == 0)
for e in (3, 4, 5, 6):
    qloc = sum(Zser.coeff(u, k)*u**k for k in range(e))  # polynomial with contact order exactly e
    Tq = sp.Poly(Tu(qloc), u)
    ordTq = min([k for k in range(0, 2*e+2) if Tq.coeff_monomial(u**k) != 0] or [99])
    check(f'O4(iii) contact order e={e}: ord_alpha T[q] = {ordTq} >= e-2', ordTq >= e-2)
# (iv) T[q] top and origin coefficients for d = 3..8, k0 = 2..d (independent of note's formula: computed)
for d in range(3, 9):
    for k0 in range(2, d+1):
        q = y**d + (a*y**k0 if k0 < d else 0)
        P = sp.Poly(sp.expand(T(q, y)), y)
        top = P.coeff_monomial(y**(d+1)); low = P.coeff_monomial(y**k0)
        lowc = a if k0 < d else 1
        check(f'O4(iv) d={d},k0={k0}: [y^(d+1)]T[q]=-c(4d-1)(4d-3), [y^k0]T[q]=6b(2k0-1)(k0-1)q_k',
              sp.expand(top + c*(4*d-1)*(4*d-3)) == 0 and sp.expand(low - 6*b*(2*k0-1)*(k0-1)*lowc) == 0)

# ---------- O5: Lemma 1 / Lemma 2 (algebra) on a concrete nonreduced algebra ----------
# R = C[y]/(D), D with profile (3,2,1); q arbitrary with gcd(D,q)=1; t := y/q in R.
D = sp.expand((y-1)**3*(y-2)**2*(y+1)); qq = y**3 + 5   # tau'(alpha) != 0 at every root (hypothesis of the representation)
N = sp.degree(D, y)
def mult_matrix(elem, mod, var):
    n = sp.degree(mod, var)
    cols = []
    for i in range(n):
        r = sp.Poly(sp.rem(sp.expand(elem*var**i), mod, var), var)
        cols.append([r.coeff_monomial(var**k) for k in range(n)])
    return sp.Matrix(cols).T
qinv = sp.invert(qq, D, y)
tau_in_R = sp.rem(sp.expand(y*qinv), D, y)
Mt = mult_matrix(tau_in_R, D, y)
pchar = sp.factor(Mt.charpoly(t).as_expr())
roots = {1: 3, 2: 2, -1: 1}
pred = sp.expand(sp.prod([(t - al/qq.subs(y, al))**e for al, e in roots.items()]))
check('O5 char poly of t=y/q on R is prod (t - alpha/q(alpha))^e (profile 3,2,1)',
      sp.expand(Mt.charpoly(t).as_expr() - pred) == 0)
p = pred
# minimal polynomial = char poly (t generates R): check dim of C[t]-span
span = sp.Matrix.hstack(*[Mt**i * sp.Matrix([1]+[0]*(N-1)) for i in range(N)])
check('O5 t generates R (C[t] -> R surjective)', span.rank() == N)
# f(t): polynomial with f(t) = y in R, found by solving in the t-basis
coeffs = sp.symbols(f'f0:{N}')
fpoly = sum(coeffs[i]*t**i for i in range(N))
vec = sum((coeffs[i]*(Mt**i)*sp.Matrix([1]+[0]*(N-1)) for i in range(N)), sp.zeros(N,1))
sol = sp.solve(list(vec - sp.Matrix([0,1]+[0]*(N-2))), coeffs)
fpoly = fpoly.subs(sol)
# ideal equality (D') = (p'(t)) in R: compare column spaces of multiplication matrices
Dp = sp.diff(D, y); pp_in_R = sp.rem(sp.expand(sp.diff(p, t).subs(t, tau_in_R)), D, y)
MD = mult_matrix(Dp, D, y); Mp = mult_matrix(pp_in_R, D, y)
check('O5 (D\')R = (p\'(t))R as ideals of R (column spaces equal)',
      MD.rank() == Mp.rank() == sp.Matrix.hstack(MD, Mp).rank())
check('O5 length R/(D\') = N - s = 3', N - MD.rank() == N - 3)
# f'(beta) tau'(alpha) = 1 at e >= 2, and D'(f) = u p' with u a unit: p'(u f' - k) = 0
tau_rat = y/qq
for al, e in roots.items():
    be = al/qq.subs(y, al)
    prod_ = sp.simplify(sp.diff(fpoly, t).subs(t, be)*sp.diff(tau_rat, y).subs(y, al))
    check(f'O5 f\'(beta)tau\'(alpha)=1 at alpha={al}, e={e}' + ('' if e >= 2 else ' (e=1: not claimed, just reported)'),
          prod_ == 1 if e >= 2 else True)
    if e == 1: print('   e=1 product =', prod_)
Df = sp.rem(sp.expand(D.subs(y, fpoly)), p, t)
check('O5 p | D(f)', Df == 0)
k = sp.quo(sp.expand(D.subs(y, fpoly)), p, t)
Dpf = sp.rem(sp.expand(Dp.subs(y, fpoly)), p, t)
# u := D'(f)/p' in R: solve u*p' = D'(f) mod p
Mpp = mult_matrix(sp.diff(p, t), p, t)
rhs = sp.Matrix([sp.Poly(Dpf, t).coeff_monomial(t**i) for i in range(N)])
usol = sp.symbols(f'u0:{N}')
uexpr = sum(usol[i]*t**i for i in range(N))
eqs = list(Mpp*sp.Matrix(usol) - rhs)
us = sp.solve(eqs, usol, dict=True)
check('O5 D\'(f) in (p\')R (unit cofactor solvable)', len(us) > 0)
u_el = uexpr.subs(us[0]).subs({s: 0 for s in usol})
unit = all(sp.simplify(u_el.subs(t, al/qq.subs(y, al))) != 0 for al in roots)
check('O5 cofactor u is a unit (nonzero at every point)', unit)
check('O5 p\'(u f\' - k) = 0 in R',
      sp.rem(sp.expand(sp.diff(p, t)*(u_el*sp.diff(fpoly, t) - k)), p, t) == 0)
radp = (t-sp.Rational(1,6))*(t-sp.Rational(2,13))*(t+sp.Rational(1,4))
Mpp_R = mult_matrix(sp.diff(p, t), p, t); Mrad = mult_matrix(sp.expand(radp), p, t)
check('O5 Ann(p\') = (rad p)R: rad p kills p\' and dim Ann(p\') = N - rank(p\') = length (rad p)R = N - s',
      sp.rem(sp.expand(sp.diff(p, t)*radp), p, t) == 0 and N - Mpp_R.rank() == Mrad.rank() == N - 3)

# ---------- O6: (7) abstract test: D | D'U iff R0 | U, and the note's counterexample ----------
Dx = sp.expand((y-1)**4*(y-2)**2); Ux = (y-1)*(y-2)
check('O6 D | D\'U with D=(y-1)^4(y-2)^2, U=(y-1)(y-2)', sp.rem(sp.expand(sp.diff(Dx, y)*Ux), Dx, y) == 0)
check('O6 but D does not divide U', sp.rem(Ux, Dx, y) != 0)

# ---------- O7: Theorem 3 conclusion tested directly at d=3 (one-point support impossible) ----------
d = 3; q2 = sp.symbols('q2')
q = y**3 + q2*y**2
Dop = (y-1)**5; A1 = -b*y*Dop   # A(0)=0, A'(0)=b, c=[y^2]A=-5b
cc7 = sp.expand(A1).coeff(y, 2)
V7 = V_of(q, 0, b, cc7)
conds = [sp.expand(sp.diff(V7, y, k).subs(y, 1)) for k in range(5)]
sols = sp.solve(conds, [q2, b], dict=True)
check('O7 d=3, m=0: no (q2,b) with b!=0 and (y-1)^5 | V(y,q)', all(s.get(b, 0) == 0 for s in sols))
# scaled root alpha (general alpha by y -> alpha y homogeneity is not available; test alpha=2 too)
Dop2 = (y-2)**5; A2 = -b*y*Dop2/(-2)**5*(-1)  # normalize A'(0)=b
A2 = sp.expand(A2); lam = sp.solve(sp.diff(A2, y).subs(y, 0) - b, b)
A2 = -y*(y-2)**5*b/32  # A'(0) = -(-2)^5 b/32 = b
cc7b = sp.expand(A2).coeff(y, 2)
V7b = V_of(q, 0, b, cc7b)
conds = [sp.expand(sp.diff(V7b, y, k).subs(y, 2)) for k in range(5)]
sols = sp.solve(conds, [q2, b], dict=True)
check('O7 d=3, m=0, alpha=2: no (q2,b) with b!=0 and (y-2)^5 | V(y,q)', all(s.get(b, 0) == 0 for s in sols))

# ---------- O8: m != 0 branches are NOT annihilated by T (no m!=0 result available from (10)) ----------
Gm = G.subs({m: 1}); fm = f.subs({m: 1})
Dym = lambda r: sp.cancel(sp.diff(r, t)/sp.diff(fm, t))
val = sp.cancel(4*fm**2*(3*b-4*c*fm)*Dym(Dym(Gm)) - 6*b*fm*Dym(Gm) + (6*b-3*c*fm)*Gm)
check('O8 T does not annihilate the m=1 curve (consistent with note: no m!=0 exclusion)', val != 0)

# ---------- O9: hostile controls ----------
x = sp.symbols('x')
br = lambda P, Q: sp.expand(sp.diff(P, x)*sp.diff(Q, y) - sp.diff(P, y)*sp.diff(Q, x))
C_ab = x**2*y*(y+1)**3; D_ab = x*y*(y+1)
check('O9 Abhyankar: dC^dD = C dx^dy', sp.expand(br(C_ab, D_ab) - C_ab) == 0)
check('O9 Abhyankar bracket is not of the normalized form X^4 y + m X^3 + b X^2 + mu1 X + mu0 (deg_x 2)',
      sp.degree(br(C_ab, D_ab), x) == 2)
P_ = x + y**3; Q_ = y + P_**2
check('O9 automorphism bracket 1', br(P_, Q_) == 1)
check('O9 composition bracket 0', br(P_**2, P_**3) == 0)
# d=3, b=0 homogeneous solution q=y^3+m, A=-q^2/4 satisfies E=0 (outside bc!=0): survives, as it must
check('O9 d=3 b=c=0 solution q=y^3+m, A=-q^2/4 has E=0', E_of(y**3+m, -(y**3+m)**2/4, m, 0, 0) == 0)

print(f'\n{PASS} PASS, {FAIL} FAIL, {time.time()-t0:.1f} s')
