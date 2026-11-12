# Theorem S1 of result.md, checked symbolically (sympy, exact).
#  (a) the four coefficient equations of [P,Q] = x^4 y + mu3 x^3 + mu2 x^2 + mu1 x + mu0 for
#      P = x^3 y + x^2 p2 + x p1 + p0, Q = x^2 y + x q + q0;
#  (b) symmetric part / shear over C[y,1/y]: w = x + q/(2y), P = P_- + alpha + m Q, P_- = w (y w^2 + A/y);
#      even part of the Jacobian <=> the Abel equation (S); odd part <=> m' = (2q - mu3)/(2y^2) and alpha';
#  (c) the polynomiality conditions: q'(0) = 0, A(0) = -mu3^2/4, A'(0) = mu2, mu3 A''(0) = -6 mu1 (NO q''(0) term;
#      GGV 2013 print -2 mu3 q1''(0) in addition), and that (S) at orders y^2, y^3 gives mu3 A''(0) = -6 mu1 and
#      mu0 mu3 + mu1 mu2 = 0;
#  (d) the exact-derivative form y^4 (A^2/y^3)' = 2yAA' - 3A^2 and the heat form
#      3 exp(-(A/6) d_p^2) F = 2 A y^2 (A/y)',  F(p,y) = y^3 j(-p/y) = p^4 - mu3 p^3 + mu2 y p^2 - mu1 y^2 p + mu0 y^3;
#  (e) power-series check that (S) with the conditions of (c) and q''(0) free is equivalent to the x^0 equation.
import sympy as sp
x, y, w = sp.symbols('x y w')
m0, m1, m2, m3 = sp.symbols('mu0 mu1 mu2 mu3')
jx = lambda X: y * X**4 + m3 * X**3 + m2 * X**2 + m1 * X + m0
fn = lambda s: sp.Function(s)(y)
p2, p1, p0, q, q0 = map(fn, ('p2', 'p1', 'p0', 'q', 'q0'))
J = lambda P, Q, a, b: sp.expand(sp.diff(P, a) * sp.diff(Q, b) - sp.diff(P, b) * sp.diff(Q, a))

# (a)
P = x**3 * y + x**2 * p2 + x * p1 + p0; Q = x**2 * y + x * q + q0
E = sp.expand(J(P, Q, x, y) - jx(x))
eqs = [sp.expand(E.coeff(x, k)) for k in range(5)]
d = sp.diff
assert eqs[4] == 0
assert sp.expand(eqs[3] - (3*y*d(q, y) + 2*p2 - q - 2*y*d(p2, y) - m3)) == 0
assert sp.expand(eqs[2] - (3*y*d(q0, y) + 2*p2*d(q, y) - d(p2, y)*q + p1 - 2*y*d(p1, y) - m2)) == 0
assert sp.expand(eqs[1] - (2*p2*d(q0, y) + p1*d(q, y) - d(p1, y)*q - 2*y*d(p0, y) - m1)) == 0
assert sp.expand(eqs[0] - (p1*d(q0, y) - d(p0, y)*q - m0)) == 0
print('(a) four coefficient equations: OK (same as GGV 2013, section 3)')

