#!/usr/bin/env python3
"""Exact source/cone control. SymPy 1.14.0; no bounded search."""
import json
from pathlib import Path
import sympy as s

x, y, u, v, z = s.symbols('x y u v z')
P, Q = 1 + x*y, 2 + x**3*y
Pr = 1 + 1/(2*x**2)
def jac(f, g, a=x, b=y):
    return s.factor(s.diff(f,a)*s.diff(g,b)-s.diff(f,b)*s.diff(g,a))
assert jac(P,Q) == -2*x**3*y
assert jac(Pr,Q) == -1
T = s.expand(Q**2-P**3)
assert s.factor(T) == T
# A proof of irreducibility is supplied in result.md, not inferred from CAS.
chart = {x:1/u, y:u**3*v}
assert s.simplify(P.subs(chart) - (1+u**2*v)) == 0
assert s.simplify(Q.subs(chart) - (2+v)) == 0
assert jac(1/u,u**3*v,u,v) == -u
assert s.simplify(jac(P,Q).subs(chart)) == -2*v
assert jac(1+u**2*v,2+v,u,v) == 2*u*v
assert jac(1+u**2/2,2+v,u,v) == u
# Independent local residues via T_v, not the archived adjunction formula.
Tc=s.expand((2+v)**2-(1+u**2*v)**3)
Tr=s.expand((2+v)**2-(1+u**2/2)**3)
for q in [-1,-3]:
    assert Tc.subs({u:0,v:q}) == Tr.subs({u:0,v:q}) == 0
    assert s.diff(Tc,v).subs({u:0,v:q}) != 0
    assert s.diff(Tr,v).subs({u:0,v:q}) != 0
    assert (-2*v).subs(v,q) != 0
# Thus residue coefficient -u/T_v has a simple zero, not a pole.

names=['Dx','Dy','A','B','C','D','I1','I2','I3','E',
       'J6','J5','J4','F','G','H']
rays=[(1,0),(0,1),(-1,3),(-1,2),(-1,1),(-1,0),
      (-1,-1),(-1,-2),(-1,-3),(0,-1),
      (1,-6),(1,-5),(1,-4),(1,-3),(1,-2),(1,-1)]
def det(a,b): return a[0]*b[1]-a[1]*b[0]
n=len(rays)
assert all(det(rays[i],rays[(i+1)%n])==1 for i in range(n))
I=s.zeros(n)
for i in range(n):
    I[i,i]=-det(rays[(i-1)%n],rays[(i+1)%n])
    I[i,(i-1)%n]=I[i,(i+1)%n]=1
vx=s.Matrix([a for a,b in rays]); vy=s.Matrix([b for a,b in rays])
assert I*vx == I*vy == s.zeros(n,1)  # principal x,y independent oracle
k=s.Matrix([a+b-1 for a,b in rays])
p=s.Matrix([a+b for a,b in rays]); q=s.Matrix([3*a+b for a,b in rays])
pr=-2*vx
def poles(w): return s.Matrix([max(0,-a) for a in w])
Fp,Fq,Fr=poles(p),poles(q),poles(pr)
def pairing(a,b): return int((a.T*I*b)[0])
# Direct fan morphism check: each cone has constant signs for both outputs.
for weights in [p,q,pr]:
    assert all(weights[i]*weights[(i+1)%n]>=0 for i in range(n))
assert [pairing(Fp,Fp),pairing(Fq,Fq),pairing(Fp,Fq)] == [0,0,2]
assert [pairing(Fr,Fr),pairing(Fr,Fq)] == [0,2]
assert all(t>=0 for t in list(I*Fp)+list(I*Fq)+list(I*Fr))
Gamma=k+2*Fp+2*Fq
Rp=Gamma+q # div J = div(-2x^3y)
Rr=k+2*Fr+2*Fq
assert all(t>=0 for t in Rp) and all(t>=0 for t in Rr)
# Independent target-chart determinant orders: invert each polar output.
assert Rp == s.Matrix([abs(p[i])+abs(q[i])-1 for i in range(n)])
assert Rr == s.Matrix([abs(pr[i])+abs(q[i])-1 for i in range(n)])
assert Gamma[names.index('H')] == -1
assert Gamma[names.index('A')] == 1
assert Fr[names.index('Dx')] == 2
assert all(t==0 for t in Fp[:2]+Fq[:2])
assert pairing(Rp,Fp)==pairing(Rp,Fq)==2
# A wrong-sign mutation must fail the local formula at A.
assert -int(k[names.index('A')]) != 2-1
# Dropping div J must fail effective ramification at H.
assert not all(t>=0 for t in Gamma)
assert (I*Fq)[names.index('A')] == (I*Fq)[names.index('F')] == 1
assert (I*Fp)[names.index('A')] == (I*Fp)[names.index('F')] == 0

rows=[]
for i,name in enumerate(names):
    rows.append(dict(name=name,ray=rays[i],self_intersection=int(I[i,i]),
                     boundary=i>=2,volume=int(k[i]),p=int(p[i]),q=int(q[i]),
                     P_fiber_degree=int((I*Fp)[i]),Q_fiber_degree=int((I*Fq)[i]),
                     Keller_candidate=int(Gamma[i]),polynomial_ramification=int(Rp[i]),
                     rational_ramification=int(Rr[i])))
out=dict(field='Q with geometric branches over C',variable_order=['x','y','u','v','z'],
         polynomial_jacobian=str(jac(P,Q)),rational_jacobian=str(jac(Pr,Q)),
         cusp_polynomial=str(T),fan_rows=rows,
         pencil_intersections=[0,0,2],
         local_contact_values=[-1,-3],local_residue_orders=[1,1],
         polynomial_critical_divisor='3 Dx + Dy',
         rational_affine_pole='2 Dx',
         controls='direct chart; principal divisors; wrong sign; omitted Jacobian')
Path(__file__).with_name('certificate.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS: exact Jacobians, transverse residues, complete smooth fan, nef pencils,')
print('      effective ramification, negative Keller candidate, and two mutations.')
print('Polynomial source: J=-2*x^3*y; Gamma_H=-1; Rp_A=1.')
print('Rational source: J=-1; affine pole order 2 on Dx; Rr_A=1.')
