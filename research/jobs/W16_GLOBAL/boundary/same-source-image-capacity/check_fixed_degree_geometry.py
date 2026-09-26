#!/usr/bin/env python3
"""Exact finite corroboration, not a Keller counterexample or independent review.

Keep high-degree automorphisms as invertible straight-line shear programs.
This checks interpolation of points and SL(2) first jets without expanding
an enormous composition. Symbolic tests below concern separate full identities.
"""
from __future__ import annotations
from dataclasses import dataclass
from pathlib import Path
import json
import sympy as s

z,x,y,t=s.symbols('z x y t')
checks=[]
def check(name, truth):
    if not bool(truth):
        raise AssertionError(name)
    checks.append(name)

def hermite(nodes, values, slopes=None):
    nodes=list(map(s.Rational,nodes))
    values=list(map(s.Rational,values))
    if len(set(nodes)) != len(nodes) or len(nodes)!=len(values):
        raise ValueError('Distinct nodes and matching values required')
    out=s.S(0)
    for i,a in enumerate(nodes):
        L=s.prod((z-b)/(a-b) for j,b in enumerate(nodes) if j!=i)
        if slopes is None:
            out+=values[i]*L
        else:
            Lp=s.diff(L,z).subs(z,a)
            out+=values[i]*(1-2*Lp*(z-a))*L**2+s.Rational(slopes[i])*(z-a)*L**2
    return s.Poly(s.expand(out),z,domain=s.QQ)

@dataclass(frozen=True)
class Linear:
    M: s.ImmutableMatrix
    def at(self,p):
        return self.M*s.Matrix(p), s.Matrix(self.M)
    def inverse(self):
        return Linear(s.ImmutableMatrix(self.M.inv()))

@dataclass(frozen=True)
class Shear:
    kind: str
    f: s.Poly
    def at(self,p):
        a,b=map(s.Rational,p)
        if self.kind=='U':
            return s.Matrix([a+self.f.eval(b),b]),s.Matrix([[1,self.f.diff().eval(b)],[0,1]])
        if self.kind=='L':
            return s.Matrix([a,b+self.f.eval(a)]),s.Matrix([[1,0],[self.f.diff().eval(a),1]])
        raise ValueError(self.kind)
    def inverse(self):
        return Shear(self.kind,-self.f)


def eval_program(program,p):
    q=s.Matrix(p); J=s.eye(2)
    for step in program:
        q,D=step.at(q); J=D*J
    return q,J

