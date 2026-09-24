"""Exact identities over Q(a,b,u); no finite specialization is used."""
import json
import sympy as s

t, u, a, b = s.symbols('t u a b')
H = t**2 + a*t + b
R = H**2-u
D = t*(t-1)
L = u*H-H*R/2+3*H*R**2/(8*u)
N = s.rem(s.expand(L*D), s.expand(R**3), t)
F = (9*(a+1)*t**4 + (4*a*a-6*a+8*b-10)*t**3
     + (-5*a*a+2*a*b-5*a-10*b)*t**2
     + (-4*a*b-2*b*b)*t+b*b)
S = (2*t-1)*u+F

# The cusp equation is an independent oracle for the interpolation jets.
checks = {
    'cusp_value': s.rem(s.expand(N-u*H*D), R, t) == 0,
    'cusp_equation_order_three':
        s.rem(s.expand(N**2-u**3*D**2), s.expand(R**3), t) == 0,
    'derivative_factorization':
        s.cancel(s.diff(N,t)*D-N*s.diff(D,t)+3*R**2*S/(8*u)) == 0,
    'exception_a_minus_one':
        s.expand(S.subs(a,-1)-(2*t-1)*(u-b*b+4*b*t*t-4*b*t)) == 0,
    'half_value':
        s.factor(F.subs(t,s.Rational(1,2))+(a+1)*(12*a+24*b+11)/16) == 0,
    'exception_cancellation':
        s.rem(s.expand(S.subs(b,-(12*a+11)/24)), 2*t-1, t) == 0,
}
assert all(checks.values()), checks
print(json.dumps({'status':'PASS', 'field':'Q(a,b,u)', 'checks':checks}, indent=2))