# (b) decomposition, with arbitrary functions U, C0, m, alpha of y
U, C0, mm, al = map(fn, ('U', 'C0', 'm', 'alpha'))
s = q / (2 * y)
Pm = w * (y * w**2 + U); Qw = y * w**2 + C0; Pp = al + mm * Qw
Jm = J(Pm, Qw, y, w); Jp = J(Pp, Qw, y, w)
V = -d(C0, y)
assert sp.simplify(Jm - (-y*w**4 + (2*y*d(U, y) - U + 3*y*V)*w**2 + U*V)) == 0
assert sp.simplify(Jp - 2*y*w*(d(al, y) + d(mm, y)*Qw)) == 0
target = sp.expand(-jx(w - s))           # J_(y,w) = -J_(x,y) for the shear x = w - s
even = sp.expand((target + target.subs(w, -w)) / 2); odd = sp.expand((target - target.subs(w, -w)) / 2)
c0 = sp.expand(jx(-s)); c2 = sp.expand(sp.diff(jx(x), x, 2).subs(x, -s) / 2)
assert sp.simplify(even - (-(y*w**4 + c2*w**2 + c0))) == 0
assert sp.simplify(odd.coeff(w, 3) - (4*y*s - m3)) == 0
print('(b) J(P_-,Q) even, J(P_+,Q) odd; even part of -j(w-s) is -(y w^4 + c2 w^2 + c0), c0 = j(-s), c2 = j\'\'(-s)/2: OK')
# eliminate V from  U V = -c0,  2yU' - U + 3yV = -c2 :  U (2yU' - U + c2) = 3 y c0
A = fn('A'); pp = q / 2
F = pp**4 - m3*pp**3 + m2*y*pp**2 - m1*y**2*pp + m0*y**3
Fp = lambda e: sp.diff(e.subs(q, 2*sp.Symbol('P_')), sp.Symbol('P_'), 2).subs(sp.Symbol('P_'), q/2)
Fpp = sp.expand(12*pp**2 - 6*m3*pp + 2*m2*y)
Ueq = sp.expand((A/y) * (2*y*d(A/y, y) - A/y + c2) - 3*y*c0)
S_ = sp.expand(2*y*A*d(A, y) - 3*A**2 + A*Fpp/2 - 3*F)
assert sp.simplify(Ueq * y**2 - S_) == 0
GGV = sp.expand(6*(A - q**2/4 + m3*q/4 - m2*y/6)**2 - (4*y*A*d(A, y) + 6*(m3*q/4 - m2*y/6)**2 - m2*y*q**2 + 3*m1*y**2*q - 6*m0*y**3))
assert sp.simplify(GGV + 2 * S_) == 0
print('(b) eliminating V gives (S): 2yAA\' - 3A^2 + (A/2) F_pp(q/2,y) = 3 F(q/2,y), A = yU; (S) = -(1/2) GGV (3.8): OK')
# odd part with P_+ = alpha + m Q: w^3 coefficient 2 y^2 m' = 4 y s - mu3 ; relation to p2:
Pfull = sp.expand(P.subs(x, w - s))
mexpr = sp.expand(Pfull.coeff(w, 2) / y)   # m = coefficient of w^2 divided by y
assert sp.simplify(Pfull.coeff(w, 3) - y) == 0
assert sp.simplify(Pfull.coeff(w, 1) - mexpr * 0 - (A/y).subs(A, y*p1 - q*p2 + sp.Rational(3, 4)*q**2)) == 0
print('(b) P in the coordinate w: y w^3 + (y m) w^2 + (A/y) w + ..., with GGV\'s A = y p1 - q p2 + (3/4) q^2: OK')

# (d)
assert sp.simplify(y**4 * d(A**2 / y**3, y) - (2*y*A*d(A, y) - 3*A**2)) == 0
Pv = sp.Symbol('p')
Fv = Pv**4 - m3*Pv**3 + m2*y*Pv**2 - m1*y**2*Pv + m0*y**3
heat = Fv - (A/6)*sp.diff(Fv, Pv, 2) + (A/6)**2/2*sp.diff(Fv, Pv, 4)
Sv = 2*y*A*d(A, y) - 3*A**2 + A*sp.diff(Fv, Pv, 2)/2 - 3*Fv
assert sp.simplify(3*heat - 2*A*y**2*d(A/y, y) + Sv) == 0
assert sp.simplify(Fv - y**3 * jx(-Pv / y)) == 0
print('(d) (S) <=> 3 exp(-(A/6) d_p^2) F(p,y) = 2 A y^2 (A/y)\' at p = q/2, F = y^3 j(-p/y): OK')