def interpolation_program(src,dst,jets):
    """Return determinant-one polynomial automorphism as exact shear program."""
    n=len(src)
    if not(n==len(dst)==len(jets)) or n==0:
        raise ValueError('Input lengths')
    # Each pair excludes at most three k-values in each of two point sets.
    # Thus this finite separator bound is proved, not a search cutoff.
    for k in range(1,3*n*(n-1)+2):
        V=s.Matrix([[1,k],[k,k*k+1]])
        ss=[V*s.Matrix(p) for p in src]; tt=[V*s.Matrix(p) for p in dst]
        if all(len({p[j] for p in pts})==n for pts in (ss,tt) for j in (0,1)):
            break
    else:
        raise AssertionError('Proved finite separator bound was violated')
    mids=[s.Integer(7+2*i) for i in range(n)]
    f=hermite([p[0] for p in ss],[m-p[1] for p,m in zip(ss,mids)])
    g=hermite(mids,[b[0]-a[0] for a,b in zip(ss,tt)])
    h=hermite([p[0] for p in tt],[p[1]-m for p,m in zip(tt,mids)])
    middle=[Shear('L',f),Shear('U',g),Shear('L',h)]
    old=[eval_program(middle,p) for p in ss]
    for i,((p,J),target) in enumerate(zip(old,tt)):
        check(f'interpolate-{n}-point-{i}',p==target and J.det()==1)
    desired=[V*s.Matrix(M)*V.inv() for M in jets]
    correction=[C*J.inv() for C,(_,J) in zip(desired,old)]
    for C in correction:
        if C.det()!=1:
            raise ValueError('First jets must have determinant one')
    # C L(lambda) has nonzero lower-left coefficient, permitting ULU factorization.
    lam=next(s.Integer(k) for k in range(1,n+3) if all(C[1,0]+k*C[1,1]!=0 for C in correction))
    Llam=s.Matrix([[1,0],[lam,1]])
    abc=[]
    for i,C in enumerate(correction):
        A=C*Llam; b=A[1,0]; a=(A[0,0]-1)/b; c=(A[1,1]-1)/b
        U=lambda v:s.Matrix([[1,v],[0,1]])
        L=lambda v:s.Matrix([[1,0],[v,1]])
        check(f'SL2-factor-{n}-{i}',U(a)*L(b)*U(c)*L(-lam)==C)
        abc.append((a,b,c))
    # Application order right to left for U(a)L(b)U(c)L(-lambda).
    corr=[
        Shear('L',hermite([p[0] for p in tt],[0]*n,[-lam]*n)),
        Shear('U',hermite([p[1] for p in tt],[0]*n,[c for a,b,c in abc])),
        Shear('L',hermite([p[0] for p in tt],[0]*n,[b for a,b,c in abc])),
        Shear('U',hermite([p[1] for p in tt],[0]*n,[a for a,b,c in abc]))]
    program=[Linear(s.ImmutableMatrix(V))]+middle+corr+[Linear(s.ImmutableMatrix(V.inv()))]
    inv=[st.inverse() for st in reversed(program)]
    for i,(p,q,M) in enumerate(zip(src,dst,jets)):
        val,J=eval_program(program,p)
        check(f'full-jet-{n}-{i}',val==s.Matrix(q) and J==s.Matrix(M))
        val2,J2=eval_program(inv,q)
        check(f'inverse-jet-{n}-{i}',val2==s.Matrix(p) and J2*J==s.eye(2))
    return program


def jac(P,Q):
    return s.expand(s.diff(P,x)*s.diff(Q,y)-s.diff(P,y)*s.diff(Q,x))

# Independent confluent-Vandermonde oracle for the interpolation polynomial.
nodes=[s.Rational(-2),s.Rational(1),s.Rational(3)]
values=[s.Rational(4),s.Rational(-1),s.Rational(2)]
slopes=[s.Rational(3),s.Rational(0),s.Rational(-2)]
f=hermite(nodes,values,slopes)
rows=[]; rhs=[]
for a,val,sl in zip(nodes,values,slopes):
    rows.append([a**j for j in range(6)]); rhs.append(val)
    rows.append([0]+[j*a**(j-1) for j in range(1,6)]); rhs.append(sl)
coef=s.Matrix(rows).inv()*s.Matrix(rhs)
check('Hermite-independent-matrix-oracle',s.expand(f.as_expr()-sum(coef[j]*z**j for j in range(6)))==0)

# Full nontrivial polynomial automorphism and its inverse.
H=(y+(x+y**2)**3,x+y**2)
Hin=(y-(x-y**3)**2,x-y**3)
check('positive-Keller-control',jac(*H)==-1)
for i in range(2):
    check('automorphism-inverse-'+str(i),s.expand(H[i].subs({x:Hin[0],y:Hin[1]},simultaneous=True))==(x,y)[i])

for label,gamma in [('cusp',(t**2,t**3)),('node',(t*t-1,t*(t*t-1))),('immersed',(t**3-t,t**4))]:
    eta=[s.expand(F.subs({x:gamma[0],y:gamma[1]},simultaneous=True)) for F in H]
    old=s.Poly(s.gcd(s.diff(gamma[0],t),s.diff(gamma[1],t)),t).monic()
    new=s.Poly(s.gcd(s.diff(eta[0],t),s.diff(eta[1],t)),t).monic()
    check('derivative-ideal-'+label,old==new)
    # The exact ambient inverse recovers the parameterized source branch.
    for i,F in enumerate(Hin):
        check('branch-reconstruction-'+label+'-'+str(i),s.expand(F.subs({x:eta[0],y:eta[1]},simultaneous=True)-gamma[i])==0)

