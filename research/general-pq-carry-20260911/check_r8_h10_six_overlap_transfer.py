#!/usr/bin/env python3
import sympy as S, time, signal
START=time.monotonic(); C=0
if hasattr(signal,'SIGALRM'):
    def stop(*_): raise TimeoutError('55s')
    signal.signal(signal.SIGALRM,stop); signal.alarm(55)
def ck(v,msg):
    global C
    if not bool(v): raise AssertionError(msg)
    C+=1
x,d,e=S.symbols('x d e')
for m,n in ((2,7),(3,7)):
    s=m+n; h=m*n; E=3*s-2; I=6*s+1; ell=6*h-2*E
    q=3*h-E; v=15*h-6*E; D=3*E
    ck(D-I==E-5,'six overlap arithmetic')
    ck(ell>h,'finite face applies')
    a=[S.Integer(((17*r+3*m+5*n)%23)-11) for r in range(D+1)]
    a[0]=0; a[D]=0
    A=sum(a[r]*d**r for r in range(D+1))
    F=S.expand((1+d)**q*A)
    B=S.expand((1-e)**v*sum(a[r]*e**(D-r)*(1-e)**r for r in range(D+1)))
    Frec=S.series((1+d)**(-q)*F,d,0,E+1).removeO().expand()
    R=S.series((1+x)**(v+D)*B.subs(e,x/(1+x)),x,0,I+1).removeO().expand()
    for r in range(E+1):
        ck(S.expand(Frec).coeff(d,r)==a[r],f'finite recovery {m,n},{r}')
    for j in range(I+1):
        ck(S.expand(R).coeff(x,j)==a[D-j],f'polar recovery {m,n},{j}')
    for j in range(6):
        ck(S.expand(Frec).coeff(d,E-j)==S.expand(R).coeff(x,2*E+j),f'overlap {m,n},{j}')
    union=set(range(E+1))|set(range(E-5,D+1))
    ck(union==set(range(D+1)),'no middle block')
print(f'PASS: {C} exact audits in {time.monotonic()-START:.3f} s')
if hasattr(signal,'SIGALRM'): signal.alarm(0)
