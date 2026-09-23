"""Independent permutation and polynomial oracle; no index enumeration."""
from pathlib import Path
import re
import sympy as S
from sympy.combinatorics import Permutation, PermutationGroup
src=Path('research/coord-20260922/existential-generation/d_C25.g').read_text()
g=[None,Permutation(1,3,2,size=6),Permutation(2,4,5,size=6),Permutation(0,1,2,size=6)]
raw=src.split('G := F / [',1)[1].split('];;',1)[0]
rels=[eval(r.strip().replace('^','**'),{'g':g}) for r in raw.split(',')]
assert all(r.is_Identity for r in rels)
A,B,C=g[1:]
node1=C**-1*B*C
node2=C**-1*B**-1*A**-1*C*A*B*C
supp=lambda h:{i for i in range(6) if h(i)!=i}
assert not supp(node1)&supp(node2)
assert PermutationGroup([A,B,C]).is_transitive()
assert A*B != B*A
w=len(supp(A)); delta1=len(supp(A)|supp(B))-w; delta2=len(supp(A)|supp(C))-w
assert 6-w-delta1-delta2==0
u,v,t=S.symbols('u v t')
p=t**3+t**2; q=6*t**5+5*t**4+10*t**3+10*t**2
assert S.expand(S.diff(q,t)-10*(t*t+1)*S.diff(p,t))==0
DQ=6*(u**4-3*u*u*v+v*v)+5*(u**3-2*u*v)+10*(u*u-v)+10*u
assert S.factor(DQ.subs(v,u*u+u))==-u*u*(2*u+1)*(3*u+4)
assert S.expand(q-10*p-5*p*p)==-4*t**5-5*t**6
print('PASS: 8 full-group relators; transitive nonabelian 6-sheet action; node rule; D=0; exact singularity identities')
