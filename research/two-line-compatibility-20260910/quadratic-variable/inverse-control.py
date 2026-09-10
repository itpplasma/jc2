from pathlib import Path
from sage.all import *
import hashlib,json
R=PolynomialRing(QQ,'x,y'); x,y=R.gens()
h=QQ(2); kap=QQ(3); u1=QQ(5); u0=QQ(7); a=QQ(11)
k=lambda z:z*z+z
T=h*y+k(x); P=kap*(T*T+u1*x+u0); Q=T+a+P*P
r=y-x*x
X=(x/kap-(r-a)**2-u0)/u1
Y=(r-a-k(X))/h
assert X(P,Q)==x
assert Y(P,Q)==y
assert P(X,Y)==x
assert Q(X,Y)==y
assert P.derivative(x)*Q.derivative(y)-P.derivative(y)*Q.derivative(x)==kap*h*u1
out={'status':'PASS','checks':5,'scope':'explicit normal-form inverse with nontrivial constant scaling and target shear','proof_sha256':hashlib.sha256((Path(__file__).resolve().parent/'proof.md').read_bytes()).hexdigest(),'checker_sha256':hashlib.sha256(open(__file__,'rb').read()).hexdigest()}
print(json.dumps(out))
