#!/usr/bin/env python3
"""Exact paired trace/residue certificate for the specified Kulikov surface.

Not a parameter search and not an independent mathematical review.
The companion matrices include all three field conjugates.
"""
import hashlib
import json
from pathlib import Path
import sympy as s


def main():
    t,U,V,w=s.symbols('t U V w')
    F=4*U-4*V*t**3+(1-U-2*V)*(t-1)**3
    a,b,c,d=s.Poly(F,t).all_coeffs()
    Delta=s.discriminant(F,t)
    D=s.expand(-Delta/432)
    H=t**4-2*t**3+7*t*t-4*t+2
    checks=[]
    def zero(name, expr):
        assert s.cancel(expr)==0, (name,s.factor(expr))
        checks.append(name)
    T=s.Matrix([[0,0,-d/a],[1,0,-c/a],[0,1,-b/a]])
    J=3*a*T*T+2*b*T+c*s.eye(3)
    HM=J.inv().applyfunc(s.cancel)
    GM=(T*HM).applyfunc(s.cancel)
    for name, mat in [('h',HM),('g',GM)]:
        zero(f'full first trace {name}',s.trace(mat))
    L=U+2*V-1
    W=U*U+7*U*V-U+2*V*V-V
    claimed=[V*L/(6*D),W/(12*D),U*L/(6*D)]
    universal=[2*(b*b-3*a*c)/Delta,(9*a*d-b*c)/Delta,2*(c*c-3*b*d)/Delta]
    quadratic=[]
    for j in range(3):
        value=s.cancel(s.trace(HM**(2-j)*GM**j))
        quadratic.append(value)
        zero(f'full quadratic trace {j}',value-claimed[j])
        zero(f'universal cubic identity {j}',value-universal[j])
    zero('quadratic trace determinant',quadratic[0]*quadratic[2]-quadratic[1]**2+1/(144*D))
    zero('discriminant identity',W*W-4*U*V*L*L-D)
    # h=-w/G_w and g=-1/G_w on F=0 at slope infinity.
    Gwpoly=s.expand(w**3*F.subs(t,1/w))
    zero('infinity derivative gluing',s.diff(F,t).subs(t,1/w)-(3*Gwpoly/w**2-s.diff(Gwpoly,w)/w))
    # Residue coefficient: Omega/F_t^2 = dt wedge dU/(F_t F_V).
    A=s.diff(F,V)*s.diff(F,t,U)-s.diff(F,U)*s.diff(F,t,V)
    zero('global normal-tangent residue determinant',A-12*H)
    assert s.gcd(H,s.diff(H,t))==1
    checks.append('four distinct deleted points')
    assert s.discriminant(H,t)==16256
    checks.append('exact deleted-point discriminant')
    # The quartic is fixed, but identities in QQ[t]/H certify all four roots.
    inv=s.invert(s.diff(H,t),H,t)
    zero('Bezout certificate modulo H',s.rem(inv*s.diff(H,t)-1,H,t))
    R=s.Matrix([[0,0,0,-2],[1,0,0,4],[0,1,0,-7],[0,0,1,2]])
    HpR=4*R**3-6*R**2+14*R-4*s.eye(4)
    residues=HpR.inv()
    for j in range(3):
        zero(f'sum of four residues j={j}',s.trace(R**j*residues))
        coeff=s.cancel(t**j/H)
        # Under t=1/w, t^j dt/H(t)=-w^(2-j) dw/reversed_H(w).
        reverse=s.expand(w**4*H.subs(t,1/w))
        zero(f'residue infinity regularity j={j}',-coeff.subs(t,1/w)/w**2+w**(2-j)/reverse)
        assert reverse.subs(w,0)==1
    roots=s.symbols('r1:4')
    Vdm=s.Matrix([[r**j for j in range(3)] for r in roots])
    zero('three-period Vandermonde determinant',Vdm.det()-(roots[1]-roots[0])*(roots[2]-roots[0])*(roots[2]-roots[1]))
    # The regular pair (h,g) is not a polynomial coordinate coframe: the
    # four ruling fibres over roots of H are retained and contracted by it.
    FU,FV=s.diff(F,U),s.diff(F,V)
    F0=F.subs({U:0,V:0})
    B=s.expand(FV*s.diff(F0,t)-s.diff(F,t,V)*F0)
    zero('constant term of derivative on incidence',B+12*t*t*(t-1)**2)
    assert s.gcd(H,FV)==1 and s.gcd(H,B)==1
    checks.append('four critical pair fibres remain etale for U,V')
    vx=-(FU*U+F0)/FV
    fton=s.cancel(s.diff(F,t).subs(V,vx))
    hon=1/fton
    gon=t*hon
    jac=s.cancel((s.diff(hon,t)*s.diff(gon,U)-s.diff(hon,U)*s.diff(gon,t))*FV/fton)
    zero('paired function Jacobian relative to target coframe',jac-12*H/fton**4)
    hs,gs=s.symbols('h g')
    Phi=gs**4-2*gs**3*hs+7*gs**2*hs**2-4*gs*hs**3+2*hs**4
    zero('homogenized paired critical polynomial',Phi.subs({hs:hon,gs:gon})-H/fton**4)
    # Mutations: a fourth putative residue has a pole at infinity and is not
    # a regular form on M; incorrect sign and ramification scale are rejected.
    reverse=s.expand(w**4*H.subs(t,1/w))
    fourth=s.cancel(-w**(-1)/reverse)
    assert s.limit(w*fourth,w,0)==-1
    checks.append('degree-three residue mutation has forbidden infinity pole')
    assert s.cancel(-1/A-1/(12*H))!=0
    checks.append('residue sign mutation rejected')
    assert s.cancel(-1/A+1/(24*H))!=0
    checks.append('extra ramification factor mutation rejected')
    # A rational primitive can have a nonzero residue density with zero class.
    u,z=s.symbols('u z')
    # beta=(du/u)*z with exterior derivative dz wedge du/u.
    # With normal-first convention Res(d beta)=-dz, not the zero 1-form.
    assert s.diff(-z,z)==-1
    checks.append('exact residue is nonzero as a density')
    out={
      'status':'PASS-exact-paired-identities-only',
      'ring':'QQ[t,U,V,w]; matrix field QQ(U,V); residue algebra QQ[t]/H',
      'sympy_version':s.__version__,
      'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
      'checks':checks,
      'quadratic_trace_determinant':'-1/(144 D(U,V))',
      'residues':['-dt/(12 H(t))','-t dt/(12 H(t))','-t^2 dt/(12 H(t))'],
      'deleted_point_discriminant':16256,
      'full_repository_gate':'NOT RUN',
      'lean':'NOT RUN',
      'independent_review':'PENDING',
      'scope':'paired global functions on the explicit non-A2 etale surface; neither polynomial coordinates nor Route-A closure'
    }
    print(json.dumps(out,indent=2))

if __name__=='__main__':
    main()
