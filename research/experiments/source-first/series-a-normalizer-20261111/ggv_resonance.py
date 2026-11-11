# GGV 2013, equation (3.8) with conditions (3.9): expand at y = 0.
#   6 (A - q1^2/4 + (mu3/4) q1 - (mu2/6) y)^2 = 4 y A A' + 6 ((mu3/4) q1 - (mu2/6) y)^2 - mu2 y q1^2 + 3 mu1 y^2 q1 - 6 mu0 y^3
#   A(0) = -mu3^2/4, A'(0) = mu2, q1(0) = mu3, q1'(0) = 0.
# Claim: the coefficient of y^k determines a_k with factor (3-k) mu3^2 (for mu3 != 0), so k = 3 is a resonance,
# and the compatibility condition there is  mu0 mu3 + mu1 mu2 = 0  (the residue relation), given the third condition of (3.9).
import sympy as sp
y,m0,m1,m2,m3=sp.symbols('y mu0 mu1 mu2 mu3')
a2,a3,a4,c2,c3,c4=sp.symbols('a2 a3 a4 c2 c3 c4')
A=-m3**2/4+m2*y+a2*y**2+a3*y**3+a4*y**4
q=m3+c2*y**2+c3*y**3+c4*y**4
E=sp.expand(6*(A-q**2/4+m3*q/4-m2*y/6)**2-(4*y*A*sp.diff(A,y)+6*(m3*q/4-m2*y/6)**2-m2*y*q**2+3*m1*y**2*q-6*m0*y**3))
for k in range(0,4):
    print('y^%d:'%k, sp.factor(E.coeff(y,k)))
# order 2 gives a2; (3.9): mu3*A''(0) = -6 mu1 - 2 mu3 q1''(0), i.e. 2 mu3 a2 = -6 mu1 - 4 mu3 c2
sol_a2=sp.solve(E.coeff(y,2),a2)
print('a2 from order 2:',sol_a2)
e3=sp.simplify(E.coeff(y,3).subs(a2,sol_a2[0]))
print('order 3 after substituting a2:', sp.factor(e3))
print('third condition of (3.9) with this a2:', sp.factor(2*m3*sol_a2[0]+6*m1+4*m3*c2))
