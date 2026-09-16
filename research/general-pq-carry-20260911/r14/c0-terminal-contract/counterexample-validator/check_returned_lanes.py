#!/usr/bin/env python3
"""Independent C0 replay of pinned P1/X1 interfaces and X2 plane controls.

Run after integrating the pinned X1 packet. These finite assertions are not
universal H6 coverage, a JC2 proof, or a plane counterexample.
"""
from __future__ import annotations
from fractions import Fraction
import hashlib
import importlib.util
from itertools import permutations
import json
from pathlib import Path
import sys
import sympy as s
from validate import validate

HERE = Path(__file__).resolve().parent
R14 = HERE.parents[1]
checks = []


def load(name, path, git_blob):
    content = path.read_bytes()
    actual = hashlib.sha1(b'blob '+str(len(content)).encode()+b'\0'+content).hexdigest()
    if actual != git_blob:
        raise ValueError(f'Unreviewed input change: {path}: {actual}')
    spec = importlib.util.spec_from_file_location(name,path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def check(name,condition):
    checks.append({'name':name,'pass':bool(condition)})
    if not condition:
        raise AssertionError(name)


def rows(poly,x,y):
    return [{'powers':list(m),'coefficient':str(c)} for m,c in s.Poly(poly,x,y).terms()]


def mul(A,B):
    C={}
    for a,c in A.items():
        for b,d in B.items():
            ab=tuple(i+j for i,j in zip(a,b))
            C[ab]=C.get(ab,Fraction(0))+c*d
    return {ab:c for ab,c in C.items() if c}


def sparse_derivative(poly,j):
    out={}
    for mon,c in poly.items():
        if mon[j]:
            mm=list(mon);mm[j]-=1
            out[tuple(mm)]=c*mon[j]
    return out


def main():
    native=load('c0_x1_native',R14/'x1-exact-constructor/compiler/native.py','a7aae795e714cda2549d7dda7e9bc548d276992e')
    response=load('c0_x1_response',R14/'x1-exact-constructor/compiler/response.py','1dc6ec64acc1ba3440f05cac0b5b23d84ed2554e')
    x,y,z,t=native.x,native.y,native.z,native.t
    raw=native.RawSystem(native.triangle(3),native.triangle(4))
    P,Q,pc,qc=raw.native_pair()
    J=s.Poly(s.diff(P,x)*s.diff(Q,y)-s.diff(P,y)*s.diff(Q,x),x,y)
    for aa in range(6):
        for bb in range(6-aa):
            compiled=sum(pc[i]*qc[j]*c for i,j,c in raw.jacobian_row((aa,bb)))
            check(f'full native row {aa},{bb}',s.expand(compiled-J.nth(aa,bb))==0)
    generated=raw.small_equations()
    check('constant source row retained',s.expand(J.nth(0,0)-1) in generated)
    check('distinctness equation retained',native.collision_equations(P,Q)[2] in generated)
    check('post-response dimension not invented',raw.measure()['after_R12_response_elimination'] is None)
    autP=x+y**2;autQ=y+autP**3
    for R,H,centre in [(1,1,t**2),(-2,2,t**3+t),(6,1,t**8)]:
        chart=native.Chart(centre,R,H)
        for name,F in [('P',autP),('Q',autQ)]:
            rebuilt,forbidden=chart.inverse_image(chart.pullback(F))
            check(f'actual X1 automorphism decoder {name} {R},{H}',s.expand(rebuilt-F)==0 and not forbidden)
    chart=native.Chart(t**8,6,1)
    F=t**2*(z*z+1)
    G=t**3*(z**3+s.Rational(3,2)*z)
    _,forbidden=chart.inverse_image(F)
    check('actual X1 NC3c unit mark',any(r['x_power']==0 and r['t_power']==6 and r['coefficient']==1 for r in forbidden))
    check('actual X1 Q has forbidden rows',bool(chart.inverse_image(G)[1]))
    narrow=native.Chart(t**2,1,1)
    check('specified support cannot be dropped',bool(narrow.inverse_image(narrow.pullback(autP),[(1,0)])[1]))
    check('source normalization explicit',native.jacobian(x,3*y)==3 and native.jacobian(x,y)==1)
    # P1's actual canonical high lift on the same sourced (2,3) contact.
    h=z*z+1;k=z**3+s.Rational(3,2)*z
    B=s.expand(k*k-h**3);C=s.expand(3*s.diff(h,z)*k-2*h*s.diff(k,z))
    check('same contact Wronskian',C==-3)
    e=6*B*z
    inverse=s.invert(s.diff(B,z),B,z)
    q,u=response.capped_coordinates(B,e,inverse)
    V0=s.expand((q-s.div(s.diff(B,z)*u,B,z)[0])/6)
    W=s.Integer(-8)
    L=lambda f:s.expand(B*s.diff(f,z)+s.diff(B,z)*f/3)
    check('low lift exactly sourced defect',s.expand(response.reconstruct_defect(B,q,u)-e)==0 and u==0 and V0==z)
    check('omitted high lift loses source',s.diff(u,z)+4*V0==4*z and L(W)==4*z)
    U=s.expand(u-B*W);V=s.expand(V0+s.diff(B,z)*W/6)
    check('canonical high lift preserves defect',s.expand(s.diff(B,z)*U+6*B*V-e)==0)
    check('canonical high lift repairs source',s.expand(s.diff(U,z)+4*V)==0)
    def row(U,V):
        f=s.diff(h,z)*U+2*h*V;g=s.diff(k,z)*U+3*k*V
        FF=t**2*h+t*f;GG=t**3*k+t**2*g
        return s.expand(s.diff(FF,z)*s.diff(GG,t)-s.diff(FF,t)*s.diff(GG,z)).coeff(t,3)
    check('full radial Jacobian detects lost row',row(u,V0)==-12*z and row(U,V)==0)
    w,a,b=s.symbols('w a b')
    remain,graph=response.rational_pivot_transport([2*w+a,w*w,b-w],[(w,2,a)])
    check('all nonlinear and endpoint marks substituted',graph[w]==-a/2 and s.expand(a*a/4) in remain and s.expand(b+a/2) in remain)
    # P1's unbounded theorem has a proof by (1-1)^d; these are regressions.
    for d in range(2,7):
        check(f'P1 complete binomial cancellation d={d}',sum((-1)**i*s.binomial(d,i) for i in range(d+1))==0)
        check(f'P1 no single row can be omitted d={d}',all(sum((-1)**i*s.binomial(d,i) for i in range(d+1) if i!=j)!=0 for j in range(d+1)))
    # X2 seed: independently differentiate/multiply sparse rational lists.
    u0=1+x*y
    f1=s.expand(u0**3*z+y*y*u0*(4+3*x*y))
    f2=s.expand(y+3*x*u0*u0*z+3*x*y*y*(4+3*x*y))
    f3=2*x-3*x*x*y-x**3*z
    fs=[f1,f2,f3]
    dense=s.expand(s.Matrix([[s.diff(f,v) for v in (x,y,z)] for f in fs]).det())
    sparse=[{m:Fraction(int(c.p),int(c.q)) for m,c in s.Poly(f,x,y,z).terms()} for f in fs]
    det={}
    for perm in permutations(range(3)):
        parity=(-1)**sum(perm[i]>perm[j] for i in range(3) for j in range(i+1,3))
        term={(0,0,0):Fraction(parity)}
        for i,j in enumerate(perm):
            term=mul(term,sparse_derivative(sparse[i],j))
        for mon,c in term.items():det[mon]=det.get(mon,Fraction(0))+c
    det={mon:c for mon,c in det.items() if c}
    check('X2 seed determinant two evaluators',dense==-2 and det=={(0,0,0):Fraction(-2)})
    for point in [(0,0,s.Rational(-1,4)),(1,s.Rational(-3,2),s.Rational(13,2)),(-1,s.Rational(3,2),s.Rational(13,2))]:
        values=[sum(s.Rational(c.numerator,c.denominator)*s.prod(v**i for v,i in zip(point,m)) for m,c in poly.items()) for poly in sparse]
        second=[f.subs(dict(zip((x,y,z),point))) for f in fs]
        check(f'X2 seed point {point}',values==second==[s.Rational(-1,4),0,0])
    # The two equal-z colliding points tempt a plane restriction; reject it.
    planeP=s.expand(f1.subs(z,s.Rational(13,2)))
    planeQ=s.expand(f2.subs(z,s.Rational(13,2)))
    witness={'field':{'type':'QQ'},'P':rows(planeP,x,y),'Q':rows(planeQ,x,y),'kappa':'1','witness':{'type':'collision','points':[['1','-3/2'],['-1','3/2']]}}
    verdict=validate(witness)
    check('X2 equal-z plane collision is real',verdict['equal_images'] and verdict['distinct_points'] and verdict['collision_evaluators_agree'])
    check('X2 equal-z plane is NOT Keller',not verdict['constant_nonzero_jacobian'] and verdict['jacobian_evaluators_agree'] and not verdict['terminal_certificate'])
    # The actual x=0 component is a plane automorphism, not a counterexample.
    r,ss=s.symbols('r s')
    component=(z+4*y*y,y)
    inverse=(ss,r-4*ss*ss) # (y,z)
    check('X2 x=0 component left identities',tuple(s.expand(g.subs({r:component[0],ss:component[1]},simultaneous=True)) for g in inverse)==(y,z))
    check('X2 x=0 component right identities',tuple(s.expand(f.subs({y:inverse[0],z:inverse[1]},simultaneous=True)) for f in component)==(r,ss))
    out={'passed':len(checks),'failed':0,'terminal_proof':False,'plane_counterexample':False,'high_lift':{'B':str(B),'e':str(s.expand(e)),'W':str(W),'lost_jacobian_row':'-12*z','corrected_row':'0'},'equal_z_plane_jacobian':str(s.factor(native.jacobian(planeP,planeQ))),'inputs':{'native.py':'a7aae795e714cda2549d7dda7e9bc548d276992e','response.py':'1dc6ec64acc1ba3440f05cac0b5b23d84ed2554e'},'checks':checks}
    print(json.dumps({k:v for k,v in out.items() if k!='checks'},indent=2,sort_keys=True))

if __name__=='__main__':main()
