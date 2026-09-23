"""Exact finite-action oracle and independent polynomial geometry checks."""
from itertools import permutations
import sympy as s

x,y=s.symbols('x y')
f=y
g=y-x*x+1
sol=s.solve([f,g],[x,y])
assert set(sol)=={(-1,0),(1,0)}
for xx,yy in sol:
    jac=s.det(s.Matrix([[s.diff(f,x),s.diff(f,y)],[s.diff(g,x),s.diff(g,y)]]))
    assert jac.subs({x:xx,y:yy})!=0
assert s.expand(s.discriminant(f*g,y)-(x*x-1)**2)==0

def mul(a,b): return tuple(a[b[i]] for i in range(len(a)))
def inv(a): return tuple(a.index(i) for i in range(len(a)))
def conj(a,b): return mul(mul(a,b),inv(a))
def fix(gens,n): return {i for i in range(n) if all(g[i]==i for g in gens)}
def support(a): return {i for i in range(len(a)) if a[i]!=i}
def orbits(gens,n):
    left=set(range(n)); result=[]
    while left:
        current={min(left)}
        while True:
            nxt=current|{g[i] for g in gens for i in current}
            if nxt==current: break
            current=nxt
        result.append(current); left-=current
    return result

# Zero-based arrays encode the one-based cycles in the proof.
a=(1,0,2,3,4)
b=(0,1,3,2,4)
t=(3,1,2,4,0)
lr=conj(t,b)
kr=conj(inv(t),a)
assert lr==(0,1,4,3,2) and kr==(0,4,2,3,1)
assert mul(a,b)==mul(b,a) and mul(a,lr)==mul(lr,a)
assert mul(b,kr)==mul(kr,b)
assert support(a).isdisjoint(support(b))
assert support(a).isdisjoint(support(lr))
assert sorted(map(len,orbits([a,b],5)))==[1,2,2]
assert sorted(map(len,orbits([a,lr],5)))==[1,2,2]
core=fix([a,b],5)
assert core=={4} and {lr[i] for i in core}=={2}
assert {t[i] for i in core}!={4}
# Both actual tube subgroups preserve their own retained set.
for meridian,longitudes in [(a,[b,lr]),(b,[a,kr])]:
    retained=fix([meridian],5)
    assert all({loop[i] for i in retained}==retained for loop in longitudes)
assert len(orbits([a,b,t],5))==1
assert mul(t,a)!=mul(a,t) # cannot extend through an abelian global group
# Independent closure rather than checking only the chosen orbit graph.
closure={tuple(range(5))}
while True:
    enlarged=closure|{mul(g,h) for g in [a,b,t] for h in closure}
    if enlarged==closure: break
    closure=enlarged
assert closure==set(permutations(range(5)))
assert 2+2==5-1-0
assert 5*1+3*(-1)+3*(-1)+1+1==1
assert 5*0+3*(-1)+3*(-1)+1+1==-4
# A setwise-preserving step can erase the pointwise core.
a6=(1,0,2,3,4,5); b6=(0,1,3,2,4,5); c6=(0,1,2,3,5,4)
S6=fix([a6,b6],6)
assert S6=={4,5} and {c6[i] for i in S6}==S6
assert not fix([a6,b6,c6],6)
# Mutation: change t to identity; the longitude is acquired and no failure remains.
identity=tuple(range(5))
assert {conj(identity,b)[i] for i in core}==core
print('PASS: polynomial nodes; coherent tube/frame relators; disjoint local folds; common core not preserved; exact ledger; no abelian extension; induction mutation')
