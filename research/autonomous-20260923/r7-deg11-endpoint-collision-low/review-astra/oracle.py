from pathlib import Path
import hashlib,json,sympy as S
root=Path(__file__).resolve().parents[4]
pkt=Path(__file__).resolve().parent.parent
f=json.loads((pkt/'freeze.json').read_text())
for path,h in {**f['files'],**f['dependencies']}.items():
 assert hashlib.sha256((root/path).read_bytes()).hexdigest()==h,path
assert hashlib.sha256((pkt/'candidate.patch').read_bytes()).hexdigest()==f['patch_sha256']
t,a,Y=S.symbols('t a Y'); p=t**3+t**2
Q=486*t**10+360*t**9-1701*t**8-2556*t**7-980*t**6
R=10206*t**11+89397*t**8+129492*t**7-100408*t**5-50204*t**4
rows=[]
for x0,expected in [(0,97),(S.Rational(4,27),57)]:
 g=p-x0; radical=S.Poly(g,t).sqf_part().as_expr()
 rem=S.rem(R+a*Q,radical,t)
 sol=S.solve(S.Poly(rem,t).coeff_monomial(t),a)
 assert sol==[expected]
 q=R+expected*Q; ordinate=S.rem(q,radical,t)
 assert not ordinate.has(t)
 cols=[]
 for k in range(3):
  v=S.Poly(S.rem(q*t**k,g,t),t)
  cols.append(S.Matrix([v.coeff_monomial(t**i) for i in range(3)]))
 M=S.Matrix.hstack(*cols)
 assert S.expand(M.charpoly(Y).as_expr()-(Y-ordinate)**3)==0
 roots=S.roots(g,t)
 vals={S.expand((q+t).subs(t,r)) for r in roots}
 assert len(vals)==2
 h=S.cancel(S.diff(q,t)/S.diff(p,t)); assert S.denom(h)==1
 slopes=[h.subs(t,r) for r in roots]
 assert len(set(slopes))==2
 rows.append({'a':expected,'x':str(x0),'ordinate':str(ordinate),'roots':{str(r):m for r,m in roots.items()},'mutation_ordinates':list(map(str,vals)),'slopes':list(map(str,slopes))})
print(json.dumps({'status':'PASS','hashes':'all matched','oracle':'radical remainder + finite-algebra characteristic polynomial','rows':rows},indent=2))
