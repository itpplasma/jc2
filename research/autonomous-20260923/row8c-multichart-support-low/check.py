"""Exact example/oracle checks, not a finite-degree proof of admission."""
import sympy as s

x, y, t, B, z, w = s.symbols('x y t B z w')
for m in (2, 3, 4):
    for i in range(6):
        for j in range(6):
            k, n = (m+1)*j-m*i, i-j
            assert k+(m+1)*n == i and k+m*n == j
            direct = (x**i*y**j).subs({x:B/t**m, y:t**(m+1)/B}, simultaneous=True)
            assert s.cancel(direct-t**k*B**n) == 0
    xx, yy = B/t**m, t**(m+1)/B
    assert s.cancel(s.diff(xx,t)*s.diff(yy,B)-s.diff(xx,B)*s.diff(yy,t)+1/B)==0

# Independent original-coordinate differentiation of the support control.
b, W = x**3*y**2, x**2*y
S = x*(1-b)+W**3*(b-1)**2
Q = S**3+S-s.Rational(3,2)*x*y
assert S.subs(x,0)==0
assert s.diff(S,x).subs(x,0)==1
assert s.diff(S,y).subs(x,0)==0
for N in (2,3,7):
    P=S**2-y+y**N
    px=s.diff(P,x).subs(x,0)
    py=s.diff(P,y).subs(x,0)
    jac_line=px*s.diff(Q,y).subs(x,0)-py*s.diff(Q,x).subs(x,0)
    assert px==0 and s.expand(py+1-N*y**(N-1))==0
    assert s.expand(jac_line-(1-N*y**(N-1))*(1-s.Rational(3,2)*y))==0

# Substitution oracle for E and M, independent of the Taylor-layer equations.
S_E=S.subs({x:(1+t*z)/t**2,y:t**3/(1+t*z)}, simultaneous=True)
assert s.cancel(S_E-t**-1*(-(1+t*z)*z+(1+t*z)**3*z**2))==0
S_M=S_E.subs(z,t*w)
assert s.cancel(S_M-(-(1+t**2*w)*w+(1+t**2*w)**3*t*w**2))==0
assert s.limit(t*S_E,t,0)==z**2-z
assert s.limit(S_M,t,0)==-w
# A negative control: x has E pole two, so a pole-one specification rejects it.
assert s.limit(t**2*((1+t*z)/t**2),t,0)==1
# A positive full-Keller control checks the sign/exponent in (K).
A=B/t**2
C=t**3/B
assert s.cancel(s.diff(A,t)*s.diff(C,B)-s.diff(A,B)*s.diff(C,t)+1/B)==0
# A mutated pair must fail the same full rational identity.
assert s.cancel(s.diff(A,t)*s.diff(C**2,B)-s.diff(A,B)*s.diff(C**2,t)+1/B)!=0
print('PASS: 108 original monomial substitutions; chart two-form; E/M transitions;')
print('full-J sign positive/mutated controls; critical-point family N=2,3,7.')
print('Scope: identities and controls only; no bounded Keller search or admission theorem.')
