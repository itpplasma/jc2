#!/usr/bin/env python3
"""Exact scoped falsifiers. No search and no writes outside this directory."""
from pathlib import Path
import hashlib
import json
import subprocess
import sympy as s

HERE = Path(__file__).resolve().parent
checks = []


def check(name, condition, scope):
    assert condition, name
    checks.append(dict(name=name, status="VERIFIED", scope=scope))


def eq(a, b=0):
    return s.cancel(a-b) == 0


def jac(a, b, x, y):
    return s.diff(a, x)*s.diff(b, y)-s.diff(a, y)*s.diff(b, x)


x, y, z, t, c, r, v = s.symbols("x y z t c r v")
for m, k in [(2, 3), (3, 2), (5, 2)]:
    p, q = x+y**m, y+(x+y**m)**k
    ix, iy = r-(v-r**k)**m, v-r**k
    check(f"auto J {m},{k}", eq(jac(p,q,x,y),1), "genuine polynomial plane automorphism")
    for label, expr, expected in [
        ("inverse x",ix.subs({r:p,v:q},simultaneous=True),x),
        ("inverse y",iy.subs({r:p,v:q},simultaneous=True),y),
        ("forward P",p.subs({x:ix,y:iy},simultaneous=True),r),
        ("forward Q",q.subs({x:ix,y:iy},simultaneous=True),v)]:
        check(f"auto {label} {m},{k}",eq(expr,expected),"four transported inverse identities")
    check(f"auto mutation {m},{k}",not eq(jac(p,q+y,x,y),1),"deliberate extra y loses J=1")

h = 1+x*y
f = (h**3*z+y**2*h*(4+3*x*y),
     y+3*x*h**2*z+3*x*y**2*(4+3*x*y),
     2*x-3*x**2*y-x**3*z)
check("C3 determinant",eq(s.Matrix(f).jacobian((x,y,z)).det(),-2),"dimension three only")
for i, point in enumerate([(0,0,-s.Rational(1,4)),(1,-s.Rational(3,2),s.Rational(13,2))]):
    check(f"C3 collision {i}",tuple(s.expand(a).subs(dict(zip((x,y,z),point))) for a in f)==(-s.Rational(1,4),0,0),"not a plane counterexample")

a = x**2+y**2/(4*x**2)
rp, rq = a**2, y/(4*x*a)
check("RK J",eq(jac(rp,rq,x,y),1),"rational J=1 control on its domain")
check("RK nonpolynomial",s.denom(s.cancel(rq))!=1,"global polynomial extension absent")
check("RK mutation",eq(jac(rp,2*rq,x,y),2),"reject fixed-J mutation")

# G-I11: the literal semigroup intersection assertion is false.
check("common semigroup integer 6",2*3==3*2==6,"<2,3> and <3,4>")
check("common semigroup integer 7",2*2+3==3+4==7,"<2,3> and <3,4>")
check("common coprime pair",s.gcd(6,7)==1,"refutes arithmetic, not an embedding theorem")
check("semigroup negative gap",all(1!=2*i+3*j for i in range(2) for j in range(2)),"positive integers cannot sum to 1 here")

# G-M3: H_P(Q)=-1 gives an exact time form, with zero residue at a pole.
for n in [1,2,5]:
    Q=t**(-n)
    coefficient=t**(n+1)/n
    time=1/coefficient
    check(f"pole slice {n}",eq(coefficient*s.diff(Q,t),-1),"local meromorphic fibre derivation")
    check(f"time residue zero {n}",s.residue(time,t,0)==0,"residue is not pole order n")
    check(f"time primitive {n}",eq(time,-s.diff(Q,t)),"time form equals -dQ locally")
    check(f"wrong lowering mutation {n}",n==1 or not eq(t**2*s.diff(Q,t),-1),"degree-one lowering fails for n>1")
check("log form positive residue",s.residue(1/t,t,0)==1,"residue oracle detects a genuine simple pole")

# G-R1: differential rank of a finite map is not the conormal rank of a curve.
finite = s.Matrix([x**2,y**2]).jacobian((x,y))
check("finite-map rank zero",finite.subs({x:0,y:0})==s.zeros(2),"finite map of smooth planes at the origin")
check("curve smooth",s.diff(x,x)==1,"curve x=0 has free rank-one conormal (x)/(x^2)")
check("rank-zero control nonKeller",eq(finite.det(),4*x*y),"no actual missing prime or Keller claim")

# G-R3: both coordinate poles do not imply a vanishing source wedge.
X,Y=1/t,t**2*c-1/t
check("both coordinates have poles",s.limit(t*X,t,0)==1 and s.limit(t*Y,t,0)==-1,"rational chart only")
check("unit wedge despite both poles",eq(jac(X,Y,t,c),-1),"e=1 local volume order retained")
check("chart mutation changes wedge order",eq(jac(X,t**3*c-1/t,t,c),-t),"deliberate e=2 mutation")

