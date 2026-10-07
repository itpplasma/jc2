"""Exact failure of pole removal for an abstract negative-sum cofactor row."""
from pathlib import Path
import json
import sympy as s
X,Y,Z=s.symbols('X Y Z')
zxy=X**2*Y; h=X*(zxy-1); R=(1-Z/2)/(Z-1)
T=X*Y*R.subs(Z,zxy)
H=s.diff(h,Y)*s.diff(T,X)-s.diff(h,X)*s.diff(T,Y)
assert s.cancel(H-h)==0
assert s.residue(R,Z,1)==s.Rational(1,2)
assert s.cancel(-R-Z*R/(Z-1)-Z*s.diff(R,Z)-1)==0
assert s.denom(s.cancel(T))==2*(X**2*Y-1)
report={'status':'PASS','checks':4,'sympy':s.__version__,'scope':'Abstract rational cofactor row with an uncanceled pole when L0=-1,D=1. No actual Keller or missing-prime adapter is asserted.'}
Path(__file__).with_name('negative-sum-checks.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
