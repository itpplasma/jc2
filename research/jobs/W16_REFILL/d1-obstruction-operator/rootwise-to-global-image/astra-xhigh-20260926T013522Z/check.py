"""Exact behavioral oracles for the second-layer image theorem; not full arrays."""
import sympy as S

s, z = S.symbols('s z')

def zero(v):
    assert S.cancel(v) == 0

def polynomial(v):
    return S.denom(S.cancel(v)).has(s) is False

def deriv(expr, variables, derivatives):
    return sum(S.diff(expr, v)*dv for v, dv in zip(variables, derivatives))

# Extract the original J identity, using only J0, J1 and the exponent relation.
p, w, a, x, y, g, v, K, C = S.symbols('p w a x y g v K C', nonzero=True)
tau, dx, dy, force = S.symbols('tau dx dy force')
dv = ((w-1)*p*tau*a*v+w*dx*g-(p-1)*w*tau*x*g-force)/(p*a)
vars_ = [a, x, y, g, v, K]
ders_ = [p*tau*a, dx, dy, w*tau*g, dv, (w-2)*tau*K]
F = w*g*y/(p*a)+(w-1)*x*v/(p*a)-w*(w+p-2)*g*x*x/(2*p*p*a*a)+C*K
A, G = a+x*z+y*z*z, g+v*z+F*z*z
raw = deriv(A, vars_, ders_)*(w*G-z*S.diff(G,z))-(p*A-z*S.diff(A,z))*deriv(G, vars_, ders_)
zero(S.expand(raw).coeff(z,2)-(w+p-2)*force*x/(p*a))
print('PASS universal primitive: raw full-J coefficient extraction')

# The same expression commutes exactly with the marked infinity substitution.
u = S.symbols('u')
f = lambda a,x,y,g,v: w*g*y/(p*a)+(w-1)*x*v/(p*a)-w*(w+p-2)*g*x*x/(2*p*p*a*a)
transformed = f(a,x-p*u*u*a,y-(p-1)*u*u*x+p*(p-1)*u**4*a/2,g,v-w*u*u*g)
zero(transformed-(f(a,x,y,g,v)-(w-1)*u*u*v+w*(w-1)*u**4*g/2))
print('PASS primitive covariance under the actual marked chart')

def correction(t,X):
    h,k,p,w=[t[n] for n in ('h','k','p','w')]
    a,b,g,x,v=[t[n] for n in ('A0','B0','G0','A1','G1')]
    Y=S.cancel(S.Rational(k,h)*b*X/a+S.Rational(k*(k-h),2*h*h)*b*x*x/a**2)
    F=S.cancel(S.Rational(w,p)*g*X/a+S.Rational(w-1,p)*x*v/a-S.Rational(w*(w+p-2),2*p*p)*g*x*x/a**2)
    return Y,F

def cap(seq,n):
    # Direct literal H row, evaluated with u=1/s; no surrogate degree formula.
    i=len(seq)-1
    return S.cancel(sum((-1)**j*S.binomial(n-i+j,n-i)*s**(-(3*(n-i)+2*j))*seq[i-j] for j in range(i+1)))

def infinity_regular(v):
    num,den=S.fraction(S.cancel(v))
    return v==0 or S.degree(num,s)<=S.degree(den,s)

def verify(t,X,expect=True):
    Y,F=correction(t,X)
    p,q,w,h,k=[t[n] for n in ('p','q','w','h','k')]
    aa=[t['A0'],t['A1'],X]; bb=[t['B0'],t['B1'],Y]; gg=[t['G0'],t['G1'],F]
    A=sum(c*z**i for i,c in enumerate(aa)); B=sum(c*z**i for i,c in enumerate(bb)); G=sum(c*z**i for i,c in enumerate(gg))
    R=S.Poly(S.expand(B**h-A**k),z)
    J=S.Poly(S.expand(S.diff(A,s)*(w*G-z*S.diff(G,z))-(p*A-z*S.diff(A,z))*S.diff(G,s)-h*t['kappa']*z*B**(h-1)),z)
    for i in range(3):
        zero(R.nth(i)); zero(J.nth(i))
    passes=all(polynomial(c) for c in [X,Y,F]) and all(infinity_regular(cap(seq[:i+1],n)) for seq,n in [(aa,p),(bb,q),(gg,w)] for i in range(3))
    assert passes==expect
    return Y,F

