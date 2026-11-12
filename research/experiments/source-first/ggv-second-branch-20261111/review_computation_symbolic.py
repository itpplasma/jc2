# Independent review (computation lens): symbolic checks of S1, S3, S6, S7, S10, written from the stated
# equations only (no author script imported).  sympy, exact.
import sympy as sp

y, x, w = sp.symbols('y x w')
mu0, mu1, mu2, mu3 = sp.symbols('mu0 mu1 mu2 mu3')
P0, P1, P2, Qf, Q0 = [sp.Function(n)(y) for n in ('p0', 'p1', 'p2', 'q', 'q0')]
j = x**4*y + mu3*x**3 + mu2*x**2 + mu1*x + mu0
P = x**3*y + x**2*P2 + x*P1 + P0
Q = x**2*y + x*Qf + Q0
br = sp.expand(sp.diff(P, x)*sp.diff(Q, y) - sp.diff(P, y)*sp.diff(Q, x) - j)
E = [sp.expand(br.coeff(x, k)) for k in range(5)]
d = lambda f: sp.diff(f, y)
# GGV p.6 printed system
ggv = [None, 2*P2*d(Q0) + P1*d(Qf) - d(P1)*Qf - 2*y*d(P0) - mu1,
       3*y*d(Q0) + 2*P2*d(Qf) - d(P2)*Qf + P1 - 2*y*d(P1) - mu2,
       3*y*d(Qf) - Qf + 2*P2 - 2*y*d(P2) - mu3]
ggv[0] = P1*d(Q0) - d(P0)*Qf - mu0
print('(1) x^4 coefficient vanishes:', E[4] == 0,
      '| E_k = GGV system for k=0..3:', all(sp.expand(E[k] - ggv[k]) == 0 for k in range(4)))

# (2) Theorem 1 identity: (S) = 3 y^3 e0 - y A e2, e0/e2 = w^0/w^2 coefficients after x = w - q/(2y).
A = y*P1 - Qf*P2 + sp.Rational(3, 4)*Qf**2
F = lambda p: y**3*j.subs(x, -p/y)
pp = sp.symbols('pp')
Fpp = sp.diff(F(pp), pp, 2).subs(pp, Qf/2)
S = 2*y*A*d(A) - 3*A**2 + A/2*Fpp - 3*F(Qf/2)
s = Qf/(2*y)
brw = sp.expand(sum(E[k]*(w - s)**k for k in range(4)))
e0 = brw.coeff(w, 0); e2 = brw.coeff(w, 2)
print('(2) (S) == 3y^3 e0 - y A e2 identically in p0,p1,p2,q,q0:',
      sp.simplify(sp.expand(S - (3*y**3*e0 - y*A*e2))) == 0)
# GGV (3.8) as printed: 6(A - q^2/4 + mu3 q/4 - mu2 y/6)^2 - [4yAA' + 6(mu3 q/4 - mu2 y/6)^2 - mu2 y q^2 + 3 mu1 y^2 q - 6 mu0 y^3]
Af, qf = sp.Function('A')(y), sp.Function('qq')(y)
Fq = lambda p: y**3*j.subs(x, -p/y)
Sg = 2*y*Af*d(Af) - 3*Af**2 + Af/2*sp.diff(Fq(pp), pp, 2).subs(pp, qf/2) - 3*Fq(qf/2)
g38 = 6*(Af - qf**2/4 + mu3*qf/4 - mu2*y/6)**2 - (4*y*Af*d(Af) + 6*(mu3*qf/4 - mu2*y/6)**2 - mu2*y*qf**2 + 3*mu1*y**2*qf - 6*mu0*y**3)
print('(3) (S) == -(1/2) GGV(3.8):', sp.expand(Sg + g38/2) == 0)
# equivalent forms
lhs1 = y**4*d(Af**2/y**3); rhs1 = 3*Fq(pp) - Af/2*sp.diff(Fq(pp), pp, 2)
print('    y^4 (A^2/y^3)\' = 3F - (A/2)F_pp at p=q/2  <=> (S):',
      sp.expand(sp.expand(lhs1 - rhs1.subs(pp, qf/2)) - Sg) == 0)