# (c), (e): power series
N = 9
qc = list(sp.symbols('q0:%d' % N)); ac = list(sp.symbols('a0:%d' % N)); t = sp.Symbol('t')
qc[0] = m3
qs = sum(qc[i]*y**i for i in range(N)); As = sum(ac[i]*y**i for i in range(N))
tr = lambda e, k: sp.expand(sum(sp.expand(e).coeff(y, i)*y**i for i in range(k)))
rhs = sp.expand(m3 + qs - 3*y*sp.diff(qs, y))       # (J3): 2 p2 - 2 y p2' = mu3 + q - 3 y q'
print('(c) (J3) at order y^1:', sp.factor(rhs.coeff(y, 1)), '= 0  -> q\'(0) = 0; p2(0) =', rhs.coeff(y, 0) / 2)
qc[1] = 0; qs = sum(qc[i]*y**i for i in range(N)); rhs = sp.expand(m3 + qs - 3*y*sp.diff(qs, y))
p2s = sum((rhs.coeff(y, k)/(2 - 2*k) if k != 1 else t)*y**k for k in range(N))
num = sp.expand(As + qs*p2s - sp.Rational(3, 4)*qs**2)
print('(c) p1 = (A + q p2 - (3/4) q^2)/y polynomial iff A(0) =', sp.solve(num.coeff(y, 0), ac[0]))
num = num.subs(ac[0], -m3**2/4)
p1s = tr(sum(num.coeff(y, i)*y**(i - 1) for i in range(1, 2*N)), N - 1)
N2 = tr(m2 - 2*p2s*sp.diff(qs, y) - p1s + sp.diff(p2s, y)*qs + 2*y*sp.diff(p1s, y), N - 2)
print('(c) q0\' = N2/(3y) polynomial iff', sp.factor(N2.coeff(y, 0)), '= 0')
N2 = sp.expand(N2.subs(ac[1], m2)); q0p = sp.expand(sum(N2.coeff(y, i)*y**(i - 1) for i in range(1, N - 2))/3)
N1 = tr(2*p2s*q0p + p1s*sp.diff(qs, y) - sp.diff(p1s, y)*qs - m1, N - 3)
c3 = sp.factor(N1.coeff(y, 0))
print('(c) p0\' = N1/(2y) polynomial iff', c3, '= 0, i.e. mu3 A\'\'(0) = -6 mu1; contains q\'\'(0)?', qc[2] in c3.free_symbols)
Ss = sp.expand(-sp.Rational(1, 2)*(6*(As - qs**2/4 + m3*qs/4 - m2*y/6)**2 - (4*y*As*sp.diff(As, y) + 6*(m3*qs/4 - m2*y/6)**2 - m2*y*qs**2 + 3*m1*y**2*qs - 6*m0*y**3)))
Ss = sp.expand(Ss.subs({ac[0]: -m3**2/4, ac[1]: m2}))
print('(c) (S) at y^0, y^1:', Ss.coeff(y, 0), Ss.coeff(y, 1), '; at y^2:', sp.factor(Ss.coeff(y, 2)))
print('    at y^3 after mu3 a2 = -3 mu1:', sp.factor(Ss.coeff(y, 3).subs(ac[2], -3*m1/m3)))
N1 = sp.expand(N1.subs(ac[2], -3*m1/m3)); p0p = sp.expand(sum(N1.coeff(y, i)*y**(i - 1) for i in range(1, N - 3))/2)
J0 = tr(p1s*q0p - p0p*qs - m0, N - 4)
sub = {ac[1]: m2, ac[2]: -3*m1/m3, m0: -m1*m2/m3}
J0s = sp.expand(J0.subs(sub)); Sss = sp.expand(Ss.subs(sub))
solJ, solS = {}, {}
assert sp.simplify(J0s.coeff(y, 0)) == 0
for k in range(1, N - 4):
    aJ = sp.solve(sp.expand(J0s.coeff(y, k).subs(solJ)), ac[k + 3])[0]; solJ[ac[k + 3]] = aJ
    aS = sp.solve(sp.expand(Sss.coeff(y, k + 3).subs(solS)), ac[k + 3])[0]; solS[ac[k + 3]] = aS
    assert sp.simplify(aJ - aS) == 0
