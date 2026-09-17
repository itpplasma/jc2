#!/usr/bin/env python3
"""Independent comparison of the specialized coefficients with the general recurrence."""
import contextlib
import io
import json
from pathlib import Path
import sympy as s
import algebra as a
with contextlib.redirect_stdout(io.StringIO()):
    import box45 as b
E=a.negative_part({-4:a.H**4,-3:a.D3,-2:a.D2,-1:a.D1,0:a.A**2+a.C,1:2*a.R*a.A,2:a.R**2},4,5,
                 dict(enumerate([None,a.c1,a.c2,a.c3,a.c4,a.c5])))
sub={a.H:b.T**2,a.D3:b.T**5,a.D2:b.v*b.T**2,a.D1:b.T*b.U,
     a.R:s.S.One,a.A:b.A,a.C:b.C,a.c5:b.k}
checks=[]
for j in range(1,6):
    difference=s.cancel(E[-j].subs(sub)-b.E[-j])
    numerator,denominator=s.fraction(difference)
    assert b.red(numerator)==0,(j,numerator,denominator)
    checks.append(f'E{j}:exact-recurrence')
    for name,poly in [('F',b.F.get(-j,s.S.Zero)),('G',b.G[-j])]:
        quotient=s.cancel(poly/b.T**((j+1)//2))
        assert s.denom(quotient).is_number,(name,j,quotient)
        assert s.Poly(quotient,b.w).is_univariate
        checks.append(f'{name}:-{j}:regularity')
# Direct degree certificate, independent of expanded full bracket extraction.
contributors={}
for i,f in b.F.items():
    j=-1-i
    if j in b.G:
        term=b.red(i*f*s.diff(b.G[j],b.w)-j*s.diff(f,b.w)*b.G[j])
        contributors[str((i,j))]=str(s.expand(term).coeff(b.w,15))
assert contributors['(-4, 3)']=='-48',contributors
assert all(v=='0' for k,v in contributors.items() if k!='(-4, 3)'),contributors
checks.append('unique-q0w15-contributor')
result={'status':'PASS','checks':checks,'q0w15-contributions':contributors,
        'arithmetic':'Q[t]/(t^2-2); both embeddings retained',
        'scope':'Specialized box only; not an unrestricted (4,5) certificate'}
(Path(__file__).resolve().parent/'specialization-checks.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
print(json.dumps(result,indent=2))