# Critical and nonprimitive mutations: no attempt to treat these as Keller data.
check('non-Keller-square-determinant',jac(x**2,y)==2*x)
check('square-on-line-degree-two',s.degree((x**2).subs({x:t,y:0}),t)==2)
check('nonprimitive-normalization-control',(t**4,t**6)==tuple(v.subs(z,t**2) for v in (z**2,z**3)) and s.gcd(4,6)==2)
check('nonprimitive-derivative-content',s.Poly(s.gcd(s.diff(t**4,t),s.diff(t**6,t)),t).monic().as_expr()==t**3)

# Explicit interpolation and transverse collisions for a NON-KELLER outer map.
# H0=(x^2,y), det=2x; it is etale at the chosen points but not globally.
for N in (1,2,3):
    src=[(s.Integer(j+1),0) for j in range(2*N)]
    dst=[]; jets=[]
    for i in range(1,N+1):
        dst.extend([(s.Integer(i),s.Integer(i)),(-s.Integer(i),s.Integer(i))])
        jets.extend([s.diag(s.Rational(1,2*i),2*i),s.Matrix([[0,-1],[1,0]])])
    program=interpolation_program(src,dst,jets)
    for i in range(N):
        p,Jp=eval_program(program,src[2*i]); q,Jq=eval_program(program,src[2*i+1])
        outp=s.Matrix([p[0]**2,p[1]]); outq=s.Matrix([q[0]**2,q[1]])
        vp=s.diag(2*p[0],1)*Jp[:,0]; vq=s.diag(2*q[0],1)*Jq[:,0]
        check(f'collision-{N}-{i}',outp==outq==s.Matrix([(i+1)**2,i+1]))
        check(f'transverse-{N}-{i}',s.Matrix.hstack(vp,vq).det()==1)
        check(f'locally-etale-control-{N}-{i}',2*p[0]!=0 and 2*q[0]!=0)

# Complete-fibre control: exclude the third sheet, not only select two of them.
# H1=(x^3-x,y), field degree 3, is deliberately NON-Keller globally.
# Over (0,i) all three preimages are (-1,i),(0,i),(1,i); all are etale points.
phi=x**3-x
check('three-sheet-control-critical',jac(phi,y)==3*x*x-1)
check('complete-three-sheet-fibre',s.factor(phi)==x*(x-1)*(x+1))
for N in (1,2):
    src=[]; dst=[]; jets=[]
    for i in range(1,N+1):
        src.extend([(3*i,0),(3*i+1,0),(3*i+2,1)])
        dst.extend([(-1,i),(0,i),(1,i)])
        jets.extend([s.diag(s.Rational(1,2),2),s.Matrix([[0,-1],[1,0]]),s.eye(2)])
    program=interpolation_program(src,dst,jets)
    inv=[step.inverse() for step in reversed(program)]
    for i in range(N):
        images=[]; tangents=[]
        for j in range(3):
            v,J=eval_program(program,src[3*i+j])
            images.append(s.Matrix([v[0]**3-v[0],v[1]]))
            pre,_=eval_program(inv,dst[3*i+j])
            check(f'complete-fibre-membership-{N}-{i}-{j}',(pre[1]==0)==(j<2))
            if j<2:
                tangents.append(s.diag(3*v[0]**2-1,1)*J[:,0])
        check(f'complete-fibre-equal-images-{N}-{i}',all(v==s.Matrix([0,i+1]) for v in images))
        check(f'exact-node-tangents-{N}-{i}',s.Matrix.hstack(*tangents).det()==1)

# The fixed-degree/cocycle algebra, with no modeled Keller counterexample.
m,WH,WG,EH,EG=s.symbols('m WH WG EH EG')
check('two-copy-weight',s.expand(m*WH+WH-(m+1)*WH)==0)
check('two-copy-excess',s.expand(m*EH+EH-(m+1)*EH)==0)
check('two-copy-budget',s.expand((m+1)*(m-1)-(m*m-1))==0)

report={'status':'PASS','assertions':len(checks),'sympy':s.__version__,
 'scope':'Exact finite interpolation/jet and polynomial checks; no universal geometric review, no Keller counterexample.',
 'checks':checks}
Path(__file__).with_suffix('.checks.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({k:v for k,v in report.items() if k!='checks'},indent=2))
