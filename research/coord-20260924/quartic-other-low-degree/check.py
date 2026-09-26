"""Exact QQ collision certificates; independent projective genus oracle."""
import json
import sympy as S
t,u,v,y=S.symbols('t u v y')
p=t**4-2*t**2
hs=[S.Integer(1),u]
for k in range(2,18): hs.append(S.expand(u*hs[-1]-v*hs[-2]))

def anchor(s):
    H=t**3/S.Integer(3)-t
    if s>7:
        H+=(t**(s-4)/S.Integer(s-4)-t**(s-6)/S.Integer(s-6))/10
    return S.integrate(S.diff(p,t)*H,t),H

def certificate(q,H,s):
    F=S.expand(sum(co*hs[k-1] for (k,),co in S.Poly(q,t).terms()))
    F=S.factor(F.subs(v,(u*u-2)/2))
    R=S.cancel(F/(u*u-4)**2)
    if not R.is_polynomial(u): return {'exact_A4_diagonal_factor':False},{}
    Ay=sum(co*y**(k//2) for (k,),co in S.Poly(S.cancel(q/t**3),t).terms())
    conditions={
      'degree':S.degree(q,t)==s,
      'derivative_identity':S.expand(S.diff(q,t)-S.diff(p,t)*H)==0,
      'outer_A4':all(S.diff(H,t).subs(t,c)==0 and
        (S.diff(p,t,2)*S.diff(H,t,3)-S.diff(p,t,3)*S.diff(H,t,2)).subs(t,c)!=0
        for c in (-1,1)),
      'middle_A2':S.diff(H,t).subs(t,0)!=0,
      'distinct_cusp_images':q.subs(t,1)!=0,
      'complement_squarefree':S.degree(S.gcd(R,S.diff(R,u)),u)==0,
      'complement_away_diagonal_and_opposite':all(R.subs(u,c)!=0 for c in (-2,0,2)),
      'opposite_squarefree':S.degree(S.gcd(Ay,S.diff(Ay,y)),y)==0,
      'opposite_away_cusps':all(Ay.subs(y,c)!=0 for c in (0,1,2)),
      'no_triple':S.degree(S.gcd(Ay,Ay.subs(y,2-y)),y)==0,
    }
    nodes=int(S.degree(R,u)+S.degree(Ay,y))
    # Independent geometric oracle: projective genus minus infinity/cusp deltas.
    residual=(s-1)*(s-2)//2-(s-5)*(s-1)//2-5
    conditions['genus_oracle']=nodes==residual
    return conditions,{'s':s,'q':str(q),'H':str(H),'complement':str(F),
                       'opposite':str(Ay),'nodes':nodes,'genus_residual':residual}

rows=[]
for s in (7,9,11,13,15,17):
    q,H=anchor(s)
    conditions,row=certificate(q,H,s)
    assert all(conditions.values()),(s,conditions)
    row['checks']=conditions
    rows.append(row)
# Negative/mutation controls: remove one of the two outer cusp constraints.
q,H=anchor(7)
badH=H+t
badq=S.integrate(S.diff(p,t)*badH,t)
conditions,_=certificate(badq,badH,7)
assert not all(conditions.values())
print(json.dumps({'anchors':rows,'mutated_outer_cusp_rejected':True},indent=2,default=bool))
