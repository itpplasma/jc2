from pathlib import Path
from sage.all import *
import json,hashlib
R=PolynomialRing(QQ,'t,u,v,up,vp,a,beta,gamma,delta,k,C'); t,u,v,up,vp,a,beta,gamma,delta,k,C=R.gens()
P=t**3+u*t+v
Q=t**4+a*t**3+(QQ(4)/3*u+beta)*t**2+(a*u+QQ(4)/3*v+gamma)*t+QQ(2)/9*u*u+QQ(2)/3*beta*u+a*v+delta
Dx=lambda f:f.derivative(u)*up+f.derivative(v)*vp
J=Dx(P)*Q.derivative(t)-P.derivative(t)*Dx(Q)
expected=t*(QQ(4)/3*(v*up+u*vp)+gamma*up+2*beta*vp)+(QQ(4)/3*v+gamma)*vp-(QQ(4)/9*u*u+QQ(2)/3*beta*u)*up
assert J==expected
expr=Q.subs({t:k,v:C-k**3-u*k})-a*C-delta
assert expr==-k**4/3+QQ(2)/9*u*u+(QQ(4)/3*C+gamma)*k+beta*k*k+QQ(2)/3*beta*u
f1=v+u*k+k**3; f2=2*u*u-3*k**4; f3=u*v
assert 3*k**7==2*k**3*f2-(2*u-3*k*k)*(2*u*f1-2*f3-k*f2)
J0=expected.subs({t:0})
assert J0.subs({u:-QQ(3)/2*beta,up:0})==QQ(4)/3*(v+QQ(3)/4*gamma)*vp
assert J0.subs({v:-QQ(3)/4*gamma,vp:0})==-QQ(4)/9*u*(u+QQ(3)/2*beta)*up
out={'status':'PASS','checks':5,'scope':'universal symbolic coefficient identity, descent identity, weighted ideal certificate, both degenerate final cases','proof_sha256':hashlib.sha256((Path(__file__).resolve().parent/'proof.md').read_bytes()).hexdigest(),'checker_sha256':hashlib.sha256(open(__file__,'rb').read()).hexdigest()}
print(json.dumps(out))
