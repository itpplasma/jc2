#!/usr/bin/env python3
"""Exact algebra oracle for one cusp/two-corridor geometry, not a topology test."""
import sympy as S

t, u, s, x, b = S.symbols('t u s x b', real=True)
p = t**4 + 4*t
q = t**6 + 6*t**3 + 6*t**2
R = 3*t**6-6*t**5+8*t**4+20*t**3-12*t**2-4*t+92
H = t**5-2*t**4+3*t**3-3*t**2+t+1

dp = S.div(p-p.subs(t,u),t-u,t)[0]
dq = S.div(q-q.subs(t,u),t-u,t)[0]
assert S.factor(S.resultant(dp,dq,u)) == 8*(t+1)**2*R
assert S.gcd(R,S.diff(R,t)) == 1
assert R.subs(t,-1) != 0
assert S.gcd(R,S.diff(p,t)) == 1
assert S.Poly(S.gcd(S.diff(p,t),S.diff(q,t)),t).monic().as_expr() == t+1
assert S.expand(S.diff(p,t)*S.diff(q,t,2)-S.diff(q,t)*S.diff(p,t,2)
                -48*(t+1)**2*H) == 0
assert S.gcd(H,S.diff(H,t)) == 1
assert H.subs(t,-1) == -9
assert S.gcd(H,R) == 1
assert (S.diff(p,t,2)*S.diff(q,t,3)-S.diff(p,t,3)*S.diff(q,t,2)).subs(t,-1) == -864

v = (s**3+4)/(2*s)
w = (s**3-4)/(2*s)
assert S.factor(s**5-4*s**3*v+3*s*v*v+6*(s*s-v)+6*s+s*(s**4-4*s-24)/4) == 0
assert S.expand((s+2)*(s**3-2*s*s+4*s-12)-(s**4-4*s-24)) == 0
assert S.factor(s*s-4*v+(s**3+8)/s) == 0
B = 9*x**3+188*x*x+1344*x+3312
node_x = -v*w
assert S.expand(S.resultant(s**3-2*s*s+4*s-12,
                           S.together(node_x-x).as_numer_denom()[0],s)+1024*B) == 0
assert S.discriminant(S.diff(B,x),x) < 0
assert B.subs(x,-3) == 729

# Independent expansion of the signed imaginary chord-distance numerator.
base = -v*w
c = -3*S.sqrt(3)
AA = 2*w+(base-3+S.I*c)*s
BB = -2*s*v-(base-3+S.I*c)*v
AC = 2*v-(base-3+S.I*c)*s
BC = 2*s*w-(base-3+S.I*c)*w
zz = -s/2+S.I*b
imag_numerator = S.simplify(S.im(S.expand((AC*zz+BC-BB)*S.conjugate(AA))))
LL = 3*S.sqrt(3)*(s**6-4*s**3+16)/s**2
KK = -s*s*(s**8+24*s**4-16*s*s+576)/16
assert S.factor(imag_numerator-LL-b*KK) == 0

# The written proof uses a>=4^(1/3)>3/2 and 4<=z=a^3<=8.
a, z = S.symbols('a z', positive=True)
assert S.expand(18*z*z*(z+8)-(z*z+4*z+16)**2
                -(z**3*(10-z)+96*z*z-128*z-256)) == 0
assert 96*4**2-128*4-256 > 0
assert 192*4-128 > 0
assert S.Rational(3,2)**3 < 4

# Positive infinity part, obtained independently by binomial truncation.
h = S.symbols('h')
assert S.series((1+4*h**3)**S.Rational(3,2),h,0,7).removeO() == 1+6*h**3+6*h**6
assert S.series((1+4*h**3)**S.Rational(1,2),h,0,4).removeO() == 1+2*h**3

# Mutation controls: the cusp disappears when its t^2 coefficient changes.
q_wrong = q+t*t
assert S.degree(S.gcd(S.diff(p,t),S.diff(q_wrong,t)),t) == 0
assert S.diff(q_wrong,t).subs(t,-1) != 0
assert S.expand(S.diff(p,t)*S.diff(q_wrong,t,2)-S.diff(q_wrong,t)*S.diff(p,t,2)
                -48*(t+1)**2*H) != 0
print('PASS: exact collision, cusp, flex, infinity and chord identities; mutation rejected.')
print('Scope: algebra only. Based disk transport and the source consumer require the written proof.')