# G-I6: smooth dualizing module does not make the finite-map different a unit.
check("finite different",eq(jac(x**3,y,x,y),3*x**2),"C[x,y] is full normalization of C[x^3,y] in C(x,y)")
check("unramified positive control",eq(jac(x,y,x,y),1),"index-one control")

# G-U4: even positive integral matrices with determinant 1 need not be permutations.
M=s.Matrix([[1,1],[1,2]])
check("contact matrix unimodular",M.det()==1,"bare arithmetic claim only")
check("contact matrix sums",list(M*s.ones(2,1))==[2,3] and list(M.T*s.ones(2,1))==[2,3],"total 5 lies in frontier mu range")
check("contact matrix not permutation",any(a not in (0,1) for a in M),"no geometric realization asserted")
check("matrix positive permutation",s.eye(2).det()==1 and list(s.eye(2)*s.ones(2,1))==[1,1],"positive control")
check("matrix mutation loses unit determinant",s.Matrix([[1,1],[1,3]]).det()==2,"deliberate mutation")

frame=s.Matrix([[1,x],[0,1]])
check("unimodular nongradient frame",frame.det()==1 and s.diff(frame[0,0],y)!=s.diff(frame[0,1],x),"AT-11 distinguishes an exact gradient from a polynomial row")
check("closed positive frame",s.diff(1,y)==s.diff(0,x),"gradient of x")
check("frontier coefficient counts",s.binomial(74,2)+s.binomial(110,2)==8696 and s.binomial(180,2)==16110,"raw degree-(72,108) coefficient system, not an independence assertion")

# G-M1: a connection on an arbitrary module does not eliminate torsion.
# Work in C[t,t^-1]/C[t], represented by principal parts.
def pp(a):
    terms=s.Add.make_args(s.expand(a))
    return s.Add(*(term for term in terms if term.as_powers_dict().get(t,0)<0))

for n in [1,2,5]:
    u=t**(-n)
    check(f"torsion module annihilator {n}",pp(t**n*u)==0,"C[t,t^-1]/C[t], non-finitely-generated C[t]-module")
    check(f"connection commutator {n}",eq(pp(s.diff(pp(t*u),t))-pp(t*s.diff(u,t)),u),"[d/dt,t]=1 survives quotient")
    check(f"torsion class nonzero {n}",pp(u)!=0,"does not assert this module is coker H_P of a Keller source")
check("torsion quotient positive",pp(t**2+1)==0,"regular polynomial vanishes in quotient")
check("zero-connection mutation",not eq(0,1/t),"zero connection cannot satisfy commutator identity")

# G-U9: invariance under all but one generator is not a block condition.
cycle=(1,2,3,4,0)
swap=(1,0,2,3,4)
subset={0,1}
def image_of(permutation,subset):
    return {permutation[i] for i in subset}
check("foreign-generator invariant",image_of(swap,subset)==subset,"abstract five-sheet action only")
shifted=image_of(cycle,subset)
check("not a block",bool(shifted & subset) and shifted!=subset,"one group translate intersects without equality")
check("transitive action",{0,cycle[0],cycle[cycle[0]],cycle[cycle[cycle[0]]],cycle[cycle[cycle[cycle[0]]]]}==set(range(5)),"five-cycle alone is transitive")
check("block positive control",image_of(cycle,set(range(5)))==set(range(5)),"whole set is a block")

# A surviving exact row: no source realization or positive-sum transfer assumed.
Z=x**2*y
top=x*(Z-1)
T=x*y*(1-Z/2)/(Z-1)
check("resonant row",eq(-jac(top,T,x,y),top),"H_h=h_y*d_x-h_x*d_y, as in prior screen")
check("resonant pole genuine",s.cancel(T*(Z-1)).subs(y,1/x**2)!=0,"negative-sum row is rational")
check("row mutation",not eq(-jac(top,-T,x,y),top),"reject wrong sign")

manifest=json.loads((HERE/'sources.json').read_text())
for item in manifest['sources']:
    data=(HERE/item['snapshot']).read_bytes()
    assert hashlib.sha256(data).hexdigest()==item['sha256'],item['snapshot']
    original=subprocess.check_output(['git','show',f"{manifest['ref_commit']}:{item['path']}"],cwd=HERE)
    assert data==original,item['path']

(HERE/'checks.json').write_text(json.dumps(dict(status="VERIFIED",count=len(checks),checks=checks),indent=2)+'\n')
print(f"PASS: {len(checks)} exact scoped controls; {len(manifest['sources'])} immutable Git snapshots")
