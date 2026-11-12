# Reviewer script (independent of the author's modules). See review-proof.md.
# Independent check of the third condition of GGV (3.9) from GGV's printed (3.5), (3.6) and the definition of A.
import sympy as sp
y, m0, m1, m2, m3 = sp.symbols('y mu0 mu1 mu2 mu3')
N = 6
f = sp.symbols('f1:%d' % N); r = sp.symbols('r0:%d' % N)
F = sum(f[i-1]*y**i for i in range(1, N))            # F in y K[y]
p1 = sum(r[i]*y**i for i in range(N))
Fp, Fpp = sp.diff(F, y), sp.diff(F, y, 2)
q1 = m3 + y**2*Fp; p2 = m3 + y*F + sp.Rational(3, 2)*y**2*Fp
# first equation check
assert sp.expand(3*y*sp.diff(q1, y) - q1 + 2*p2 - 2*y*sp.diff(p2, y) - m3) == 0
num5 = -2*p1 + 2*m2 + 2*m3*F + 4*y*sp.diff(p1, y) - 6*y**2*F*Fp - m3*y**2*Fpp - 4*y**3*Fp**2 - 4*y**3*F*Fpp - 3*y**4*Fp*Fpp
# compare (3.5) with the second equation solved for q0'
N2 = m2 - 2*p2*sp.diff(q1, y) + sp.diff(p2, y)*q1 - p1 + 2*y*sp.diff(p1, y)
print('(3.5) numerator == 2*N2 :', sp.expand(num5 - 2*N2) == 0)
c0 = sp.expand(num5).coeff(y, 0)
print('q0 poly needs', sp.factor(c0), '= 0')
sol = sp.solve(c0, r[0])[0]
q0p = sp.expand(sp.expand(num5.subs(r[0], sol))/(6*y))
print('q0prime(0) =', sp.factor(q0p.subs(y, 0)))
num6 = y*p1*(2*Fp + y*Fpp) - m1 - sp.diff(p1, y)*(m3 + y**2*Fp) + (2*m3 + y*(2*F + 3*y*Fp))*q0p
num6 = sp.expand(num6.subs(r[0], sol))
# compare with third equation solved for 2y p0'
N1 = sp.expand((2*p2*q0p + p1*sp.diff(q1, y) - sp.diff(p1, y)*q1 - m1).subs(r[0], sol))
print('(3.6) numerator == N1 :', sp.expand(num6 - N1) == 0)
cond = sp.expand(num6.subs(y, 0))
A = sp.expand(y*p1 - q1*p2 + sp.Rational(3, 4)*q1**2)
App0 = sp.expand(sp.diff(A, y, 2).subs(y, 0))
print('A(0) =', A.subs(y, 0), ' Aprime(0)=', sp.expand(sp.diff(A, y).subs(y, 0)), ' (with r0 = mu2 ->', sp.expand(sp.diff(A, y).subs(y, 0)).subs(r[0], sol), ')')
q1pp0 = sp.diff(q1, y, 2).subs(y, 0)
correct = sp.expand(m3*App0 + 6*m1); printed = sp.expand(m3*App0 + 6*m1 + 2*m3*q1pp0)
print('p0 poly condition:', cond)
print('cond / (mu3 A\'\'(0) + 6 mu1) =', sp.simplify(cond/correct))
print('printed condition minus correct:', sp.factor(printed - correct), '; q1\'\'(0) =', q1pp0)
