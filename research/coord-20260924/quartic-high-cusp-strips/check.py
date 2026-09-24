"""Small falsifier checks only. The all-a,k proof is in proof.md."""
import json
import sympy as S
t,u,v,y=S.symbols('t u v y')
p=t**4-2*t**2
def check(a,k,e):
    m=2*a+1
    q=4*(t**(m+2)/S.Integer(m+2)-t**m/S.Integer(m))
    q+=4*e*(t**(m+2*k+2)/S.Integer(m+2*k+2)-t**(m+2*k)/S.Integer(m+2*k))
    H=t**(m-2)+e*t**(m+2*k-2)
    s=m+2*k+2
    h=[S.Integer(1),u]
    for j in range(2,s):h.append(S.expand(u*h[-1]-v*h[-2]))
    F=S.expand(sum(co*h[j-1] for (j,),co in S.Poly(q,t).terms()))
    F=S.factor(F.subs(v,(u*u-2)/2))
    R=S.cancel(F/(u*u-4))
    A=sum(co*y**(j//2) for (j,),co in S.Poly(S.cancel(q/t**m),t).terms())
    tests={
      'derivative':S.expand(S.diff(q,t)-S.diff(p,t)*H)==0,
      'outer_A2':S.diff(H,t).subs(t,1)!=0,
      'distinct_outer_images':q.subs(t,1)!=0,
      'middle_isolated':A.subs(y,2)!=0,
      'opposite_simple':S.degree(S.gcd(A,S.diff(A,y)),y)==0,
      'no_triples':S.degree(S.gcd(A,A.subs(y,2-y)),y)==0,
      'complement_simple':R.is_polynomial(u) and S.degree(S.gcd(R,S.diff(R,u)),u)==0,
      'complement_away_diagonal':all(R.subs(u,c)!=0 for c in (-2,0,2)),
    }
    nodes=int(S.degree(A,y)+S.degree(R,u))
    residual=(s-1)*(s-2)//2-(s-5)*(s-1)//2-(a+2)
    tests['independent_genus_oracle']=nodes==residual
    return {'a':a,'k':k,'s':s,'epsilon':str(e),'nodes':nodes,'checks':tests}
rows=[check(a,k,S.Rational(1,100)) for a in (3,4) for k in (1,2,3,4)]
assert all(all(row['checks'].values()) for row in rows)
mut=check(3,1,-S.Rational(5,7))
assert not mut['checks']['outer_A2']
print(json.dumps({'scope':'small exact controls, not the universal proof','rows':rows,
                  'mutated_outer_cusp_rejected':True},indent=2,default=bool))
