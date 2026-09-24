import sympy as S
import json
u,v,t,y=S.symbols('u v t y')
h=[S.Integer(1),u]
for k in range(2,16): h.append(S.expand(u*h[-1]-v*h[-2]))
rows=[]
for s in (7,9,11,13,15):
 q0=4*t**7/S.Integer(7)-4*t**5/S.Integer(5)
 qs=4*t**s/S.Integer(s)-4*t**(s-2)/S.Integer(s-2)
 q=q0 if s==7 else q0+qs
 F=S.expand(sum(co*h[k-1] for (k,),co in S.Poly(q,t).terms()))
 F=S.factor(F.subs(v,(u*u-2)/2))
 R=S.cancel(F/(u*u-4))
 A=S.Poly(q/t**5,t)
 Ay=sum(co*y**(k//2) for (k,),co in A.terms())
 conditions={
 'complement_squarefree':S.degree(S.gcd(R,S.diff(R,u)),u)==0,
 'no_complement_diagonal':all(S.simplify(R.subs(u,z))!=0 for z in (-2,2)),
 'no_complement_u0':R.subs(u,0)!=0,
 'opposite_simple':S.degree(S.gcd(Ay,S.diff(Ay,y)),y)==0,
 'opposite_away_cusps':all(Ay.subs(y,z)!=0 for z in (0,1,2)),
 'no_triple':S.degree(S.gcd(Ay,Ay.subs(y,2-y)),y)==0,
 'cusp_A2':S.diff(S.cancel(S.diff(q,t)/(4*t*(t*t-1))),t).subs(t,1)!=0,
 'cusp_A4':S.expand(q).coeff(t,5)!=0,
 }
 assert all(conditions.values()),(s,conditions)
 node_count=int(S.degree(R,u)+S.degree(Ay,y))
 assert node_count==3*(s-1)//2-4, 'independent genus/delta oracle'
 rows.append({'s':s,'q':str(q),'complement_factor':str(F),'opposite_factor':str(Ay),'nodes':node_count,'checks':conditions})
print(json.dumps(rows,indent=2,default=bool))
