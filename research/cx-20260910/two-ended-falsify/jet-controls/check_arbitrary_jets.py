"""Check telescoping independently and directly differentiate two controls."""
import json
import sympy as s
x,y,h=s.symbols('x y h')
rows=[]
for K in (1,2):
    alpha,beta,p,q=K+1,K+2,6,6*K+3
    C=s.binomial(s.Rational(q,p),K)
    F=sum(s.binomial(s.Rational(q,p),r)*x**r*h**(q-p*r) for r in range(K+1))
    assert s.expand(s.diff(F,h)-p*h**(p-1)*s.diff(F,x)-3*C*x**K*h**2)==0
    H=y+x**alpha*(y**beta+y**(beta-2))
    P=H**p+x
    Q=y+F.subs(h,H)
    direct=s.diff(P,x)*s.diff(Q,y)-s.diff(P,y)*s.diff(Q,x)
    claimed=1+p*H**(p-1)*s.diff(H,x)+3*C*x**K*H**2*s.diff(H,y)
    for xx,yy in ((0,0),(1,1),(-1,2),(s.Rational(1,2),-1)):
        assert direct.subs({x:xx,y:yy})==claimed.subs({x:xx,y:yy})
    assert P.subs(y,0)==x and Q.subs(y,0)==0
    # Independent formal jet check directly on differentiated components.
    jet=s.series(direct,x,0,K+1).removeO().expand()
    assert all(jet.coeff(x,j)==(1 if j==0 else 0) for j in range(K))
    assert jet.coeff(x,K).coeff(y,2)==3*C
    rows.append(dict(K=K,alpha=alpha,beta=beta,p=p,q=q,
                     first_nonzero_J_minus_one_coefficient=str(3*C),
                     checked_x_adic_order=K))
print(json.dumps(rows,indent=2))
