"""Exact normalization-pair oracle for the quartic anchor, over QQ."""
import sympy as S
import json
from pathlib import Path
v,t=S.symbols('v t')
p=t**4-2*t**2
q=4*(t**7/S.Integer(7)-t**5/S.Integer(5)+t**17/S.Integer(17)-t**15/S.Integer(15))
assert S.expand(S.diff(q,t)-S.diff(p,t)*(t**3+t**13))==0
A=4*(v**3/S.Integer(7)-v**2/S.Integer(5)+v**8/S.Integer(17)-v**7/S.Integer(15))
L=S.Poly(A/v**2,v)
F=S.expand(v*A**2)
D=S.Poly(F-F.subs(v,2-v),v)
B,rem=S.div(D,S.Poly((v-1)**3,v)); assert rem.is_zero
assert B.degree()==14 and L.degree()==6
one=lambda a,b: S.gcd(S.Poly(a,v),S.Poly(b,v)).degree()==0
assert one(L,L.diff())
assert one(L,1+v**5)
assert one(B,B.diff())
assert one(L,L.as_expr().subs(v,2-v))
assert one(B,F)
assert all(L.eval(i)!=0 and B.eval(i)!=0 for i in [0,1,2])
assert A.subs(v,1)!=0 and A.subs(v,2)!=0
# Independent count: genus delta at infinity for coprime (4,17)
# is (4-1)(17-1)/2=24. Finite cusps have total delta 4.
assert L.degree()+B.degree()==24-4
# Real roots isolate the full real corridor node events; x=v(v-2).
Lints=S.polys.polytools.intervals(L,eps=S.Rational(1,10**8))
Bints=S.polys.polytools.intervals(B,eps=S.Rational(1,10**8))
out={'p':str(p),'q':str(q),'opposite_pair_polynomial':str(L.as_expr()),'complementary_square_polynomial':str(B.as_expr()),'opposite_pair_nodes':6,'complementary_square_nodes':14,'total_nodes':20,'cusps':['A2 at -1','A4 at 0','A2 at 1'],'exact_gcd_checks':'all passed','L_real_intervals':str(Lints),'B_real_intervals':str(Bints)}
Path(__file__).with_name('check.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if 'polynomial' not in k and 'interval' not in k and k not in ['p','q']},indent=2))