# Finite cancellation is necessary: A2=0 modulo s^3 fails; A2=1/12 repairs it.
# Here r=s^9, so define G0 directly to avoid fractional-power branch syntax.
t=dict(d=3,h=2,k=3,p=6,q=9,w=5,A0=s**18,B0=s**27,G0=s**15,
       A1=6*s**16+s**9,B1=S.Rational(3,2)*s**9*(6*s**16+s**9),
       G1=s**10+2*s**12+5*s**13+S.Rational(5,6)*s**6,kappa=6,K=s**9)
Xinf=15*s**14+5*s**7
Ybad,Fbad=verify(t,Xinf,False)
zero(S.limit(s**3*Fbad,s,0)+S.Rational(5,72))
Y,F=verify(t,Xinf+S.Rational(1,12))
# Whole homogeneous fiber predicted by m=min(6,9,5)=5: U=s^3, deg T<=9.
for j in [0,9]:
    verify(t,Xinf+S.Rational(1,12)+s**(3+j))
_,bad_degree=verify(t,Xinf+S.Rational(1,12)+s**13,False)
print('PASS finite pole cancellation; nonzero-J R/J/H; homogeneous degree boundary')

# The reviewed two-cubic threshold, checked independently by raw J2 extraction.
R=(s-2)**3*(s-5)**3
t=dict(d=4,h=2,k=5,p=8,q=20,w=14,A0=R**4,B0=R**10,G0=R**7,kappa=-4,K=R**6)
t['A1']=8*(s-2)**2*(s-5)**2*s**18
t['B1']=S.Rational(5,2)*R**6*t['A1']
Z=-4*(s-S.Rational(7,2))/(9*(s-2)**2*(s-5)**2)
t['G1']=S.cancel(t['G0']*Z+S.Rational(7,4)*R**3*t['A1'])
X=S.div(7*s*s*t['A1']-28*t['A0'],s**4,s)[0]
verify(t,X)
print('PASS reviewed two-cubic survivor, including all three second-layer caps')

# Each equation separately has a finite-local correction; the same X cannot.
t=dict(d=3,h=3,k=2,p=9,q=6,w=5,A0=s**27,B0=s**18,G0=s**15,
       A1=9*s**25+s**14,B1=6*s**16+S.Rational(2,3)*s**5,
       G1=s**10+5*s**13+S.Rational(5,9)*s**2,kappa=6,K=s**9)
XB=S.cancel(t['A1']**2/(6*t['A0']))
XG=S.cancel(S.Rational(2,9)*t['A1']**2/t['A0']-S.Rational(4,5)*t['A1']/s**5)
YB,FB=verify(t,XB,False); YG,FG=verify(t,XG,False)
zero(YB); zero(FG)
for names,n in [(('A0','A1'),9),(('B0','B1'),6),(('G0','G1'),5)]:
    assert infinity_regular(cap([t[name] for name in names],n))
assert polynomial(XB) and polynomial(XG)
zero(S.expand(XB-XG).coeff(s,1)+S.Rational(1,18))
print('PASS same-root incompatibility: X=s/6 mod s^9 versus X=2s/9 mod s^9')

# Infinity is essential: finite denominators are units but Q's second cap fails.
t=dict(d=3,h=2,k=3,p=6,q=9,w=5,A0=S.Integer(1),B0=S.Integer(1),G0=S.Integer(1),
       A1=s**12,B1=S.Rational(3,2)*s**12,G1=-s+S.Rational(5,6)*s**12,kappa=3,K=S.Integer(1))
Y,F=verify(t,S.Integer(0),False)
assert S.degree(Y,s)==24
# P's second cap forces deg(A2)<=12; it cannot cancel the s^24 term in B2.
zero(S.Poly(Y,s).coeff_monomial(s**24)-S.Rational(3,8))
print('PASS finite-root-only falsifier: unavoidable infinity pole in Q2')
print('SCOPE: second layer only; no later power rows, termination, or endpoints solved')
