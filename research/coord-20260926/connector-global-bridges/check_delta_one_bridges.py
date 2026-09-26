"""Exact algebra for the pending-review W16 bridge proofs, never a degree census."""
import json
import sympy as s
x,t,z,u,chi=s.symbols('x t z u chi')
alpha,B3,B2,B1,B0,tau,sigma,beta,gamma=s.symbols('alpha B3 B2 B1 B0 tau sigma beta gamma')

def zero(f):
    assert s.simplify(s.cancel(s.expand(f)))==0, s.factor(f)

b=B3*x**3+B2*x**2+B1*x+B0
A=alpha*x**3; c=-B3
U=A*t+b; Z=-s.diff(A,x)*t*t/2+(tau-s.diff(b,x))*t+c
F=s.expand(alpha*c*x**4+x*b*s.diff(b,x)-tau*x*b-s.Rational(3,2)*b*b)
zero(s.diff(U,x)+s.diff(Z,t)-tau)
det=s.diff(U,x)*s.diff(Z,t)-s.diff(U,t)*s.diff(Z,x)
zero(det.subs(t,-b/A)+s.diff(F,x)/x-4*F/x**2)
assert F.coeff(x,6)==s.Rational(3,2)*B3**2
assert s.expand(F.subs(B3,0)).coeff(x,4)==B2**2/2
f=s.expand(F.subs({B3:0,B2:0}))
zero(f-(-(B1*B1/2+tau*B1)*x*x-B0*(2*B1+tau)*x-s.Rational(3,2)*B0*B0))
zero(s.expand(f.subs(B1,-tau/2)).coeff(x,2)-3*tau*tau/8)
# Exact recurrence coefficients; the proof treats symbolic n universally.
n=s.symbols('n',integer=True,positive=True)
zero(1+2*(n-1)-s.Rational(3,2)*(n-1)-(n+1)/2)
for n0 in range(1,6):
    mon=x**(1+2*(n0-1))*t**(n0-1)
    nonlinear=alpha*x*x*t*(x*s.diff(mon,x)-s.Rational(3,2)*t*s.diff(mon,t))
    zero(nonlinear-alpha*s.Rational(n0+1,2)*x**(1+2*n0)*t**n0)
# Actual complete-array source formulas yield the local orders at simple roots.
src=s.symbols('s'); rows=[]
profiles=[('31',(src-2)**3*(src-5),5),('411',(src-2)**4*((src-2)**2-9),5),('51',(src-2)**5*(src-5),5)]
for name,S,root in profiles:
    for m,h,k in [(2,2,3),(3,2,5)]:
        L=h*k-h-k; d=2*m; r=3*S**m
        polynomials=[2*r**h,5*r**k,7*r**L*S]
        orders=[]; leading=[]
        for poly in polynomials:
            local=s.Poly(poly.subs(src,x+root).expand(),x)
            ord0=min(e[0] for e,cf in local.terms() if cf!=0)
            orders.append(ord0);leading.append(local.nth(ord0))
        assert orders==[m*h,m*k,m*L+1]
        zero(leading[1]**h/leading[0]**k-s.Rational(5)**h/s.Rational(2)**k)
        assert d*L+2==2*orders[2]
        rows.append({'profile':name,'m':m,'h':h,'k':k,'orders':orders})
# Formal all-q chart Euler identities, with no ansatz on A,B.
h,k=s.symbols('h k')
f=s.Function('A')(u,chi);g=s.Function('B')(u,chi)
W1=h*f*s.diff(g,chi)-k*g*s.diff(f,chi)
W2=k*g*s.diff(f,u)-h*f*s.diff(g,u)
J=s.diff(f,u)*s.diff(g,chi)-s.diff(f,chi)*s.diff(g,u)
zero(W1*s.diff(f,u)+W2*s.diff(f,chi)-h*J*f)
zero(W1*s.diff(g,u)+W2*s.diff(g,chi)-k*J*g)
zero(s.diff(W1,u)+s.diff(W2,chi)-(h+k)*J)
# q/e symbolic exponents: actual coordinate-map Jacobian.
q,e=s.symbols('q e',integer=True,positive=True)
bet=s.Function('beta')(1/u)
xx=u**(-q); yy=u**(q+e)*(chi-bet)
zero(s.diff(xx,u)*s.diff(yy,chi)+q*u**(e-1))
# All-weight two-cubic necessary field, normalized separated roots +/-1.
A=alpha*(x*x-1)**3
b=alpha*x**4+B3*x**3+B2*x*x+B1*x+B0;c=-alpha*x-B3
U=A*t+b;Z=-s.diff(A,x)*t*t/2+(tau-s.diff(b,x))*t+c
F=s.expand(alpha*(x*x-1)**4*c+(x*x-1)*(b*s.diff(b,x)-tau*b)-3*x*b*b)
E=A*A*c+A*b*s.diff(b,x)-tau*A*b-s.diff(A,x)*b*b/2
zero(E-alpha*(x*x-1)**2*F)
det=s.diff(U,x)*s.diff(Z,t)-s.diff(U,t)*s.diff(Z,x)
zero(det.subs(t,-b/A)+s.diff(F,x)/(x*x-1)-8*x*F/(x*x-1)**2)
zero(F.subs(x,1)+3*b.subs(x,1)**2)
zero(F.subs(x,-1)-3*b.subs(x,-1)**2)
assert s.degree(F,x)<=6
coeffs={str(i):str(s.factor(F.coeff(x,i))) for i in range(6,-1,-1)}
print(json.dumps({'status':'PASS','scope':'exact identities and leading-order calibrations only',
                  'simple_root_calibrations':rows,'cubic_recurrence':'n*(2*beta+gamma)*c_n+alpha*(n+1)/2*c_(n-1)=0',
                  'two_cubic_coefficients':coeffs},indent=2))
