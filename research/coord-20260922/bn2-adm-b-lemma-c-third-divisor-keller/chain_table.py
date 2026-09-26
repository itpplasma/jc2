# Chain table for the first-free carrier (control 1, m=2,c=1): every boundary divisor on the
# chain L_inf..D0..E..M. Two routes: (R1) monomial support minimum for toric D, chart ord_t for E,M;
# (R2) generic-arc substitution x=c1*T^p, y=c2*T^q (random rationals) and ord_T. Exact over QQ.
import sympy as sp, random
x,y,t,s,w,T=sp.symbols('x y t s w T')
B=x**3*y**2; W=x**2*y; G=x*(1-B); H=W**3*(B-1)**2; S=sp.expand(G+H)
P=sp.expand(S**2-y); Q=sp.expand(S**3+S-sp.Rational(3,2)*x*y)
J=sp.expand(sp.diff(P,x)*sp.diff(Q,y)-sp.diff(P,y)*sp.diff(Q,x))
K1=sp.expand(P**3-Q**2)
fns={'P':P,'Q':Q,'J':J,'P3-Q2':K1}
def vmono(g,p,q):
    return min(p*m[0]+q*m[1] for m in sp.Poly(g,x,y).monoms())
def ordT(expr):
    e=sp.expand(expr); 
    if e==0: return sp.oo
    n=sp.Poly(sp.expand(e*T**400),T); return min(m[0] for m in n.monoms())-400
random.seed(7)
tor={'Linf':(-1,-1),'D10':(-1,0),'D11':(-1,1),'D0':(-2,3),'D12(side)':(-1,2)}
for name,(p,q) in tor.items():
    c1=sp.Rational(random.randint(2,50),random.randint(2,50)); c2=sp.Rational(random.randint(2,50),random.randint(2,50))
    r1={k:vmono(g,p,q) for k,g in fns.items() if k!='P3-Q2'}
    r1['P3-Q2']=vmono(K1,p,q)
    r2={k:ordT(g.subs({x:c1*T**p,y:c2*T**q},simultaneous=True)) for k,g in fns.items()}
    a=p+q
    print(name,'a=',a,'R1',r1,'R2',r2,'agree',r1==r2,'A(F*v)=a+v(J)=',a+r1['J'])
# E and M: chart x=B/t^2,y=t^3/B, E: B=1+t*s0, M: s=t*w0; generic s0,w0; ord_t
for name,sub in [('E',{x:(1+t*sp.Rational(5,3))/t**2, y:t**3/(1+t*sp.Rational(5,3))}),
                 ('M',{x:(1+t*t*sp.Rational(7,4))/t**2, y:t**3/(1+t*t*sp.Rational(7,4))})]:
    vals={}
    for k,g in fns.items():
        e=sp.together(g.subs(sub,simultaneous=True)); num,den=sp.fraction(e)
        vals[k]=ordT(num.subs(t,T))-ordT(den.subs(t,T))
    a={'E':2,'M':3}[name]
    print(name,'a=',a,vals,'A(F*v)=a+v(J)=',a+vals['J'])
