import sympy as S
import hashlib,json,pathlib
root=pathlib.Path('research/autonomous-20260923/astra-r7-trigonal-marked')
f=json.loads((root/'freeze.json').read_text())
for p,h in {**f['files'],**f['inputs']}.items(): assert hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()==h,p
assert hashlib.sha256((root/'candidate.patch').read_bytes()).hexdigest()==f['candidate_patch_sha256']
t,u=S.symbols('t u'); c=S.symbols('c0:11')
p=t**3+t**2; Q=486*t**10+360*t**9-1701*t**8-2556*t**7-980*t**6
q=sum(c[i]*t**i for i in range(11))
d=S.div(S.expand(q-q.subs(t,u-t)),2*t-u,t)[0]
d=S.rem(d,t*t-u*t+u*u+u,t)
assert not d.has(t)
rem=S.rem(d,u**3*(3*u+4)**3,u)
M,_=S.linear_eq_to_matrix(S.Poly(rem,u).all_coeffs(),c)
assert M.rank()==6
basis=[S.Poly(v,t) for v in [1,p,p**2,p**3,Q]]
for v in basis: assert M*S.Matrix([v.nth(i) for i in range(11)])==S.zeros(6,1)
assert S.Matrix.hstack(*[S.Matrix([v.nth(i) for i in range(11)]) for v in basis]).rank()==5
print('PASS frozen hashes; independent collision-diagonal oracle: rank 6, kernel basis 1,p,p^2,p^3,Q')
