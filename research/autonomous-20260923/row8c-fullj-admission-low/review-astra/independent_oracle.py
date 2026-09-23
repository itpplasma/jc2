import sympy as S
import json
from pathlib import Path
t,u,s,w,B=S.symbols('t u s w B', nonzero=True)
n,m=S.symbols('n m', integer=True, positive=True)
def jac(f,g,x,y): return S.simplify(S.diff(f,x)*S.diff(g,y)-S.diff(f,y)*S.diff(g,x))
assert jac(B/t**m,t**(m+1)/B,t,B)==-1/B
P=u/t**n; Q=t**(n+1)/(n+1)
assert jac(P,Q,t,u)==-1
assert S.simplify(P.subs(u,t**n*w))==w
assert jac(w,Q,t,w)==-t**n
# Satellite divisor: the third blowup over the origin, at the intersection
# of the first and second exceptionals, has primitive contacts (2,3).
assert jac(s**2*w,s**3*w,s,w)==-s**4*w
# First exceptional: two different negative-t coefficients cannot cancel
# identically in its free residue variable; mutation by one bad layer fails.
good=(u**3/t**3+2*u/t+7).subs(u,t*w)
bad=(u**3/t**3+2/t+7).subs(u,t*w)
assert S.simplify(good-(w**3+2*w+7))==0
assert S.limit(t*bad,t,0)==2
r={'status':'PASS','checks':['symbolic toric volume for m>=1','symbolic local unit Jacobian for n>=1','index n+1 pullback order n','satellite contact (2,3) has form order 4','first-exceptional regular and mutated polar controls'],'scope':'Exact calibration identities, not a finite-search proof of geometric statements.'}
Path(__file__).with_name('oracle-results.json').write_text(json.dumps(r,indent=2)+'\n')
print(json.dumps(r))
