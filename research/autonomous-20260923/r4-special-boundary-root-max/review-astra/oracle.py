import hashlib,json
from pathlib import Path
import sympy as S
here=Path(__file__).resolve().parent
root=here.parent
receipt=json.loads((root/'freeze.json').read_text())
for item in receipt['files']+receipt['sources']:
    assert hashlib.sha256(Path(item['path']).read_bytes()).hexdigest()==item['sha256'],item['path']
assert hashlib.sha256((root/'candidate.patch').read_bytes()).hexdigest()==receipt['patch']['sha256']
z,s,a,b,c,U,V=S.symbols('z s a b c U V')
p=s**4+z*s
q=s**6+a*z*s**3+b*z**2
J=S.expand(S.diff(p,z)*S.diff(q,s)-S.diff(p,s)*S.diff(q,z))
conditions=[v for (zs,ss),v in S.Poly(J,z,s).terms() if ss>0]
assert S.solve(conditions,[a,b])=={a:S.Rational(3,2),b:S.Rational(3,8)}
q=q.subs({a:S.Rational(3,2),b:S.Rational(3,8)})
# Resultant is independent elimination, not the author's recovery substitution.
res=S.factor(S.resultant(p-U,8*(q-V),z))
assert res==-(s**8-6*U*s**4+8*V*s**2-3*U**2)
# Divisibility forced by the differential, tested with a general quadratic.
r=s**2+b*s+c
rem=S.rem(r**2,S.diff(r,s),s)
assert S.factor(rem)==(b**2-4*c)**2/16
assert rem.subs({b:-1,c:0})!=0 # split roots fail
assert rem.subs({b:-2,c:1})==0 # repeated root survives
# A coefficient mutation changes J even though exceptional restrictions agree.
mut=q+z**2
jm=S.expand(S.diff(p,z)*S.diff(mut,s)-S.diff(p,s)*S.diff(mut,z))
assert jm.subs(z,0)==0 and S.diff(jm,z).subs(z,0)==-8*s**3
# Holomorphic crossing model, vertical image, computed after ordinary blowup.
t,h=S.symbols('t h')
f=z**4; g=s/z
j=S.factor(S.diff(f,z)*S.diff(g,s)-S.diff(f,s)*S.diff(g,z))
assert j==4*z**2
assert S.cancel(g.subs({z:t,s:t*h}))==h
# A polar component remains decisive at its crossing with a positive divisor.
# Pullback of z^2 s^-4 dz ds along s=z*h has order -1 on new exceptional.
assert S.cancel((z**2*s**-4).subs({z:t,s:t*h})*t)==1/(t*h**4)
print('PASS: frozen hashes; coefficient reconstruction; independent resultant; quadratic obstruction; coefficient mutation; vertical and polar crossing controls')
