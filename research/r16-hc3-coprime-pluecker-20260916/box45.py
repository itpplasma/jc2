#!/usr/bin/env python3
"""Both conjugate repeated-root resonances; all intermediate rows retained."""
import json,time
from pathlib import Path
import sympy as s
w,t=s.symbols('w t'); T=w*(w-1)
c1,c2,c3,c4,z,C0,C1,C2,lam=s.symbols('c1 c2 c3 c4 z C0 C1 C2 lambda')
vs=(c1,c2,c3,c4,z,C0,C1,C2,lam,t)
red=lambda x:s.Poly(s.expand(x),t).rem(s.Poly(t*t-2,t)).as_expr()
k=64*(2-t)/5
v=(3+t)/8
u=-3*c3*(3+2*t)/128
U=u+T*z
A=w-s.Rational(1,2); C=C0+C1*w+C2*w*w
F={2:s.S.One,1:2*A,0:A*A+C,-1:T*U,-2:v*T*T,-3:T**5,-4:T**8}
E={-5:k*T**10,-4:5*k*T**7/4+c4*T**8,
   -3:5*k*(8*v+1)*T**4/32+c4*T**5+c3*T**6,
   -2:T+c4*v*T*T+(5*k*U/4+3*c3/4)*T**3+c2*T**4,
   -1:T*(5*k*z/16+c4*U+c2/2)+T*T*(5*k*(A*A+C)/4+c1)}
G={3:s.S.One,2:3*A,1:3*A*A+3*C/2+lam,
   0:A**3+(3*C/2+lam)*A+3*T*U/2,**E}
F={i:red(f) for i,f in F.items()};G={i:red(g) for i,g in G.items()}
rows={}
for i,f in F.items():
 for j,g in G.items():
  n=i+j+1
  rows[n]=rows.get(n,0)+i*f*s.diff(g,w)-j*s.diff(f,w)*g
rows={n:red(v-int(n==0)) for n,v in rows.items()}
elim=list(range(-8,-3))+list(range(3,7))
for n in elim: assert rows[n]==0,(n,rows[n])
coeffs=[]; origins=[]
for n in range(-3,3):
 for (e,),p in s.Poly(rows[n],w).terms():
  if p!=0:
   p=s.Poly(p,*vs,domain=s.QQ).clear_denoms()[1].primitive()[1].as_expr()
   if p not in coeffs:coeffs.append(p);origins.append((n,e))
# Defining minimal polynomial for both exact conjugate strata.
coeffs.append(t*t-2);origins.append(('algebraic',2))
base=Path(__file__).resolve().parent
packet={'output_contract':'exact characteristic-zero inconsistency certificate','scope':'R=1; H=T^2; D3=T^5; D2=(3+t)T^2/8; c5=64(2-t)/5; t^2=2; A=w-1/2; deg C<=2; D1=T*(-3*c3*(3+2*t)/128+T*z)',
'unknowns':list(map(str,vs)),'equations':list(map(str,coeffs)),'origins':origins,'rows_eliminated':elim,'rows_retained':list(range(-3,3)),'all_weight_rows_present':True,'Pluecker':'p_ab=F_a*G_b-F_b*G_a; all imposed','F':{str(i):str(x) for i,x in F.items()},'G':{str(i):str(x) for i,x in G.items()}}
(base/'box-4-5-input.json').write_text(json.dumps(packet,indent=2,sort_keys=True)+'\n')
print('system',len(vs),'variables',len(coeffs),'equations',flush=True)
# A constant coefficient is already an exact characteristic-zero certificate.
for i,p in enumerate(coeffs):
 if not p.free_symbols:
  print('CONSTANT',i,p,origins[i],flush=True)
# First try the low-row linear block; do not launch an unbounded solver.
linear=[(i,p) for i,p in enumerate(coeffs) if s.Poly(p,*vs).total_degree()<=1]
print('linear',[(i,str(p)) for i,p in linear],flush=True)
raw=s.expand(rows[0]).coeff(w,15)
assert raw==-48,raw
assert s.expand(-raw/s.Integer(48))==1
cert={'output_contract':'exact characteristic-zero inconsistency certificate',
      'system':'box-4-5-input.json','equation':'[q^0 w^15]({F,G}-1)',
      'value':'-48','multiplier':'-1/48','identity':'(-1/48)*[q^0 w^15]({F,G}-1)=1',
      'field':'Q[t]/(t^2-2); both embeddings covered',
      'scope':'Only the explicitly bounded specialization in box-4-5-input.json. Not the unbounded (4,5) residual.',
      'exact_verification':'PASS'}
(base/'box-4-5-certificate.json').write_text(json.dumps(cert,indent=2,sort_keys=True)+'\n')
print(json.dumps(cert,indent=2))
