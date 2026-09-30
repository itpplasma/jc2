import sympy as sp
y, x, X = sp.symbols('y x X')
m0, m1, m2, m3 = sp.symbols('mu0 mu1 mu2 mu3')
A = sp.Function('A')(y)
q1 = sp.Function('q1')(y)
L = 3*q1**2 - 3*m3*q1 + 2*m2*y
V = (sp.Rational(3, 8)*q1**4 - sp.Rational(3, 4)*m3*q1**3
     + sp.Rational(3, 2)*m2*y*q1**2 - 3*m1*y**2*q1 + 6*m0*y**3)
M = 4*y*A.diff(y) - 6*A + L
AMV = sp.expand(A*M - V)

# (1) GGV (3.8) as quoted in docs/b16-proof/b16-proof.md, B1
lhs38 = 6*(A - q1**2/4 + m3*q1/4 - m2*y/6)**2
rhs38 = (4*y*A*A.diff(y) + 6*(m3*q1/4 - m2*y/6)**2 - m2*y*q1**2
         + 3*m1*y**2*q1 - 6*m0*y**3)
print('(lhs-rhs)(3.8) == -(A*M-V):', sp.expand(lhs38 - rhs38 + AMV) == 0)

# (2) low-degree form 6(A-T)^2 - 4yAA' = R with deg R <= 2d+1
T = (q1**2 - m3*q1)/4 + m2*y/6
R = 6*(m3*q1/4 - m2*y/6)**2 - m2*y*q1**2 + 3*m1*y**2*q1 - 6*m0*y**3
print('low-degree form == (3.8):',
      sp.expand(6*(A - T)**2 - 4*y*A*A.diff(y) - R - (lhs38 - rhs38)) == 0)

# (3) rows of J(P,Q) = x^4 y + mu(x) and A as a chart coefficient
p0, p1, p2, q0 = [sp.Function(n)(y) for n in ('p0', 'p1', 'p2', 'q0')]
P = x**3*y + x**2*p2 + x*p1 + p0
Q = x**2*y + x*q1 + q0
J = sp.expand(P.diff(x)*Q.diff(y) - P.diff(y)*Q.diff(x))
f = x**4*y + m3*x**3 + m2*x**2 + m1*x + m0
for k in range(5):
    print('row x^%d:' % k, sp.expand(J - f).coeff(x, k))
Pc = sp.expand((y**2*P).subs(x, (X - q1/2)/y))
print('X-coeff of y^2 P in X=xy+q1/2 equals y p1 - q1 p2 + 3/4 q1^2:',
      sp.simplify(Pc.coeff(X, 1) - (y*p1 - q1*p2 + sp.Rational(3, 4)*q1**2)) == 0)
Qc = sp.expand((y*Q).subs(x, (X - q1/2)/y))
print('y Q in chart:', sp.collect(Qc, X))

# (4) low rows and the resonance for monic q1 of degree d with the GGV initial conditions
for d in (3, 4, 5):
    qs = sp.symbols('q2:%d' % d)
    As = sp.symbols('a2:%d' % (2*d + 1))
    q1p = y**d + sum(qs[i-2]*y**i for i in range(2, d)) + m3
    Ap = -m3**2/4 + m2*y + sum(As[i-2]*y**i for i in range(2, 2*d + 1))
    Lp = 3*q1p**2 - 3*m3*q1p + 2*m2*y
    Vp = (sp.Rational(3, 8)*q1p**4 - sp.Rational(3, 4)*m3*q1p**3
          + sp.Rational(3, 2)*m2*y*q1p**2 - 3*m1*y**2*q1p + 6*m0*y**3)
    E = sp.expand(Ap*(4*y*Ap.diff(y) - 6*Ap + Lp) - Vp)
    rows = [sp.factor(E.coeff(y, k)) for k in range(4)]
    assert rows[0] == 0 and rows[1] == 0
    assert sp.expand(rows[2] - m3*(As[0]*m3 + 3*m1)) == 0
    assert sp.expand(rows[3] - 2*(As[0]*m2 - 3*m0)) == 0
    assert sp.expand(E.coeff(y, 3)).coeff(As[1]) == 0   # resonance k=3: a3 absent
    lam = sp.symbols('lam')
    top = sp.expand(E.coeff(y, 4*d).subs(As[-1], lam))
    assert sp.expand(top - ((8*d - 6)*lam**2 + 3*lam - sp.Rational(3, 8))) == 0
    print('d=%d: rows y^0,y^1 vanish; y^2, y^3 (resonant) and top row as stated' % d)
