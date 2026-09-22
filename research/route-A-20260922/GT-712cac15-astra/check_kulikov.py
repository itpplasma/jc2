#!/usr/bin/env python3
"""Exact Route-A Kulikov control. QQ-polynomial identities, not a search.
Run with Python 3 and SymPy. Independent mathematical review is still needed.
"""
import hashlib
import json
from pathlib import Path
import sympy as s


def main():
    t,z,U,V,w = s.symbols('t z U V w')
    X,Y,Z = s.symbols('X Y Z')
    checks=[]
    def zero(name, expr):
        assert s.cancel(expr)==0, (name,s.factor(expr))
        checks.append(name)
    Q=[3*r*r-X*Y-X*Z-Y*Z for r in (X,Y,Z)]
    R=X*X*Y+X*X*Z+Y*Y*X+Y*Y*Z+Z*Z*X+Z*Z*Y-6*X*Y*Z
    C=Q[0]+2*Q[1]+4*Q[2]
    zero('homogeneous net ramification determinant',s.Matrix(Q).jacobian([X,Y,Z]).det()+36*R)
    v0=s.Matrix([4*t-2,4-2*t,-2*t-2])
    v1=s.Matrix([3*t*t-t,3-t,-t])
    subs={X:1+t*z,Y:1+z,Z:1}
    for i in range(3):
        zero(f'blowup net coordinate {i}',Q[i].subs(subs)-z*(v0[i]+z*v1[i]))
    for i,r in enumerate([6,-6*t**3,6*(t-1)**3]):
        zero(f'incidence cross product {i}',v0.cross(v1)[i]-r)
    F=4*U-4*V*t**3+(1-U-2*V)*(t-1)**3
    a,b,c,d=s.Poly(F,t).all_coeffs()
    D=U**4+10*U**3*V-2*U**3+37*U**2*V**2-8*U**2*V+U**2+12*U*V**3-2*U*V**2-2*U*V+4*V**4-4*V**3+V**2
    zero('discriminant',s.discriminant(F,t)+432*D)
    # Full field trace, independently of the root-sum formula:
    # companion multiplication matrix in basis 1,t,t^2 over QQ(U,V).
    T=s.Matrix([[0,0,-d/a],[1,0,-c/a],[0,1,-b/a]])
    I=s.eye(3)
    J=3*a*T*T+2*b*T+c*I
    H=J.inv().applyfunc(s.cancel)
    zero('inverse derivative multiplication matrix determinant',s.det(J)-432*D/a)
    for i,r in enumerate(J*H-I): zero(f'inverse matrix entry {i}',r)
    zero('total first trace',s.trace(H))
    trace2=s.cancel(s.trace(H*H))
    claimed=V*(U+2*V-1)/(6*D)
    zero('total second trace',trace2-claimed)
    zero('cubic trace universal expression',trace2-2*(b*b-3*a*c)/s.discriminant(F,t))
    # Infinity chart: the equation is homogeneous in the slope, not just monic.
    G=s.expand(w**3*F.subs(t,1/w))
    zero('derivative gluing',s.diff(F,t).subs(t,1/w)-(3*G/w**2-s.diff(G,w)/w))
    # All four polynomial coefficients cannot simultaneously vanish.
    assert list(s.groebner([a,b,c,d],U,V,domain=s.QQ))==[1]
    checks.append('no whole projective slope fibre')
    den=t**4-2*t**3+7*t**2-4*t+2
    up=t*t*(t-1)**2/den
    vp=(t-1)**2/den
    ram={U:up,V:vp}
    zero('ramification parametrization F',F.subs(ram))
    zero('ramification parametrization derivative',s.diff(F,t).subs(ram))
    zero('parametrization lies on discriminant',D.subs(ram))
    assert s.gcd(den,s.diff(den,t))==1
    checks.append('four distinct deleted ramification points')
    assert s.discriminant(den,t)!=0
    assert all(den.subs(t,k)!=0 for k in (0,1))
    checks.append('chosen line avoids cusp parameters zero and one')
    # Conic is smooth; its strict transform is a rational curve.
    conic_matrix=s.hessian(C,(X,Y,Z))/2
    assert conic_matrix.det()!=0
    checks.append('chosen conic nonsingular')
    zero('strict ramification cubic',R.subs(subs)-z*z*(t*t*z+2*t*t+t*z-2*t+2))
    zero('chosen conic strict equation',C.subs(subs)-z*(3*t*t*z-7*t*z-8*t+6*z-2))
    # A generic ramification point plus its retained third sheet.
    sample={U:s.Rational(2,11),V:s.Rational(1,22)}
    zero('generic double root and retained simple root',F.subs(sample)-s.Rational(6,11)*t*(t-2)**2)
    assert s.diff(D,U).subs(sample)!=0 or s.diff(D,V).subs(sample)!=0
    assert (V*(U+2*V-1)).subs(sample)!=0
    checks.append('genuine pole at smooth discriminant sample')
    # Mutations: replacing the second power by the first misses the pole;
    # deleting the simple sheet changes the full trace away from the branch.
    # At U=V=1/31 the cubic has the distinct roots 1/2,1,2.
    specialization={U:s.Rational(1,31),V:s.Rational(1,31)}
    fs=s.factor(F.subs(specialization))
    roots=s.solve(fs,t)
    assert len(roots)==3
    full1=s.simplify(sum(1/s.diff(fs,t).subs(t,r) for r in roots))
    full2=s.simplify(sum(1/s.diff(fs,t).subs(t,r)**2 for r in roots))
    zero('root reconstruction first trace',full1)
    zero('root reconstruction second trace',full2-claimed.subs(specialization))
    assert full2!=0
    checks.append('first-power mutation rejected')
    assert s.simplify(full1-1/s.diff(fs,t).subs(t,roots[0]))!=0
    checks.append('deleting one sheet breaks the full first trace')
    assert s.cancel(trace2-2*claimed)!=0
    checks.append('trace scaling mutation rejected')
    assert s.cancel(D.subs(U,0))!=0
    checks.append('discriminant is not the discarded leading-coefficient divisor')
    out={
      'status':'PASS-exact-identities-only',
      'ring':'QQ[X,Y,Z,t,z,U,V,w]; matrix field QQ(U,V)',
      'sympy_version':s.__version__,
      'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
      'checks':checks,
      'trace_h':'0',
      'trace_h_squared':str(claimed),
      'discriminant_quartic':str(D),
      'deleted_parameter_polynomial':str(den),
      'deleted_parameter_discriminant':str(s.discriminant(den,t)),
      'conic_determinant':str(conic_matrix.det()),
      'full_repository_gate':'NOT RUN',
      'lean':'NOT RUN',
      'independent_review':'PENDING',
      'scope':'symbolic certificates for the explicitly constructed non-A2 etale surface; not Route-A closure'
    }
    print(json.dumps(out,indent=2))

if __name__=='__main__': main()
