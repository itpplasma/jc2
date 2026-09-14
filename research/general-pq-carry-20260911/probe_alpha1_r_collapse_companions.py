import sympy as s
from math import gcd
from oracle_alpha1_r_collapse import rational_rank
v=s.symbols('v')

def solve(b,a,c,M,lattice=True):
    D=a+b*c; lam=(b-2)*a-(b-1)*c
    M=s.Poly(M,v).monic().as_expr()
    H=s.gcd(s.Poly(M,v),s.Poly(s.diff(M,v),v)).monic().as_expr()
    S=s.cancel(M/H); B=s.cancel(D*M*s.diff(H,v)/H**2+lam*s.diff(M,v)/H)
    assert s.denom(B)==1
    h=s.degree(H,v)
    # Generous finite degree cap; this is a falsification probe only.
    cap=max(0,h+int(s.ceiling(s.Rational(b*lam,D)))+2)
    powers=[j for j in range(cap+1) if not lattice or (lam-c*(j-h))%a==0]
    xs=s.symbols('z:'+str(len(powers)))
    P=sum(x*v**j for x,j in zip(xs,powers))
    pol=s.Poly(s.expand(D*S*s.diff(P,v)-B*P-1),v)
    if not xs: return False
    equations=pol.all_coeffs()
    sol=s.linsolve(equations, xs)
    matrix,rhs=s.linear_eq_to_matrix(equations,xs)
    rows=[[s.Rational(z) for z in row] for row in matrix.tolist()]
    augmented=[row+[rhs[i]] for i,row in enumerate(rows)]
    independently_consistent=(rational_rank(rows)==rational_rank(augmented))
    assert independently_consistent==(sol!=s.EmptySet)
    return independently_consistent

cases=[]
for b in range(4,13):
 for a in range(2,b+1):
  for c in range(1,a):
   if gcd(a,c)!=1: continue
   for k in {1,b//a}:
    M=v**(b-a*k)*(v**a+1)**k
    cases.append((b,a,c,M))
print('predicted: zero rational physical companions in',len(cases),'fixed probes')
for count,(b,a,c,M) in enumerate(cases,1):
    if solve(b,a,c,M):
        raise AssertionError(('FALSIFIER',b,a,c,M))
print('PASS physical companions',len(cases))
# Deliberately non-lattice control: M=v^4+1, D=44, lambda=11, N=v.
assert s.expand(44*(v**4+1)*s.diff(v,v)-11*s.diff(v**4+1,v)*v)==44
assert solve(4,16,7,v**4+1,lattice=False)
assert not solve(4,16,7,v**4+1,lattice=True)
print('PASS non-lattice countercontrol retained by angular equation, rejected by rational lattice')