heat = sum((-Af/6)**k/sp.factorial(k)*sp.diff(Fq(pp), pp, 2*k) for k in range(3))   # F quartic in p
print('    3 exp(-(A/6) d_p^2) F = 2 A y^2 (A/y)\' at p=q/2  <=> (S) up to sign:',
      sp.simplify(sp.expand(3*heat.subs(pp, qf/2) - 2*Af*y**2*d(Af/y)) + Sg) == 0)

# (4) Third condition of (3.9) from the four equations, truncated power series, generic coefficients.
K = 6
c = sp.symbols('c0:%d' % K); b = sp.symbols('b0:%d' % K); r = sp.symbols('r0:%d' % K)
qs = sum(c[k]*y**k for k in range(K)); p2s = sum(b[k]*y**k for k in range(K)); p1s = sum(r[k]*y**k for k in range(K))
J3 = sp.expand(3*y*d(qs) - qs + 2*p2s - 2*y*d(p2s) - mu3)
sol3 = sp.solve([J3.coeff(y, k) for k in range(3)], [b[0], c[1], b[2]], dict=True)[0]
sub = {**sol3, c[0]: mu3}
sub = {k: sp.sympify(v).subs(c[0], mu3) for k, v in sub.items()}; sub[c[0]] = mu3; sub[b[1]] = 0   # p2'(0)=0
N2 = sp.expand((mu2 - 2*p2s*d(qs) + d(p2s)*qs - p1s + 2*y*d(p1s)).subs(sub))
cond2 = N2.coeff(y, 0)
q0p0 = sp.expand(N2.coeff(y, 1)/3)                      # q0'(0) once N2(0)=0
N1_0 = sp.expand(((2*p2s.subs(sub)*q0p0 + p1s*d(qs) - d(p1s)*qs - mu1).subs(sub)).subs(y, 0))
As = sp.expand((y*p1s - qs*p2s + sp.Rational(3, 4)*qs**2).subs(sub))
a2 = As.coeff(y, 2)
print('(4) b0, c1, b2 from (J3):', sol3, '| N2(0) =', cond2, '| A\'(0) =', As.coeff(y, 1))
print('    N1(0) =', sp.factor(N1_0), '; N1(0) + (mu3 A\'\'(0) + 6 mu1)/6 =',
      sp.simplify(N1_0 + (mu3*2*a2 + 6*mu1)/6), '; contains c2 = q\'\'(0)/2:', N1_0.has(c[2]))
print('    printed (3.9) residual minus derived residual = ', sp.expand((mu3*2*a2 + 6*mu1 + 2*mu3*2*c[2]) - (mu3*2*a2 + 6*mu1)))

# (5) orders of (S) for polynomial q, A with the four initial conditions (generic c_k, a_k)
Ks = 8
cc = sp.symbols('c2:%d' % Ks); aa = sp.symbols('a2:%d' % (2*Ks))
qq = mu3 + sum(cc[i]*y**(i + 2) for i in range(len(cc)))
AA = -mu3**2/4 + mu2*y + sum(aa[i]*y**(i + 2) for i in range(len(aa)))
SS = sp.expand(Sg.subs({Af: AA, qf: qq}).doit())
print('(5) (S) at y^0, y^1:', SS.coeff(y, 0), SS.coeff(y, 1), '| y^2:', sp.factor(SS.coeff(y, 2)))
s3 = sp.factor(SS.coeff(y, 3).subs(aa[0], -3*mu1/mu3))
print('    y^3 after mu3 a2 = -3 mu1:', s3)
for k in range(4, 9):
    coeffk = sp.expand(SS.coeff(y, k)).coeff(aa[k - 2])
    print('    coefficient of a_%d at y^%d: %s  (-(k-3) mu3^2/2 = %s)' % (k, k, sp.factor(coeffk), -(k - 3)*mu3**2/2))

