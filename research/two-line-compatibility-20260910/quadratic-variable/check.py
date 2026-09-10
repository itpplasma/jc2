from pathlib import Path
from sage.all import *
import json,hashlib
R=PolynomialRing(QQ,'t,u,C'); t,u,C=R.gens()
checks=0
for j in range(21):
 p=sum(binomial(QQ(j)+QQ(1)/2,l)*u**l*t**(2*j+1-2*l) for l in range(j+1))
 assert p.derivative(t)-2*t*p.derivative(u)==binomial(QQ(j)+QQ(1)/2,j)*u**j; checks+=1
 q=p(t,C-t*t,C)
 coeff=q.monomial_coefficient(t**(2*j+1))
 assert coeff==(-1)**j*binomial(QQ(j)-QQ(1)/2,j); checks+=1
 assert coeff!=0; checks+=1
# Original coordinate Jacobian checks with rational completed-square shift.
X=PolynomialRing(QQ,'x'); x=X.gen(); K=X.fraction_field()
Y=PolynomialRing(K,'y'); y=Y.gen(); h=x*x+1; k=1/x; u0=x**3-k*k; T=h*y+k
P=T*T+u0
for r in [1,2,3,4]:
 Q=sum(binomial(QQ(r)+QQ(1)/2,l)*u0**l*T**(2*r+1-2*l) for l in range(r+1))
 dx=lambda f:Y([c.derivative(x) for c in f.list()])
 J=dx(P)*Q.derivative()-P.derivative()*dx(Q)
 assert J==h*K(u0).derivative(x)*binomial(QQ(r)+QQ(1)/2,r)*u0**r; checks+=1
out={'status':'PASS','checks':checks,'scope':'bounded exact identities supporting general proof, not a substitute for proof','checker_sha256':hashlib.sha256(open(__file__,'rb').read()).hexdigest()}
print(json.dumps(out))
