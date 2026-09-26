"""Exact identities and independent behavioral controls; Python 3 + SymPy."""
import json
import sympy as s

q, w, r = s.symbols('q w r')
a, b, v, lam, k0, k1, k2 = s.symbols('a b v lam k0 k1 k2')
A, B = w-v, a*w+b
K = k0+k1*w+k2*w**2
H = lam*w**3*(w-1)
R = 6*w**2-(5+4*v)*w+3*v
D = lam*w**2*R
U = q*A+B
C = k0*w+k1*w**2/2+k2*w**3/3
F = H/q**2+U**2+C
e = A**2*q**4+A*B*q**3-H
N = H.diff(w)+q**2*(2*U*(q+a)+K)
J = D+2*a*A**2*q**3+A*(2*a*B+K)*q**2
assert s.cancel(q**3*s.diff(F,q)-2*e) == 0
assert s.cancel(q**2*s.diff(F,w)-N) == 0
assert s.expand(A*N-2*e-J) == 0

# Resultant computation with independent abstract coefficients keeps it small.
aa, bb, hh, dd, kk, alpha = s.symbols('aa bb hh dd kk alpha')
eq = aa**2*q**4+aa*bb*q**3-hh
jq = dd+2*alpha*aa**2*q**3+aa*(2*alpha*bb+kk)*q**2
T = (16*aa**3*hh**3*alpha**4-8*aa**2*bb*dd*hh**2*alpha**3
     -16*aa**2*dd*hh**2*kk*alpha**2-8*aa*bb**3*hh**2*kk*alpha**3
     -12*aa*bb**2*hh**2*kk**2*alpha**2-2*aa*bb*dd**2*hh*kk*alpha
     -6*aa*bb*hh**2*kk**3*alpha-aa*dd**4+2*aa*dd**2*hh*kk**2
     -aa*hh**2*kk**4-bb**2*dd**3*kk)
assert s.expand(s.resultant(eq,jq,q)+aa**5*T) == 0
Tactual = T.subs({aa:A,bb:B,hh:H,dd:D,kk:K,alpha:a})
Z = s.Poly(s.cancel(Tactual/(lam**2*w**6)),w)
assert Z.degree() == 11
assert s.factor(Z.nth(11)) == -(k2**2-36*lam)**2
assert s.factor(Z.eval(0)-k0*v*((k0+2*a*b)**3-27*lam*b**2*v**2)) == 0
assert s.factor(Z.eval(v)+8*lam*v**3*(v-1)**3*(a*v+b)**2*K.subs(w,v)) == 0
Q1 = lam*(v-1)**2+(a+b)**2*(k0+k1+k2)
assert s.factor(Z.eval(1)-lam*(v-1)**3*Q1) == 0

# Positive exact algebraic-root control: a=0,b=lam=1,v=2,C=w.
params = {a:0,b:1,lam:1,v:2,k0:1,k1:0,k2:0}
z = s.Poly(Z.as_expr().subs(params),w)
d = D.subs(params)
h = H.subs(params)
qn, qd = d**2-h, d
assert z.degree() == 11
assert s.gcd(z,s.Poly(w*(w-1)*(w-2)*qn*qd,w)).degree() == 0
for expression in [e,N]:
    num = s.together(expression.subs(params).subs(q,qn/qd)).as_numer_denom()[0]
    assert s.rem(s.Poly(num,w),z).is_zero

# Exceptional w=0 critical point is native, though it is outside decoder image.
zero_params = {a:0,b:1,lam:1,v:2,k0:0,k1:2,k2:0}
assert e.subs(zero_params).subs({q:s.Rational(1,2),w:0}) == 0
assert N.subs(zero_params).subs({q:s.Rational(1,2),w:0}) == 0

# Negative behavioral control: native q has no critical point.
# Its Hamiltonian vanishes only if q^2=2w-1=0, inconsistent with the surface.
ideal = s.groebner([q*q,2*w-1,q*q*r-w*(w-1)],q,w,r)
assert list(ideal) == [1]
# Spurious root control: at w=v, e is a nonzero constant under all allowed inputs.
assert s.factor(e.subs(w,v)) == -lam*v**3*(v-1)
# Deliberate mutation: flipping C' in the cleared derivative must be detected.
mutated_N = H.diff(w)+q*q*(2*U*(q+a)-K)
assert s.expand(A*mutated_N-2*e-J+2*A*K*q*q) == 0
assert s.expand(A*mutated_N-2*e-J) != 0
print(json.dumps({
    'symbolic_derivatives_and_resultant':'PASS',
    'all_three_exceptional_values':'PASS',
    'actual_algebraic_critical_control':'PASS',
    'native_w0_critical_control':'PASS',
    'critical_free_native_q_negative_control':'PASS',
    'spurious_v_and_mutated_sign_controls':'PASS',
    'control_Z_degree':z.degree(),
    'control_Z_at_0_1_v':[str(z.eval(t)) for t in [0,1,2]]
},indent=2))