# (6) families L and C as explicit pairs
Lq = x**2*y + mu3*x + mu2; LP = x*Lq
print('(6) L: [xQ, Q] =', sp.factor(sp.expand(sp.diff(LP, x)*sp.diff(Lq, y) - sp.diff(LP, y)*sp.diff(Lq, x))))
cs = sp.Symbol('c')
CQ = x**2*y + x*(2 + cs*y**3) + cs*y**2 + cs**2*y**5/5
CP = x**3*y + x**2*(2 + 2*cs*y**3) + x*(2*cs*y**2 + cs**2*y**5) + cs**2*y**4/2 + cs**3*y**7/7
print('    C (mu3=2): [P,Q] =', sp.factor(sp.expand(sp.diff(CP, x)*sp.diff(CQ, y) - sp.diff(CP, y)*sp.diff(CQ, x))))
Cs = sp.expand(Sg.subs({Af: -(2 + cs*y**3)**2/4, qf: 2 + cs*y**3}).doit().subs({mu3: 2, mu2: 0, mu1: 0, mu0: 0}))
Ls = sp.expand(Sg.subs({Af: -mu3**2/4 + mu2*y, qf: mu3}).doit().subs({mu1: 0, mu0: 0}))
print('    (S) on C:', Cs, '| (S) on L:', Ls)
# C for general mu3: q = mu3 + c y^3, A = -q^2/4, mu2=mu1=mu0=0
Cg = sp.factor(sp.expand(Sg.subs({Af: -(mu3 + cs*y**3)**2/4, qf: mu3 + cs*y**3}).doit().subs({mu2: 0, mu1: 0, mu0: 0})))
print('    (S) on C, general mu3:', Cg)

# (7) linearisation at a point of L
ka, al, eps = sp.Function('kappa')(y), sp.Function('alpha')(y), sp.Symbol('eps')
dmu1 = sp.Symbol('dmu1')
lin = sp.expand(sp.diff(Sg.subs({Af: -mu3**2/4 + mu2*y + eps*al, qf: mu3 + eps*ka}).doit()
                        .subs({mu1: eps*dmu1, mu0: -eps*dmu1*mu2/mu3}), eps).subs(eps, 0))
print('(7) linearised (S) contains kappa:', lin.has(ka))
Lop = -(mu3**2/2)*y*d(al) + 2*mu2*y**2*d(al) + sp.Rational(3, 2)*mu3**2*al - 3*mu2*y*al
print('    operator matches stated L(alpha) up to the dmu1 source:', sp.expand(lin - Lop).has(al) is False)
print('    dA = -(3 dmu1/mu3) y^2 solves it:', sp.simplify(lin.subs(al, -3*dmu1/mu3*y**2).doit()) == 0)
hsol = y**3*(mu3**2/2 - 2*mu2*y)**sp.Rational(-3, 2)
print('    homogeneous solution y^3 (mu3^2/2 - 2 mu2 y)^(-3/2):', sp.simplify(Lop.subs(al, hsol).doit()) == 0)

# (8) S10: j(x - h): cubic coefficient and linear coefficient at h = mu3/(4y)
h = sp.Symbol('h')
jh = sp.expand(j.subs(x, x - h))
print('(8) cubic coefficient of j(x-h):', sp.factor(jh.coeff(x, 3)), '| linear coefficient at h=mu3/(4y):',
      sp.factor(jh.coeff(x, 1).subs(h, mu3/(4*y))))

# (9) GGV section 3.1 example (does not satisfy (3.9)): A = 1 - y^3 - y^6/4, q = y^3 + 2, mu0 = 1, mu1 = mu2 = 0, mu3 = 2
for m0 in (1, 2):
    ex = sp.expand(Sg.subs({Af: 1 - y**3 - y**6/4, qf: y**3 + 2}).doit().subs({mu0: m0, mu1: 0, mu2: 0, mu3: 2}))
    print('(9) GGV 3.1 example (A(0)=1, violates (3.9)) with mu0 = %d: (S) residual = %s' % (m0, ex))
# their explicit Laurent pair of section 3.1 (p0, q0 with poles), bracket computed directly
Pe = x**3*y + 2*x**2*(y**3 + 1) + x*(y**5 + 2*y**2 + 2/y) + y**7/7 + y**4/2 + 1/y**2
Qe = x**2*y + x*(y**3 + 2) + y**5/5 + y**2 + 2/y
print('    their Laurent pair: [P,Q] =', sp.factor(sp.expand(sp.diff(Pe, x)*sp.diff(Qe, y) - sp.diff(Pe, y)*sp.diff(Qe, x))),
      '(so mu0 = 2 in their example; the printed mu0 = 1 does not satisfy (3.8))')