print('(e) with these conditions and q\'\'(0), q_3.. , a3, t = p2\'(0) free, the x^0 equation and (S) determine the same',
      'a4..a%d: OK' % (N - 2))

# (f) the two families of solutions with mu1 = 0, as actual pairs
c, k1, k2 = sp.symbols('c k1 k2')
QL = x**2*y + m3*x + m2; PL = x*QL
assert sp.expand(J(PL, QL, x, y) - (x**4*y + m3*x**3 + m2*x**2)) == 0
qC = 2 + c*y**3
QC = x**2*y + x*qC + c*y**2 + c**2*y**5/5 + k1
PC = x**3*y + x**2*(2 + 2*c*y**3) + x*(2*c*y**2 + c**2*y**5) + c**2*y**4/2 + c**3*y**7/7 + k2
assert sp.expand(J(PC, QC, x, y) - (x**4*y + 2*x**3)) == 0
AC = sp.expand(y*(2*c*y**2 + c**2*y**5) - qC*(2 + 2*c*y**3) + sp.Rational(3, 4)*qC**2)
assert sp.expand(AC + qC**2/4) == 0
print('(f) L: P = x Q, Q = x^2 y + mu3 x + mu2, [P,Q] = x^2 (x^2 y + mu3 x + mu2); C (mu3 = 2): q = 2 + c y^3, A = -q^2/4,',
      '[P,Q] = x^3 (x y + 2); both have mu1 = mu0 = 0: OK')
# general mu3: A = -q^2/4 solves (S) with mu2 = mu1 = mu0 = 0 iff y q' = 3 (q - mu3)
qq = fn('q'); AA = -qq**2/4
Sq = sp.expand(2*y*AA*d(AA, y) - 3*AA**2 + AA*(sp.Rational(3, 2)*qq**2 - sp.Rational(3, 2)*m3*qq) - (sp.Rational(3, 16)*qq**4 - sp.Rational(3, 8)*m3*qq**3))
assert sp.simplify(Sq - qq**3*(y*d(qq, y) - 3*(qq - m3))/4) == 0
print('(f) with A = -q^2/4, mu2 = mu1 = mu0 = 0, (S) reads q^3 (y q\' - 3 (q - mu3))/4 = 0: OK')

# (g) first order at the trivial solution A0 = -mu3^2/4 + mu2 y, q0 = mu3, mu1 = 0
eps = sp.Symbol('eps'); al = fn('alpha'); ka = fn('kappa'); dm = sp.Symbol('dmu1')
A1 = -m3**2/4 + m2*y + eps*al; q1_ = m3 + eps*ka; mu1e = eps*dm; mu0e = -mu1e*m2/m3
Res = (2*y*A1*d(A1, y) - 3*A1**2 + A1*(sp.Rational(3, 2)*q1_**2 - sp.Rational(3, 2)*m3*q1_ + m2*y)
       - (sp.Rational(3, 16)*q1_**4 - sp.Rational(3, 8)*m3*q1_**3 + sp.Rational(3, 4)*m2*y*q1_**2 - sp.Rational(3, 2)*mu1e*y**2*q1_ + 3*mu0e*y**3))
lin = sp.expand(sp.diff(Res, eps).subs(eps, 0))
assert sp.expand(Res.subs(eps, 0)) == 0
assert ka not in lin.atoms(sp.Function) and not lin.has(ka)
Lop = sp.expand(lin.subs(dm, 0))
assert sp.simplify(Lop - (-(m3**2/2)*y*d(al, y) + 2*m2*y**2*d(al, y) + sp.Rational(3, 2)*m3**2*al - 3*m2*y*al)) == 0
assert sp.simplify(lin.subs(al, -3*dm*y**2/m3).doit()) == 0
print('(g) linearisation at the trivial solution: no kappa = dq term; L(alpha) = -(mu3^2/2) y alpha\' + 2 mu2 y^2 alpha\'',
      '+ (3/2) mu3^2 alpha - 3 mu2 y alpha; dA = -(3 dmu1/mu3) y^2 solves it exactly: OK')
