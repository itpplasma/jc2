#!/usr/bin/env python3
"""Exact corroboration of cross-lane lemmas; not a source theorem or review."""
from itertools import permutations, product
import json
import sympy as s

checks=[]
def check(name, condition):
    if not condition:
        raise AssertionError(name)
    checks.append(name)

# Numerical semigroup controls, with explicitly known conductors.
def semigroup(gens, limit):
    out={0}
    for n in range(limit):
        if n in out:
            out.update(n+g for g in gens if n+g<limit)
    return out

def curve_control(gens, conductor, ideal, expected_delta, expected_kappa):
    cutoff=min(ideal)+conductor
    sem=semigroup(gens, cutoff+conductor+10)
    check(f'{gens}/{ideal}: conductor calibration', all(i in sem for i in range(conductor,cutoff+conductor+10)))
    delta=sum(i not in sem for i in range(conductor))
    basis={i for i in sem if i<cutoff}
    ideal_basis={i for i in basis if any(i-g in sem for g in ideal)}
    length=len(basis-ideal_basis)
    correction=length-min(ideal)
    check(f'{gens}/{ideal}: exact quotient length', delta==expected_delta and correction==expected_kappa)
    check(f'{gens}/{ideal}: correction interval', -delta<=correction<=0)
    check(f'{gens}/{ideal}: proved-cutoff calibration', all(any(i-g in sem for g in ideal) for i in range(cutoff,cutoff+conductor+5)))

curve_control((2,3),2,(2,3),1,-1)
curve_control((2,3),2,(2,),1,0)
curve_control((3,4,5),3,(3,4,5),2,-2)
curve_control((3,4,5),3,(3,),2,0)
# B/T basis is [1,t,1,u], with A constants identified.
A=s.Matrix([[1,0,0],[0,1,0],[1,0,0],[0,0,1]])
Imax=s.Matrix([[0,0],[1,0],[0,0],[0,1]])
Iprincipal=s.Matrix([0,1,0,1])
check('node: maximal-ideal correction', A.rank()-Imax.rank()-2==-1)
check('node: principal correction', A.rank()-Iprincipal.rank()-2==0)

x,y,z=s.symbols('x y z')
def jac(p,q): return s.expand(s.diff(p,x)*s.diff(q,y)-s.diff(p,y)*s.diff(q,x))
for p,q in ((x,y),(x+y**2,y),(x,y+x**2),(x+y**2,y+(x+y**2)**2)):
    kap=jac(p,q); G=s.expand(q**2-p*(p+1)**2)
    check(f'cofactor Jacobian identity {len(checks)}', s.expand(jac(p,G)-2*kap*q)==0)
    tx=s.expand(p*s.diff(q,x)); ty=s.expand(p*s.diff(q,y)-kap*x)
    check(f'closed polynomial form {len(checks)}', s.expand(s.diff(tx,y)-s.diff(ty,x))==0)
    prim=s.integrate(tx,x)
    remainder=s.expand(ty-s.diff(prim,y))
    check(f'polynomial primitive remainder {len(checks)}', not remainder.has(x))
    prim+=s.integrate(remainder,y)
    check(f'full primitive {len(checks)}', s.expand(s.diff(prim,x)-tx)==0 and s.expand(s.diff(prim,y)-ty)==0)
    check(f'Jacobian sign mutation rejected {len(checks)}', s.expand(s.diff(tx,y)-s.diff(p*s.diff(q,y)+kap*x,x))!=0)

# Exact m9 identity-map control: a self-node is not a cofactor zero.
pz=z**2; qz=z*(z**2+1)
h=y**2-x*(x+1)**2
check('m9 normalization relation', s.expand(h.subs({x:pz,y:qz}))==0)
check('m9 two normalized node points', all(pz.subs(z,a)==-1 and qz.subs(z,a)==0 for a in (s.I,-s.I)))
eta=s.cancel(s.diff(pz,z)/s.diff(h,y).subs({x:pz,y:qz}))
check('m9 cofactor differential', s.cancel(eta-1/(z**2+1))==0)
check('m9 area primitive', s.expand(pz*s.diff(qz,z)-s.diff(s.Rational(3,5)*z**5+s.Rational(1,3)*z**3,z))==0)
check('m9 self-node residues cancel', s.simplify(s.residue(eta,z,s.I)+s.residue(eta,z,-s.I))==0)
check('hyperbola area residue', s.residue(z*s.diff(1/z,z),z,0)==-1)

# All S4 pairs: finite corroboration of the proved orbit/index inequality.
def orbit_count(gens,n=4):
    parent=list(range(n))
    def root(a):
        while parent[a]!=a:
            parent[a]=parent[parent[a]];a=parent[a]
        return a
    for g in gens:
        for a,b in enumerate(g): parent[root(a)]=root(b)
    return len({root(a) for a in range(n)})
perms=list(permutations(range(4)))
base=(1,0,2,3); r=orbit_count([base])
check('full-sheet orbit-index inequality, all S4 pairs', all(r-orbit_count([base,p,q]) <= 8-orbit_count([p])-orbit_count([q]) for p,q in product(perms,repeat=2)))
check('protected subset is not invariant', {(2,3,0,1)[i] for i in (0,1)}!={0,1})

# All binary 3x3 incidence matrices: necessary Hall inequalities.
for bits in product((0,1),repeat=9):
    M=[bits[3*i:3*i+3] for i in range(3)]
    for mask in range(8):
        rows=[i for i in range(3) if mask>>i&1]
        neigh={j for i in rows for j in range(3) if M[i][j]}
        if sum(sum(M[i]) for i in rows)>sum(sum(M[i][j] for i in range(3)) for j in neigh):
            raise AssertionError('Hall necessary condition')
checks.append('node Hall inequalities, all binary 3x3 matrices')

u,v=s.symbols('u v')
Z=s.Matrix([[1,u],[v,u*v]])
check('affine anchored decomposability identity', Z.det()==0)
check('linear-image membership need not imply rank one', s.eye(2).det()==1)
check('Jacobian constant absent from test linear span', all(jac(p,q).subs({x:0,y:0})==0 for p in (x*x/2,y*y/2) for q in (x,y)))
print(json.dumps({'status':'PASS','named_checks':len(checks),'checks':checks,'sympy_version':s.__version__, 'scope':'Exact control and identity corroboration; not independent mathematical review, universal source coverage, or full repository tests'},indent=2))
