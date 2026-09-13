"""Independent exact controls; none is an original residual Keller pair."""

from math import gcd
import sympy as s

t, w, eta, x, y = s.symbols("t w eta x y")
G = 1 + w**2 + t*w**3
Tinverse = eta*(1+w**2)/(1-eta*w**3)
assert s.cancel(Tinverse/G.subs(t,Tinverse)-eta) == 0
assert s.cancel(Tinverse.subs(eta,t/G)-t) == 0

# Coefficient-ring contact controls, not polynomial-pair examples.
# E=t^(q-r)*w^J makes the predicted exponent sharp for each row.
count = 0
for p,q,beta in ((2,3,3),(3,5,4),(4,7,5)):
    J = beta*(p+q)-1
    for r in range(1-p,q+1):
        err = s.cancel(Tinverse**(-r)*w**(J-beta*q))
        leading_eta = s.cancel(eta**r*err).subs(eta,0)
        coefficient_b = s.cancel(leading_eta*w**(beta*r))
        predicted = w**(beta*(p+r)-1)*(1+w**2)**(-r)
        assert s.cancel(coefficient_b-predicted)==0
        assert s.limit(predicted/w**(beta*(p+r)-1),w,0)==1
        count += 1
print("PASS exact inverse and",count,"sharp common-corner coefficient contacts")

# Noninteger horizontal slope: the un-depressed translated monomial survives.
for m,n,rho in ((2,3,0),(3,5,2),(4,6,-1)):
    A=(y-rho)**n
    H=s.Rational(m,m-n)*(y-rho)
    assert s.cancel(s.diff(H,y)-s.diff(A,y)*H/(m*A)-1)==0
    P=A*x**m
    Q=H/(m*A*x**(m-1))
    assert s.cancel(s.diff(P,x)*s.diff(Q,y)-s.diff(P,y)*s.diff(Q,x)-1)==0
print("PASS noninteger-slope rational mates and the essential depression translation")

# The family identity is checked symbolically before integer instances.
pp=s.Symbol("pp",positive=True,integer=True)
Hsymbol=pp*y*(y**2-1)/2
logderivative=(pp+2)/(pp*y)+2*(pp-1)*y/(pp*(y**2-1))
assert s.cancel(s.diff(Hsymbol,y)-logderivative*Hsymbol-1)==0

for p in (2,4,6,10):
    A=y**(p+2)*(y**2-1)**(p-1)
    H=s.Rational(p,2)*y*(y**2-1)
    P=A*x**p
    Q=H/(p*A*x**(p-1))
    assert s.cancel(s.diff(P,x)*s.diff(Q,y)-s.diff(P,y)*s.diff(Q,x)-1)==0
    assert gcd(p,p-1)==1
    assert gcd(p,p+2)==2
    contribution=2*(p-1)+(p-2)
    assert -2*p+contribution==p-4
    assert (p-2)//2==p//2-1
    apoly=y**3-(1-s.Rational(1,p))*y
    assert s.discriminant(apoly,y)!=0
    # b_(1-p)=H/(p*a)=1/2*(1-w^2)^(1/p).
    b=s.series((1-w**2)**s.Rational(1,p)/2,w,0,5).removeO()
    assert b.subs(w,0)==s.Rational(1,2)
    assert b.coeff(w,2)==-s.Rational(1,2*p)
    for scale in (2,3):
        m=scale*p
        degree=m//gcd(m,gcd(scale*(p+2),scale*(p-1)))
        assert degree==p<m
        assert s.cancel(s.diff(H,y)-s.diff(A**scale,y)*H/(m*A**scale)-1)==0
print("PASS symbolic reciprocal differential, genus ramification and proper-Kummer-degree controls")

# h=1 does not force tau=0: the depressed monomial permits every constant.
tau=s.Symbol("tau")
for beta in (2,3,5):
    a=y**beta
    H=tau*a-y/s.Integer(beta-1)
    assert s.cancel(s.diff(H,y)-s.diff(a,y)*H/a-1)==0
print("PASS h=1 monomial and arbitrary infinity-constant stratum")
