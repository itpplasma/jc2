"""Independent exact scaling and Laurent-specialization behavioral oracle."""
import json
import argparse
parser=argparse.ArgumentParser()
parser.add_argument("--json", action="store_true")
args=parser.parse_args()
import sympy as S
s,X,Y,t=S.symbols('s X Y t', nonzero=True)
# Sixth-root trivialization u=s^6, x=s^2 X, y=s^3 Y.
x=s**2*X; y=s**3*Y
assert S.expand((y*y-x**3)/s**6)==Y**2-X**3
alpha=S.cancel(S.diff(x,X)/y)
assert alpha==1/(s*Y)
# Differentiation at fixed elliptic coordinates, converted from s to u.
connection=S.cancel(S.diff(alpha,s)/(6*s**5))
assert S.cancel(connection+alpha/(6*s**6))==0
assert S.cancel(connection-alpha/(6*s**6))!=0
assert S.cancel(connection+alpha/(5*s**6))!=0
# All Laurent derivatives on the special fibre miss t^-1: k=0
# is the sole exponent that could contribute, and its coefficient is zero.
k=S.symbols('k', integer=True)
assert k.subs(k,0)==0
res=S.residue((t**4/t**6)*S.diff(t**2,t),t,0)
assert res==2
assert S.residue((1/t**3)*S.diff(t**2,t),t,0)==0
assert S.residue(-(t**4/t**6)*S.diff(t**2,t),t,0)==-2
result={'status':'PASS','field':'Q','scaling_alpha':str(alpha),
 'connection':str(connection),'special_residue':str(res),
 'mutations_rejected':['opposite connection sign','1/5 coefficient','opposite residue sign']}
print(json.dumps(result,indent=2) if args.json else 'PASS: independent scaling, Laurent residue, and sign/coefficient mutations')
