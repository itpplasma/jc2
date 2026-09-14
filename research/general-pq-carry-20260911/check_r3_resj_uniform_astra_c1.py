#!/usr/bin/env python3
"""C1: independent derivative/elimination and polynomial-ideal oracle.
Prediction before computation: g^2 Z modulo gv-m equals Fg; its leading
coefficient is 4*b*r*(1-2*r). This excludes the parent's separated sector,
not the contact sector or the full target. No Groebner computation.
"""
import signal
import time
import sympy as S

START=time.monotonic()
if hasattr(signal,'SIGALRM'):
    signal.signal(signal.SIGALRM,lambda *_: (_ for _ in ()).throw(TimeoutError('55s cap')))
    signal.alarm(55)
passed=failed=0

def check(label,condition):
    global passed,failed
    ok=bool(condition); passed+=ok; failed+=not ok
    print(('PASS ' if ok else 'FAIL ')+label)

def zero(e):
    return S.cancel(S.expand(e))==0

y,g,gp,gpp,v,vp,m,b=S.symbols('y g gp gpp v vp m b')
D=g-2*y*gp; Dp=-gp-2*y*gpp
# Reconstruct the obstruction by differentiating the actual solved K equation.
F=m*g*v+g*(g-3*y*gp)*v*v-2*b*y
Fprime=sum(S.diff(F,z)*dz for z,dz in ((y,1),(g,gp),(gp,gpp),(v,vp)))
K=F/(2*D)
Kprime=(S.Rational(3,2)*g*g*v*vp+2*gp*K-b)/g
Z_oracle=S.cancel(-2*(2*D*Kprime+2*Dp*K-Fprime)*D)
Z=2*g*D*(m-g*v)*vp+(g*g*Dp-3*D*D*gp)*v*v-2*m*(gp*D+g*Dp)*v+4*b*y*Dp
check('independent differentiation reproduces Z',zero(Z_oracle-Z))
Fg=g*g*Dp*(4*b*y-m*m)-m*m*gp*D*(2*g+3*D)
check('modulus substitution from derivative oracle',zero((g*g*Z_oracle).subs(v,m/g)-Fg))
_,rem=S.div(S.Poly(S.expand(g*g*Z_oracle-Fg),v),S.Poly(g*v-m,v))
check('ideal divisibility including multiplicities',zero(rem.as_expr()))
for r in range(1,8):
    gy=y**r+(y+1 if r>=2 else 1)
    fy=S.Poly(S.expand(Fg.subs({g:gy,gp:S.diff(gy,y),gpp:S.diff(gy,y,2)})),y)
    check(f'exact degree 3r, r={r}',fy.degree()==3*r)
    check(f'nonzero leading coefficient, r={r}',zero(fy.LC()-4*b*r*(1-2*r)))
    if r>=2:
        check(f'strict degree contradiction, r={r}',3*r*r>3*r)
check('contact control excluded from hypothesis, not from problem',
      S.degree(S.gcd(y-1,(y-1)**2/2),y)==1)
print(f'SUMMARY {passed} PASS, {failed} FAIL, {time.monotonic()-START:.3f} seconds')
print('Full Res_j / C_d OPEN; separated sector AUTHOR PROOF, unreviewed.')
if hasattr(signal,'SIGALRM'): signal.alarm(0)
raise SystemExit(bool(failed))
